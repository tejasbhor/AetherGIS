# Contributing to AetherGIS

## Reproduce the problem

Start with the [local setup](README.md#quick-start). Include the source, region, capture times and interpolation engine in reports. Use a sample you are allowed to share.

## Check the change

For backend changes run `uv run pytest backend/tests -v` from the root. For the web map, run `npm run build` in `frontend` after installing dependencies. Compare the first and last frames with the source images and identify generated frames separately. Document any fallback and the hardware used.

## Open a pull request

Keep each change focused on one outcome. Fold temporary logging and retry commits into the change before review. Keep independent fixes separate.

Give the commit a short action title such as **Keep observation timestamps when exporting a sequence**. Explain why the old behavior caused problems and how you verified the change. Include any checks you could not run.

Remove credentials and identifying data from examples, screenshots and logs. Report suspected secrets privately to the maintainer.
