---
title: "isort(1)"
name: "isort"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isort/"
description: "isort – sort Python import definitions"
---

<p>isort – sort Python import definitions</p> <h2>DESCRIPTION</h2>
<p>usage: isort [-h] [-V] [--vn] [-v] [--only-modified] [--dedup-headings] [-q]</p>
<dl> 
 
<dd>[-d] [--overwrite-in-place] [--show-config] [--show-files] [--df] [-c] [--ws] [--sp SETTINGS_PATH] [--cr CONFIG_ROOT] [--resolve-all-configs] [--profile PROFILE] [--old-finders] [-j [JOBS]] [--ac] [--interactive] [--format-error FORMAT_ERROR] [--format-success FORMAT_SUCCESS] [--srx] [--filter-files] [-s SKIP] [--extend-skip EXTEND_SKIP] [--sg SKIP_GLOB] [--extend-skip-glob EXTEND_SKIP_GLOB] [--gitignore] [--ext SUPPORTED_EXTENSIONS] [--blocked-extension BLOCKED_EXTENSIONS] [--dont-follow-links] [--filename FILENAME] [--allow-root] [-a ADD_IMPORTS] [--append] [--af] [--rm REMOVE_IMPORTS] [--float-to-top] [--dont-float-to-top] [--ca] [--cs] [-e] [--ff] [--fgw [FORCE_GRID_WRAP]] [-i INDENT] [--lbi LINES_BEFORE_IMPORTS] [--lai LINES_AFTER_IMPORTS] [--lbt LINES_BETWEEN_TYPES] [--le LINE_ENDING] [--ls] [--lss] [-m {GRID,VERTICAL,HANGING_INDENT,VERTICAL_HANGING_INDENT,VERTICAL_GRID,VERTICAL_GRID_GROUPED,VERTICAL_GRID_GROUPED_NO_COMMA,NOQA,VERTICAL_HANGING_INDENT_BRACKET,VERTICAL_PREFIX_FROM_MODULE_IMPORT,HANGING_INDENT_WITH_PARENTHESES,BACKSLASH_GRID,0,1,2,3,4,5,6,7,8,9,10,11}] [-n] [--nis] [--ot] [--dt] [--rr] [--reverse-sort] [--sort-order SORT_ORDER] [--sl] [--nsl SINGLE_LINE_EXCLUSIONS] [--tc] [--up] [-l LINE_LENGTH] [--wl WRAP_LENGTH] [--case-sensitive] [--remove-redundant-aliases] [--honor-noqa] [--treat-comment-as-code TREAT_COMMENTS_AS_CODE] [--treat-all-comment-as-code] [--formatter FORMATTER] [--color] [--ext-format EXT_FORMAT] [--star-first] [--split-on-trailing-comma] [--sd DEFAULT_SECTION] [--only-sections] [--ds] [--fas] [--fss] [--hcss] [--srss] [--fass] [-t FORCE_TO_TOP] [--combine-straight-imports] [--nlb NO_LINES_BEFORE] [--src SRC_PATHS] [-b KNOWN_STANDARD_LIBRARY] [--extra-builtin EXTRA_STANDARD_LIBRARY] [-f KNOWN_FUTURE_LIBRARY] [-o KNOWN_THIRD_PARTY] [-p KNOWN_FIRST_PARTY] [--known-local-folder KNOWN_LOCAL_FOLDER] [--virtual-env VIRTUAL_ENV] [--conda-env CONDA_ENV] [--py {all,2,27,3,310,311,312,313,36,37,38,39,auto}] [files ...]</dd>
</dl>
<p>Sort Python import definitions alphabetically within logical sections. Run with no arguments to see a quick start guide, otherwise, one or more files/directories/stdin must be provided. Use `-` as the first argument to represent stdin. Use <b>--interactive</b> to use the pre 5.0.0 interactive behavior. If you've used isort 4 but are new to isort 5, see the upgrading guide: https://pycqa.github.io/isort/docs/upgrade_guides/5.0.0.html</p> <h3>general options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Displays the currently installed version of isort.</dd> 
<dt><b>--vn</b>, <b>--version-number</b></dt> 
<dd>Returns just the current version number without the logo</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Shows verbose output, such as when files are skipped or when a check is successful.</dd> 
<dt><b>--only-modified</b>, <b>--om</b></dt> 
<dd>Suppresses verbose output for non-modified files.</dd> 
<dt><b>--dedup-headings</b></dt> 
<dd>Tells isort to only show an identical custom import heading comment once, even if there are multiple sections with the comment set.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Shows extra quiet output, only errors are outputted.</dd> 
<dt><b>-d</b>, <b>--stdout</b></dt> 
<dd>Force resulting output to stdout, instead of in-place.</dd> 
<dt><b>--overwrite-in-place</b></dt> 
<dd>Tells isort to overwrite in place using the same file handle. Comes at a performance and memory usage penalty over its standard approach but ensures all file flags and modes stay unchanged.</dd> 
<dt><b>--show-config</b></dt> 
<dd>See isort's determined config, as well as sources of config options.</dd> 
<dt><b>--show-files</b></dt> 
<dd>See the files isort will be run against with the current config options.</dd> 
<dt><b>--df</b>, <b>--diff</b></dt> 
<dd>Prints a diff of all the changes isort would make to a file, instead of changing it in place</dd> 
<dt><b>-c</b>, <b>--check-only</b>, <b>--check</b></dt> 
<dd>Checks the file for unsorted / unformatted imports and prints them to the command line without modifying the file. Returns 0 when nothing would change and returns 1 when the file would be reformatted.</dd> 
<dt><b>--ws</b>, <b>--ignore-whitespace</b></dt> 
<dd>Tells isort to ignore whitespace differences when <b>--check-only</b> is being used.</dd> 
<dt><b>--sp</b>, <b>--settings-path</b>, <b>--settings-file</b>, <b>--settings</b> SETTINGS_PATH</dt> 
<dd>Explicitly set the settings path or file instead of auto determining based on file location.</dd> 
<dt><b>--cr</b>, <b>--config-root</b> CONFIG_ROOT</dt> 
<dd>Explicitly set the config root for resolving all configs. When used with the <b>--resolve-all-configs</b> flag, isort will look at all sub-folders in this config root to resolve config files and sort files based on the closest available config(if any)</dd> 
<dt><b>--resolve-all-configs</b></dt> 
<dd>Tells isort to resolve the configs for all subdirectories and sort files in terms of its closest config files.</dd> 
<dt><b>--profile</b> PROFILE</dt> 
<dd>Base profile type to use for configuration. Profiles include: black, django, pycharm, google, open_stack, plone, attrs, hug, wemake, appnexus. As well as any shared profiles.</dd> 
<dt><b>--old-finders</b>, <b>--magic-placement</b></dt> 
<dd>Use the old deprecated finder logic that relies on environment introspection magic.</dd> 
<dt><b>-j</b>, <b>--jobs</b> [JOBS]</dt> 
<dd>Number of files to process in parallel. Negative value means use number of CPUs.</dd> 
<dt><b>--ac</b>, <b>--atomic</b></dt> 
<dd>Ensures the output doesn't save if the resulting file contains syntax errors.</dd> 
<dt><b>--interactive</b></dt> 
<dd>Tells isort to apply changes interactively.</dd> 
<dt><b>--format-error</b> FORMAT_ERROR</dt> 
<dd>Override the format used to print errors.</dd> 
<dt><b>--format-success</b> FORMAT_SUCCESS</dt> 
<dd>Override the format used to print success.</dd> 
<dt><b>--srx</b>, <b>--sort-reexports</b></dt> 
<dd>Automatically sort all re-exports (module level __all__ collections)</dd>
</dl> <h3>target options:</h3>
<dl> 
<dt>files</dt> 
<dd>One or more Python source files that need their imports sorted.</dd> 
<dt><b>--filter-files</b></dt> 
<dd>Tells isort to filter files even when they are explicitly passed in as part of the CLI command.</dd> 
<dt><b>-s</b>, <b>--skip</b> SKIP</dt> 
<dd>Files that isort should skip over. If you want to skip multiple files you should specify twice: <b>--skip</b> file1 <b>--skip</b> file2. Values can be file names, directory names or file paths. To skip all files in a nested path use <b>--skip-glob</b>.</dd> 
<dt><b>--extend-skip</b> EXTEND_SKIP</dt> 
<dd>Extends <b>--skip</b> to add additional files that isort should skip over. If you want to skip multiple files you should specify twice: <b>--skip</b> file1 <b>--skip</b> file2. Values can be file names, directory names or file paths. To skip all files in a nested path use <b>--skipglob</b>.</dd> 
<dt><b>--sg</b>, <b>--skip-glob</b> SKIP_GLOB</dt> 
<dd>Files that isort should skip over.</dd> 
<dt><b>--extend-skip-glob</b> EXTEND_SKIP_GLOB</dt> 
<dd>Additional files that isort should skip over (extending <b>--skip-glob</b>).</dd> 
<dt><b>--gitignore</b>, <b>--skip-gitignore</b></dt> 
<dd>Treat project as a git repository and ignore files listed in .gitignore. NOTE: This requires git to be installed and accessible from the same shell as isort.</dd> 
<dt><b>--ext</b>, <b>--extension</b>, <b>--supported-extension</b> SUPPORTED_EXTENSIONS</dt> 
<dd>Specifies what extensions isort can be run against.</dd> 
<dt><b>--blocked-extension</b> BLOCKED_EXTENSIONS</dt> 
<dd>Specifies what extensions isort can never be run against.</dd> 
<dt><b>--dont-follow-links</b></dt> 
<dd>Tells isort not to follow symlinks that are encountered when running recursively.</dd> 
<dt><b>--filename</b> FILENAME</dt> 
<dd>Provide the filename associated with a stream.</dd> 
<dt><b>--allow-root</b></dt> 
<dd>Tells isort not to treat / specially, allowing it to be run against the root dir.</dd>
</dl> <h3>general output options:</h3>
<dl> 
<dt><b>-a</b>, <b>--add-import</b> ADD_IMPORTS</dt> 
<dd>Adds the specified import line to all files, automatically determining correct placement.</dd> 
<dt><b>--append</b>, <b>--append-only</b></dt> 
<dd>Only adds the imports specified in <b>--add-import</b> if the file contains existing imports.</dd> 
<dt><b>--af</b>, <b>--force-adds</b></dt> 
<dd>Forces import adds even if the original file is empty.</dd> 
<dt><b>--rm</b>, <b>--remove-import</b> REMOVE_IMPORTS</dt> 
<dd>Removes the specified import from all files.</dd> 
<dt><b>--float-to-top</b></dt> 
<dd>Causes all non-indented imports to float to the top of the file having its imports sorted (immediately below the top of file comment). This can be an excellent shortcut for collecting imports every once in a while when you place them in the middle of a file to avoid context switching. *NOTE*: It currently doesn't work with cimports and introduces some extra over-head and a performance penalty.</dd> 
<dt><b>--dont-float-to-top</b></dt> 
<dd>Forces <b>--float-to-top</b> setting off. See <b>--float-to-top</b> for more information.</dd> 
<dt><b>--ca</b>, <b>--combine-as</b></dt> 
<dd>Combines as imports on the same line.</dd> 
<dt><b>--cs</b>, <b>--combine-star</b></dt> 
<dd>Ensures that if a star import is present, nothing else is imported from that namespace.</dd> 
<dt><b>-e</b>, <b>--balanced</b></dt> 
<dd>Balances wrapping to produce the most consistent line length possible</dd> 
<dt><b>--ff</b>, <b>--from-first</b></dt> 
<dd>Switches the typical ordering preference, showing from imports first then straight ones.</dd> 
<dt><b>--fgw</b>, <b>--force-grid-wrap</b> [FORCE_GRID_WRAP]</dt> 
<dd>Force number of from imports (defaults to 2 when passed as CLI flag without value) to be grid wrapped regardless of line length. If 0 is passed in (the global default) only line length is considered.</dd> 
<dt><b>-i</b>, <b>--indent</b> INDENT</dt> 
<dd>String to place for indents defaults to &quot; &quot; (4 spaces).</dd>
</dl>
<p><b>--lbi</b>, <b>--lines-before-imports</b> LINES_BEFORE_IMPORTS</p>
<p><b>--lai</b>, <b>--lines-after-imports</b> LINES_AFTER_IMPORTS</p>
<p><b>--lbt</b>, <b>--lines-between-types</b> LINES_BETWEEN_TYPES</p>
<dl> 
<dt><b>--le</b>, <b>--line-ending</b> LINE_ENDING</dt> 
<dd>Forces line endings to the specified value. If not set, values will be guessed per-file.</dd> 
<dt><b>--ls</b>, <b>--length-sort</b></dt> 
<dd>Sort imports by their string length.</dd> 
<dt><b>--lss</b>, <b>--length-sort-straight</b></dt> 
<dd>Sort straight imports by their string length. Similar to `length_sort` but applies only to straight imports and doesn't affect from imports.</dd> 
<dt><b>-m</b>, <b>--multi-line</b> {GRID,VERTICAL,HANGING_INDENT,VERTICAL_HANGING_INDENT,VERTICAL_GRID,VERTICAL_GRID_GROUPED,VERTICAL_GRID_GROUPED_NO_COMMA,NOQA,VERTICAL_HANGING_INDENT_BRACKET,VERTICAL_PREFIX_FROM_MODULE_IMPORT,HANGING_INDENT_WITH_PARENTHESES,BACKSLASH_GRID,0,1,2,3,4,5,6,7,8,9,10,11}</dt> 
<dd>Multi line output (0-grid, 1-vertical, 2-hanging, 3-vert-hanging, 4-vert-grid, 5-vert-grid-grouped, 6-deprecated-alias-for-5, 7-noqa, 8-vertical-hangingindent-bracket, 9-vertical-prefix-from-module-import, 10-hanging-indent-with-parentheses).</dd> 
<dt><b>-n</b>, <b>--ensure-newline-before-comments</b></dt> 
<dd>Inserts a blank line before a comment following an import.</dd> 
<dt><b>--nis</b>, <b>--no-inline-sort</b></dt> 
<dd>Leaves `from` imports with multiple imports 'as-is' (e.g. `from foo import a, c ,b`).</dd> 
<dt><b>--ot</b>, <b>--order-by-type</b></dt> 
<dd>Order imports by type, which is determined by case, in addition to alphabetically. **NOTE**: type here refers to the implied type from the import name capitalization. isort does not do type introspection for the imports. These &quot;types&quot; are simply: CONSTANT_VARIABLE, CamelCaseClass, variable_or_function. If your project follows PEP8 or a related coding standard and has many imports this is a good default, otherwise you likely will want to turn it off. From the CLI the `--dont-order-by-type` option will turn this off.</dd> 
<dt><b>--dt</b>, <b>--dont-order-by-type</b></dt> 
<dd>Don't order imports by type, which is determined by case, in addition to alphabetically. **NOTE**: type here refers to the implied type from the import name capitalization. isort does not do type introspection for the imports. These &quot;types&quot; are simply: CONSTANT_VARIABLE, CamelCaseClass, variable_or_function. If your project follows PEP8 or a related coding standard and has many imports this is a good default. You can turn this on from the CLI using `--order-by-type`.</dd> 
<dt><b>--rr</b>, <b>--reverse-relative</b></dt> 
<dd>Reverse order of relative imports.</dd> 
<dt><b>--reverse-sort</b></dt> 
<dd>Reverses the ordering of imports.</dd> 
<dt><b>--sort-order</b> SORT_ORDER</dt> 
<dd>Specify sorting function. Can be built in (natural[default] = force numbers to be sequential, native = Python's built-in sorted function) or an installable plugin.</dd> 
<dt><b>--sl</b>, <b>--force-single-line-imports</b></dt> 
<dd>Forces all from imports to appear on their own line</dd> 
<dt><b>--nsl</b>, <b>--single-line-exclusions</b> SINGLE_LINE_EXCLUSIONS</dt> 
<dd>One or more modules to exclude from the single line rule.</dd> 
<dt><b>--tc</b>, <b>--trailing-comma</b></dt> 
<dd>Includes a trailing comma on multi line imports that include parentheses.</dd> 
<dt><b>--up</b>, <b>--use-parentheses</b></dt> 
<dd>Use parentheses for line continuation on length limit instead of slashes. **NOTE**: This is separate from wrap modes, and only affects how individual lines that are too long get continued, not sections of multiple imports.</dd> 
<dt><b>-l</b>, <b>-w</b>, <b>--line-length</b>, <b>--line-width</b> LINE_LENGTH</dt> 
<dd>The max length of an import line (used for wrapping long imports).</dd> 
<dt><b>--wl</b>, <b>--wrap-length</b> WRAP_LENGTH</dt> 
<dd>Specifies how long lines that are wrapped should be, if not set line_length is used. NOTE: wrap_length must be LOWER than or equal to line_length.</dd> 
<dt><b>--case-sensitive</b></dt> 
<dd>Tells isort to include casing when sorting module names</dd> 
<dt><b>--remove-redundant-aliases</b></dt> 
<dd>Tells isort to remove redundant aliases from imports, such as `import os as os`. This defaults to `False` simply because some projects use these seemingly useless aliases to signify intent and change behaviour.</dd> 
<dt><b>--honor-noqa</b></dt> 
<dd>Tells isort to honor noqa comments to enforce skipping those comments.</dd> 
<dt><b>--treat-comment-as-code</b> TREAT_COMMENTS_AS_CODE</dt> 
<dd>Tells isort to treat the specified single line comment(s) as if they are code.</dd> 
<dt><b>--treat-all-comment-as-code</b></dt> 
<dd>Tells isort to treat all single line comments as if they are code.</dd> 
<dt><b>--formatter</b> FORMATTER</dt> 
<dd>Specifies the name of a formatting plugin to use when producing output.</dd> 
<dt><b>--color</b></dt> 
<dd>Tells isort to use color in terminal output.</dd> 
<dt><b>--ext-format</b> EXT_FORMAT</dt> 
<dd>Tells isort to format the given files according to an extensions formatting rules.</dd> 
<dt><b>--star-first</b></dt> 
<dd>Forces star imports above others to avoid overriding directly imported variables.</dd> 
<dt><b>--split-on-trailing-comma</b></dt> 
<dd>Split imports list followed by a trailing comma into VERTICAL_HANGING_INDENT mode</dd>
</dl> <h3>section output options:</h3>
<dl> 
<dt><b>--sd</b>, <b>--section-default</b> DEFAULT_SECTION</dt> 
<dd>Sets the default section for import options: ('FUTURE', 'STDLIB', 'THIRDPARTY', 'FIRSTPARTY', 'LOCALFOLDER')</dd> 
<dt><b>--only-sections</b>, <b>--os</b></dt> 
<dd>Causes imports to be sorted based on their sections like STDLIB, THIRDPARTY, etc. Within sections, the imports are ordered by their import style and the imports with the same style maintain their relative positions.</dd> 
<dt><b>--ds</b>, <b>--no-sections</b></dt> 
<dd>Put all imports into the same section bucket</dd> 
<dt><b>--fas</b>, <b>--force-alphabetical-sort</b></dt> 
<dd>Force all imports to be sorted as a single section</dd> 
<dt><b>--fss</b>, <b>--force-sort-within-sections</b></dt> 
<dd>Don't sort straight-style imports (like import sys) before from-style imports (like from itertools import groupby). Instead, sort the imports by module, independent of import style.</dd> 
<dt><b>--hcss</b>, <b>--honor-case-in-force-sorted-sections</b></dt> 
<dd>Honor `--case-sensitive` when `--force-sort-withinsections` is being used. Without this option set, `--order-by-type` decides module name ordering too.</dd> 
<dt><b>--srss</b>, <b>--sort-relative-in-force-sorted-sections</b></dt> 
<dd>When using `--force-sort-within-sections`, sort relative imports the same way as they are sorted when not using that setting.</dd> 
<dt><b>--fass</b>, <b>--force-alphabetical-sort-within-sections</b></dt> 
<dd>Force all imports to be sorted alphabetically within a section</dd> 
<dt><b>-t</b>, <b>--top</b> FORCE_TO_TOP</dt> 
<dd>Force specific imports to the top of their appropriate section.</dd> 
<dt><b>--combine-straight-imports</b>, <b>--csi</b></dt> 
<dd>Combines all the bare straight imports of the same section in a single line. Won't work with sections which have 'as' imports</dd> 
<dt><b>--nlb</b>, <b>--no-lines-before</b> NO_LINES_BEFORE</dt> 
<dd>Sections which should not be split with previous by empty lines</dd> 
<dt><b>--src</b>, <b>--src-path</b> SRC_PATHS</dt> 
<dd>Add an explicitly defined source path (modules within src paths have their imports automatically categorized as first_party). Glob expansion (`*` and `**`) is supported for this option.</dd> 
<dt><b>-b</b>, <b>--builtin</b> KNOWN_STANDARD_LIBRARY</dt> 
<dd>Force isort to recognize a module as part of Python's standard library.</dd> 
<dt><b>--extra-builtin</b> EXTRA_STANDARD_LIBRARY</dt> 
<dd>Extra modules to be included in the list of ones in Python's standard library.</dd> 
<dt><b>-f</b>, <b>--future</b> KNOWN_FUTURE_LIBRARY</dt> 
<dd>Force isort to recognize a module as part of Python's internal future compatibility libraries. WARNING: this overrides the behavior of __future__ handling and therefore can result in code that can't execute. If you're looking to add dependencies such as six, a better option is to create another section below <b>--future</b> using custom sections. See: https://github.com/PyCQA/isort#custom-sections-andordering and the discussion here: https://github.com/PyCQA/isort/issues/1463.</dd> 
<dt><b>-o</b>, <b>--thirdparty</b> KNOWN_THIRD_PARTY</dt> 
<dd>Force isort to recognize a module as being part of a third party library.</dd> 
<dt><b>-p</b>, <b>--project</b> KNOWN_FIRST_PARTY</dt> 
<dd>Force isort to recognize a module as being part of the current python project.</dd> 
<dt><b>--known-local-folder</b> KNOWN_LOCAL_FOLDER</dt> 
<dd>Force isort to recognize a module as being a local folder. Generally, this is reserved for relative imports (from . import module).</dd> 
<dt><b>--virtual-env</b> VIRTUAL_ENV</dt> 
<dd>Virtual environment to use for determining whether a package is third-party</dd> 
<dt><b>--conda-env</b> CONDA_ENV</dt> 
<dd>Conda environment to use for determining whether a package is third-party</dd> 
<dt><b>--py</b>, <b>--python-version</b> {all,2,27,3,310,311,312,313,36,37,38,39,auto}</dt> 
<dd>Tells isort to set the known standard library based on the specified Python version. Default is to assume any Python 3 version could be the target, and use a union of all stdlib modules across versions. If auto is specified, the version of the interpreter used to run isort (currently: 313) will be used.</dd> 
<dt>_</dt> 
<dd>_</dd> 
<dt>(_) ___</dt> 
<dd>___ _ __| |_</dd> 
<dt>| |/ _/ / _ \/ '__</dt> 
<dd>_/</dd> 
<dt>| |\__ \/\_\/| |</dt> 
<dd>| |_</dd> 
<dt>|_|\___/\___/\_/</dt> 
<dd>\_/</dd>
<dd>isort your imports, so you don't have to.</dd> 
 
<dd>VERSION 6.0.0</dd></dl> <h2>SEE ALSO</h2>
<p>Additional documentation for isort is available online at</p>
<dl> 
<dt>https://pycqa.github.io/isort/</dt> 

</dl>
