import pandas as pd
from pathlib import Path
from typing import Dict, List, Any

def generate_excel(analysis_result: Dict[str, Any], output_path: Path) -> None:
    """
    Generate an Excel file with analysis results.

    Args:
        analysis_result: Structured analysis results from LLM
        output_path: Path where to save the Excel file
    """
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        # Create courses sheet
        if 'courses' in analysis_result and analysis_result['courses']:
            courses_data = []
            for course in analysis_result['courses']:
                if isinstance(course, dict):
                    courses_data.append({
                        'Course Title': course.get('title', ''),
                        'Description': course.get('description', ''),
                        'Relevance': course.get('relevance', ''),
                        'Level': course.get('level', ''),
                        'Objectives': '; '.join(course.get('objectives', [])) if 'objectives' in course else '',
                        'Audience': course.get('audience', ''),
                        'Topics': '; '.join(course.get('topics', [])) if 'topics' in course else ''
                    })

            if courses_data:
                courses_df = pd.DataFrame(courses_data)
                courses_df.to_excel(writer, sheet_name='Suggested Courses', index=False)

        # Create programs sheet
        if 'programs' in analysis_result and analysis_result['programs']:
            programs_data = []
            for program in analysis_result['programs']:
                programs_data.append({'Program Recommendation': program})

            if programs_data:
                programs_df = pd.DataFrame(programs_data)
                programs_df.to_excel(writer, sheet_name='Program Suggestions', index=False)

        # Create additional insights sheet
        additional_data = []
        if 'methodology_focus' in analysis_result:
            for method in analysis_result['methodology_focus']:
                additional_data.append({
                    'Category': 'Methodology Focus',
                    'Item': method
                })

        if 'interdisciplinary_opportunities' in analysis_result:
            for opp in analysis_result['interdisciplinary_opportunities']:
                additional_data.append({
                    'Category': 'Interdisciplinary Opportunities',
                    'Item': opp
                })

        if additional_data:
            additional_df = pd.DataFrame(additional_data)
            additional_df.to_excel(writer, sheet_name='Additional Insights', index=False)

def generate_csv(analysis_result: Dict[str, Any], output_path: Path) -> None:
    """
    Generate a CSV file with analysis results.

    Args:
        analysis_result: Structured analysis results from LLM
        output_path: Path where to save the CSV file
    """
    # Combine all data into a single CSV
    all_data = []

    # Add courses
    if 'courses' in analysis_result and analysis_result['courses']:
        for course in analysis_result['courses']:
            if isinstance(course, dict):
                all_data.append({
                    'Type': 'Course',
                    'Title': course.get('title', ''),
                    'Description': course.get('description', ''),
                    'Details': course.get('relevance', '') or '; '.join(course.get('objectives', [])),
                    'Level/Audience': course.get('level', '') or course.get('audience', ''),
                    'Topics': '; '.join(course.get('topics', [])) if 'topics' in course else ''
                })

    # Add programs
    if 'programs' in analysis_result and analysis_result['programs']:
        for program in analysis_result['programs']:
            all_data.append({
                'Type': 'Program',
                'Title': program,
                'Description': '',
                'Details': 'Program recommendation',
                'Level/Audience': '',
                'Topics': ''
            })

    # Add methodology focus
    if 'methodology_focus' in analysis_result:
        for method in analysis_result['methodology_focus']:
            all_data.append({
                'Type': 'Methodology',
                'Title': method,
                'Description': '',
                'Details': 'Research methodology focus area',
                'Level/Audience': '',
                'Topics': ''
            })

    # Add interdisciplinary opportunities
    if 'interdisciplinary_opportunities' in analysis_result:
        for opp in analysis_result['interdisciplinary_opportunities']:
            all_data.append({
                'Type': 'Interdisciplinary',
                'Title': opp,
                'Description': '',
                'Details': 'Cross-disciplinary opportunity',
                'Level/Audience': '',
                'Topics': ''
            })

    if all_data:
        df = pd.DataFrame(all_data)
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
    else:
        # Create empty CSV with headers if no data
        df = pd.DataFrame(columns=['Type', 'Title', 'Description', 'Details', 'Level/Audience', 'Topics'])
        df.to_csv(output_path, index=False, encoding='utf-8-sig')

def format_analysis_summary(analysis_result: Dict[str, Any]) -> str:
    """
    Create a human-readable summary of the analysis results.

    Args:
        analysis_result: Structured analysis results from LLM

    Returns:
        Formatted summary text
    """
    summary = "Analysis Summary:\n\n"

    if 'courses' in analysis_result and analysis_result['courses']:
        summary += f"Suggested Courses ({len(analysis_result['courses'])}):\n"
        for i, course in enumerate(analysis_result['courses'], 1):
            summary += f"{i}. {course.get('title', 'N/A')}\n"
            if 'description' in course:
                summary += f"   Description: {course['description']}\n"
            if 'relevance' in course:
                summary += f"   Relevance: {course['relevance']}\n"
            if 'level' in course:
                summary += f"   Level: {course['level']}\n"
            summary += "\n"

    if 'programs' in analysis_result and analysis_result['programs']:
        summary += f"Program Suggestions ({len(analysis_result['programs'])}):\n"
        for i, program in enumerate(analysis_result['programs'], 1):
            summary += f"{i}. {program}\n"
        summary += "\n"

    return summary