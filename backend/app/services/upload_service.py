import os
import shutil

from concurrent.futures import ThreadPoolExecutor, as_completed

from fastapi import UploadFile

from backend.app.agents.pdf_agent import PDFAgent
from backend.app.agents.analysis_agent import AnalysisAgent

from backend.app.services.merge_service import MergeService
from backend.app.services.compliance_service import ComplianceService
from backend.app.services.risk_service import RiskService
from backend.app.services.recommendation_service import RecommendationService
from backend.app.services.report_service import ReportService


class UploadService:

    UPLOAD_DIR = "uploads"

    @staticmethod
    def save_pdf(file: UploadFile):

        # ---------------------------------
        # Create uploads directory
        # ---------------------------------

        os.makedirs(
            UploadService.UPLOAD_DIR,
            exist_ok=True
        )

        file_path = os.path.join(
            UploadService.UPLOAD_DIR,
            file.filename
        )

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # ---------------------------------
        # Extract PDF Chunks
        # ---------------------------------

        chunks = PDFAgent.extract_chunks(file_path)

        print(f"\nTotal Chunks : {len(chunks)}")

        analysis_results = []

        # ---------------------------------
        # Analyze Chunks in Parallel
        # ---------------------------------

        MAX_WORKERS = 4

        print(f"\nStarting parallel analysis using {MAX_WORKERS} workers...\n")

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:

            future_to_chunk = {
                executor.submit(
                    AnalysisAgent.analyze,
                    chunk
                ): index
                for index, chunk in enumerate(chunks)
            }

            for future in as_completed(future_to_chunk):

                chunk_number = future_to_chunk[future] + 1

                try:

                    result = future.result()

                    print(f"✓ Chunk {chunk_number} completed.")

                    analysis_results.append(result)

                except Exception as e:

                    print(f"✗ Chunk {chunk_number} failed.")

                    analysis_results.append({
                        "success": False,
                        "error": str(e)
                    })

        # ---------------------------------
        # Merge Analysis
        # ---------------------------------

        merged_analysis = MergeService.merge(
            analysis_results
        )

        # ---------------------------------
        # Compliance Evaluation
        # ---------------------------------

        compliance_result = ComplianceService.evaluate(
            merged_analysis
        )

        # ---------------------------------
        # Risk Evaluation
        # ---------------------------------

        risk_result = RiskService.evaluate(
            compliance_result
        )

        # ---------------------------------
        # Recommendation Generation
        # ---------------------------------

        recommendation_result = RecommendationService.generate(
            merged_analysis,
            compliance_result,
            risk_result
        )

        # ---------------------------------
        # Generate Final Report
        # ---------------------------------

        report_result = ReportService.generate(
            file.filename,
            merged_analysis,
            compliance_result,
            risk_result,
            recommendation_result
        )

        # ---------------------------------
        # Return Final Report
        # ---------------------------------

        return report_result