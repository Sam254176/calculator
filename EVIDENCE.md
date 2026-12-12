# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: ba9f3cd125238f58228a873a10e48477f05c7589
- Reused lab files, tests and examples: [identify and acknowledge] calculator.py test_calculator.py YAML_Reader.py
- Feature branch and PR: [name, URL and saved PR file in evidence/] coursework PR url - https://github.com/Sam254176/calculator/pull/7
- Self-review: [what you checked in the diff and the outcome] pending step 4

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R5,R7 test_calculator.py test_batch_calculator.py
- Expected result and actual failure: the expected result is that the test wouldve passed with the function working however the actual failure was that the function wasnt implemented yet
- Before/fix commits: before - 2113b0d36d871cad8075fd7596275ca80f8f0632 fix - b69f19c44c43a521fde2cfe8b7838608cc34dcfc
- Failing/passing local runs: [commands, outcomes and saved log paths] ???
- Failing/passing CI runs: failed CI - https://github.com/Sam254176/calculator/actions/runs/47694077102 passing CI - https://github.com/Sam254176/calculator/actions/runs/47700239667[URLs, matching commit hashes and saved files in evidence/]
- CI diagnosis: [event, runner, job, failed step and useful log message] ???
- Cause and implementation fix: what changed for the fix to work is i implemented the function for process calculation

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI] used git commit and git push
- Prerequisites and hook installation: [commands or README reference] 
- Blocked commit attempt: [short transcript, base commit and working-tree state] refer to the file pictures provided in the evidence folder for the transcript of the blocked commit
- Permitted commit after the fix: [short transcript and resulting hash] refer to the file pictures provided in the evidence folder for the transcript of the working commit commit hash - 6f28d79dd822ee2bf4d1f1b09bc24787ad913c6a 
- Hook limitations and independent CI checks: [your explanation] the limitations of the hook is that a developer can easily bypass these checks by using git --noverify commit however the ci checks on git cant be bypassed and will run everytime to ensure that the code is working

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths] refer to the evidence folder to see the results of the mixed and normal batch runs under the file names mixed data test and normal data test
- Container build/run commands and image tag: [README reference or commands] the commands used were podman load -i ~/Downloads/calculator-image.tar and  the podman run --rm sccm4910-cdf2fb6312f8:v.1.7.4
                                              image tag is 9daf1f74ee2c
- Input/output transfer: files enter the container through the docker file copying them in and they leave the container once the program as finished running
- Mixed-run interpretation: refer to the image in my evidence folder called mixed run docker
- Python version and Docker environment: used podman for the docker environment and used python 3.11-slim

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]  commit has is 112d9d86f94ca0635fe0f1515a1eaa77259b6637
  the ci run url - https://github.com/Sam254176/calculator/actions/runs/48900482093/job/150389937692
- Test gate, image build and smoke-test outcomes: [steps and results] refer to the images in the evidence folder 
- Smoke fixture and expected-output check: [paths and what is asserted] 
- Failure handling: [why failed tests stop the build and wrong output fails CI] failures stop the build as it exits with a value other then 0 which tells the CI tests that this step has failed don't let this commit be merged its bugged

## 6. Reproduction notes

- Checkout tested during development: the commit used for reproduction testing was 7c40447f8ee7e2409ccb9c6b51c67111d2567f0f 
- Documented setup and commands tried: all the steps mentioned in the README.md have been followed
- Outcome and any limitations: the program worked as expected even when reproduced without any notable problems

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
