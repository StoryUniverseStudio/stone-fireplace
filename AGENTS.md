# Stone fireplace: notes for AI agents

A limestone fireplace and chimney for Blender, laid stone by stone like real masonry, with an oak beam and smoke stains. It's put together from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Stone fireplace - *.blend` | Plain meshes, at each detail level. Materials are linked |
| `Stone fireplace.blend` | The adjustable one, with every modifier and driver kept |
| `source/stone_fireplace.py` | Where every piece goes, and how it follows the controls. **This is the master** |
| `source/live.py` | Turns the sizes in that script into drivers |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

**`Stone fireplace - Hero.blend` isn't in git.** It's attached to the GitHub release, and `release_files` in `asset.json` has the size and checksum. Run `asset_tool.py fetch` from [Asset format](https://github.com/StoryUniverseStudio/asset-format) to get it. If you rebuild, update both and attach those exact files, because a rebuilt file never has the same checksum.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Stone fireplace.blend", link=False) as (src, dst):
    dst.collections = ["Stone fireplace"]
bpy.context.scene.collection.children.link(dst.collections[0])
control = bpy.data.objects["Stone fireplace"]
for name, value in {"Mortar depth": 0.005}.items():
    control[name] = value
control.update_tag()
bpy.context.view_layer.update()
```

- **For a fixed size,** load the same collection from the Standard file instead. It has no controls.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or parts of it will be missing.
- Units are metres, and angles are radians.

## What to rely on

- **Collection:** `Stone fireplace`. Its empty has the same name, and every piece is its child.
- **Origin:** on the floor, at the middle of the back. It stands against a wall at Y = 0 and faces -Y.
- **The hearth** stands 3.5 cm above the floor, and goes 10 cm below it. Leave a hole in your floor, 1.7 m wide and 94 cm deep.
- **The back stones** go up to 4 cm into the wall behind.
- **No fire is included.** The hearth is empty.
- **Objects:** `Stone fireplace, <piece>`. For example, `Stone fireplace, stone 12`, `Stone fireplace, hearth stone 202` and `Stone fireplace, beam`.
- **Identical pieces share a mesh** in the ready-made files. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Drivers are simple expressions,** so they work without allowing scripts to run.

## Known traps

- **Only `Mortar depth` is a control.** The layout is worked out by the script, not by nodes.
- **The chimney is solid above the opening.** There's no flue for smoke to go up.
- **Smoke is placed by position,** measured from the fireplace's empty. If you move a stone, its stain changes.

## Change it

1. Edit `source/stone_fireplace.py`. Sizes are at the top. `control(...)` makes a size adjustable in Blender.
2. Get every repository it needs with `asset_tool.py fetch stone-fireplace --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps or a driver is broken. Set `LEVELS="Master Standard"` to build only some files.
4. Try the controls at both ends of their ranges, look for gaps and collisions, and look at renders.
5. Keep collection, object and control names, and origins, the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
