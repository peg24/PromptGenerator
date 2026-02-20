# Feature Specification: Prompt Generator Tool

**Feature Branch**: `001-prompt-generator-tool`  
**Created**: 2026-02-20  
**Status**: Draft  
**Input**: User description: "Build a tool that users can use to generate prompts from files. Templates should be stored in md files. These md files should be stored locally. Use python"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Generate Prompt from Local File (Priority: P1)

As a user, I want to select one or more local files, folders, or provide wildcard patterns (e.g., `*.pdf`, `reports/*.docx`) so the tool can generate prompt templates from all matching files in bulk.

**Why this priority**: This is the core functionality of the tool.

**Independent Test**: This can be tested by providing a local file to the tool and verifying that a markdown prompt template is created in the specified output directory.

**Acceptance Scenarios**:

1. **Given** a user selects one or more individual files, **When** they trigger the generation process, **Then** the system creates a markdown prompt template for each selected file.
2. **Given** a user selects a folder (or multiple folders), **When** they trigger the generation process, **Then** the system recursively scans the folders for supported file types and creates a corresponding markdown prompt template for each matching file.
3. **Given** a user provides a wildcard pattern (for example `*.pdf` or `designs/**/*.docx`), **When** they trigger the generation process, **Then** the system expands the pattern, processes all matching files, and creates markdown prompt templates for each.
4. **Given** the specified output directory does not exist, **When** the user generates prompts, **Then** the system creates the directory before saving the markdown files.
5. **Given** a wildcard or folder selection matches no files, **When** the user triggers generation, **Then** the system informs the user that no files matched the pattern or directories.

### Edge Cases

- What happens when a selected file is empty? The system should produce an empty or minimal prompt template with a warning.
- How does the system handle very large files? The system will handle files up to 10MB. Larger files will result in an error message.
- How does the system handle unsupported file formats? The system should inform the user that the file format is not supported.

## Assumptions
- The maximum file size for local files is 10MB. This is to avoid performance issues with very large files. A streaming mechanism is not required for the initial implementation.
- The implementation will be done in Python.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST allow users to select one or more local files, one or more folders, or provide wildcard patterns (glob-style) as data sources. Supported file types are PDF, Excel (.xlsx), Word (.docx), and plain text (.txt). The system MUST support standard glob-style wildcard patterns (for example `*.pdf`, `reports/*.xlsx`, `**/*.docx`) and expand them when scanning for files.
 - **FR-001**: The system MUST allow users to select one or more local files, one or more folders, or provide wildcard patterns (glob-style) as data sources. Supported file types are PDF, Excel (.xlsx), Word (.docx), and plain text (.txt). The system MUST support standard glob-style wildcard patterns (for example `*.pdf`, `reports/*.xlsx`, `**/*.docx`) and expand them when scanning for files. Clarification: `**` semantics should be supported for recursive glob expansion when `--recursive` is specified; explicit folder inputs should be scanned recursively when `--recursive` is provided.
- **FR-002**: The system MUST generate a prompt template in markdown format.
- **FR-003**: The system MUST store the generated markdown files in a user-configurable directory on the local filesystem.
- **FR-004**: The system MUST handle errors gracefully (e.g., file not found, permission denied) and provide informative messages to the user.

### Clarifications & Duplicates

- The spec previously duplicated behavior around recursive scanning in multiple acceptance criteria; this document consolidates that behavior under `FR-001` and the `Usage/Flags` section.  
- Glob expansion is done using the builtin `glob` module with `recursive=True` when `--recursive` or `**` patterns are present.

### Key Entities *(include if feature involves data)*

- **Prompt Template**: A markdown file containing a structured prompt for an AI model. It includes placeholders that can be filled in with specific data.
- **Data Source**: The origin of the content for the prompt template. This will be a local file.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Average generation time per document is under 5 seconds; worst-case end-to-end (large folder scans) completes within 30 seconds for typical datasets on a modern laptop.
- **SC-002**: The generated prompt templates must be valid markdown files.

