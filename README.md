        # agent-native-video-brief-lab

        Turns a structured video brief into timeline JSON, asset requirements, captions, and QA warnings.

        ## Why This Exists

        The July 2026 GitHub AI tools roundup highlighted a useful pattern: the best
        open-source AI repos are not just demos. They become infrastructure when they
        are testable, local-first, agent-friendly, and honest about risk. This repo
        turns that lesson into an original, runnable portfolio artifact.

        ## Features

        - Brief-to-timeline conversion without external media scraping.
- Asset manifest validation for source and license fields.
- Caption block generation for review workflows.
- Render-readiness QA for missing assets and timeline duration.
- Synthetic SaaS demo brief included.

        ## Quick Start

        ```bash
        python -m unittest discover -s tests
        python scripts/create_timeline.py data/sample_brief.json
        ```

        ## Repository Structure

        ```text
        agent-native-video-brief-lab/
          README.md
          LINKEDIN_DESCRIPTION.md
          docs/
          data/
          examples/
          scripts/
          tests/
          agent_native_video_brief_lab/
        ```

        ## Safety Boundary

        This repo uses synthetic or public example data. It does not connect to private
        accounts, scrape logged-in pages, send messages, publish content, trade assets,
        or ask for credentials. Any real-world integration should be approval-gated.

        ## Skills Demonstrated

        - Agentic media workflows
- Video QA
- Asset provenance
- Structured automation
- Prompt-to-plan design

        ## Recruiter Summary

        A compact proof-of-work repo showing that I can convert AI tool research into
        practical automation, evaluation rubrics, safe agent design, and testable Python.
