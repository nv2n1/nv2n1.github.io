---
title: "cmake-format(1)"
name: "cmake-format"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmake-format/"
description: "cmake-format – Parse cmake listfiles and format them nicely."
---

<p>cmake-format – Parse cmake listfiles and format them nicely.</p> <h2>SYNOPSIS</h2>
<pre><code>cmake-format [-h] [--dump-config {yaml,json,python} | -i | -o OUTFILE_PATH] [-c CONFIG_FILE] infilepath [infilepath ...]</code></pre><h2>DESCRIPTION</h2>
<p>Parse cmake listfiles and format them nicely.</p>
<p>Formatting is configurable by providing a configuration file. The configuration file can be in json, yaml, or python format. If no configuration file is specified on the command line, cmake-format will attempt to find a suitable configuration for each ``inputpath`` by checking recursively checking it's parent directory up to the root of the filesystem. It will return the first file it finds with a filename that matches '\.?cmake-format(.yaml|.json|.py)'.</p>
<p>cmake-format can spit out the default configuration for you as starting point for customization. Run with `--dump-config [yaml|json|python]`.</p>

<dl> 
<dt><b>infilepaths</b></dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-l</b> <i>{error,warning,info,debug}</i>, <b>--log-level</b> <i>{error,warning,info,debug}</i></dt> 
 
<dt><b>--dump-config</b> <i>[{yaml,json,python}]</i></dt> 
<dd>If specified, print the default configuration to stdout and exit  </dd> 
<dt><b>--dump</b> <i>{lex,parse,parsedb,layout,markup}</i></dt> 
 
<dt><b>--no-help</b></dt> 
<dd>When used with --dump-config, will omit helptext comments in the output  </dd> 
<dt><b>--no-default</b></dt> 
<dd>When used with --dump-config, will omit any unmodified configuration value.  </dd> 
<dt><b>-i</b>, <b>--in-place</b></dt> 
 
<dt><b>--check</b></dt> 
<dd>Exit with status code 0 if formatting would not change file contents, or status code 1 if it would  </dd> 
<dt><b>-o</b> <i>OUTFILE_PATH</i>, <b>--outfile-path</b> <i>OUTFILE_PATH</i></dt> 
<dd>Where to write the formatted file. Default is stdout.  </dd> 
<dt><b>-c</b> <i>CONFIG_FILES [CONFIG_FILES ...]</i>, <b>--config-files</b> <i>CONFIG_FILES [CONFIG_FILES ...]</i></dt> 
<dd>path to configuration file(s)  </dd>
</dl> <h2>OPTIONS AFFECTING LISTFILE PARSING</h2>
<dl> 
<dt><b>--vartags</b> <i>[VARTAGS ...]</i></dt> 
<dd>Specify variable tags.  </dd> 
<dt><b>--proptags</b> <i>[PROPTAGS ...]</i></dt> 
<dd>Specify property tags.  </dd>
</dl> <h2>OPTIONS AFFECTING FORMATTING.</h2>
<dl> 
<dt><b>--disable</b> <i>[DISABLE]</i></dt> 
<dd>Disable formatting entirely, making cmake-format a no-op  </dd> 
<dt><b>--line-width</b> <i>LINE_WIDTH</i></dt> 
<dd>How wide to allow formatted cmake files  </dd> 
<dt><b>--tab-size</b> <i>TAB_SIZE</i></dt> 
<dd>How many spaces to tab for indent  </dd> 
<dt><b>--use-tabchars</b> <i>[USE_TABCHARS]</i></dt> 
<dd>If true, lines are indented using tab characters (utf-8 0x09) instead of &lt;tab_size&gt; space characters (utf-8 0x20). In cases where the layout would require a fractional tab character, the behavior of the fractional indentation is governed by &lt;fractional_tab_policy&gt;  </dd> 
<dt><b>--fractional-tab-policy</b> <i>{use-space,round-up}</i></dt> 
<dd>If &lt;use_tabchars&gt; is True, then the value of this variable indicates how fractional indentions are handled during whitespace replacement. If set to 'use-space', fractional indentation is left as spaces (utf-8 0x20). If set to `round-up` fractional indentation is replaced with a single tab character (utf-8 0x09) effectively shifting the column to the next tabstop  </dd> 
<dt><b>--max-subgroups-hwrap</b> <i>MAX_SUBGROUPS_HWRAP</i></dt> 
<dd>If an argument group contains more than this many sub-groups (parg or kwarg groups) then force it to a vertical layout.  </dd> 
<dt><b>--max-pargs-hwrap</b> <i>MAX_PARGS_HWRAP</i></dt> 
<dd>If a positional argument group contains more than this many arguments, then force it to a vertical layout.  </dd> 
<dt><b>--max-rows-cmdline</b> <i>MAX_ROWS_CMDLINE</i></dt> 
<dd>If a cmdline positional group consumes more than this many lines without nesting, then invalidate the layout (and nest)  </dd> 
<dt><b>--separate-ctrl-name-with-space</b> <i>[SEPARATE_CTRL_NAME_WITH_SPACE]</i></dt> 
<dd>If true, separate flow control names from their parentheses with a space  </dd> 
<dt><b>--separate-fn-name-with-space</b> <i>[SEPARATE_FN_NAME_WITH_SPACE]</i></dt> 
<dd>If true, separate function names from parentheses with a space  </dd> 
<dt><b>--dangle-parens</b> <i>[DANGLE_PARENS]</i></dt> 
<dd>If a statement is wrapped to more than one line, than dangle the closing parenthesis on its own line.  </dd> 
<dt><b>--dangle-align</b> <i>{prefix,prefix-indent,child,off}</i></dt> 
<dd>If the trailing parenthesis must be 'dangled' on its on line, then align it to this reference: `prefix`: the start of the statement, `prefix-indent`: the start of the statement, plus one indentation level, `child`: align to the column of the arguments  </dd> 
<dt><b>--min-prefix-chars</b> <i>MIN_PREFIX_CHARS</i></dt> 
<dd>If the statement spelling length (including space and parenthesis) is smaller than this amount, then force reject nested layouts.  </dd> 
<dt><b>--max-prefix-chars</b> <i>MAX_PREFIX_CHARS</i></dt> 
<dd>If the statement spelling length (including space and parenthesis) is larger than the tab width by more than this amount, then force reject un-nested layouts.  </dd> 
<dt><b>--max-lines-hwrap</b> <i>MAX_LINES_HWRAP</i></dt> 
<dd>If a candidate layout is wrapped horizontally but it exceeds this many lines, then reject the layout.  </dd> 
<dt><b>--line-ending</b> <i>{windows,unix,auto}</i></dt> 
<dd>What style line endings to use in the output.  </dd> 
<dt><b>--command-case</b> <i>{lower,upper,canonical,unchanged}</i></dt> 
<dd>Format command names consistently as 'lower' or 'upper' case  </dd> 
<dt><b>--keyword-case</b> <i>{lower,upper,unchanged}</i></dt> 
<dd>Format keywords consistently as 'lower' or 'upper' case  </dd> 
<dt><b>--always-wrap</b> <i>[ALWAYS_WRAP ...]</i></dt> 
<dd>A list of command names which should always be wrapped  </dd> 
<dt><b>--enable-sort</b> <i>[ENABLE_SORT]</i></dt> 
<dd>If true, the argument lists which are known to be sortable will be sorted lexicographicall  </dd> 
<dt><b>--autosort</b> <i>[AUTOSORT]</i></dt> 
<dd>If true, the parsers may infer whether or not an argument list is sortable (without annotation).  </dd> 
<dt><b>--require-valid-layout</b> <i>[REQUIRE_VALID_LAYOUT]</i></dt> 
<dd>By default, if cmake-format cannot successfully fit everything into the desired linewidth it will apply the last, most aggressive attempt that it made. If this flag is True, however, cmake-format will print error, exit with non-zero status code, and write-out nothing  </dd>
</dl> <h2>OPTIONS AFFECTING COMMENT REFLOW AND FORMATTING.</h2>
<dl> 
<dt><b>--bullet-char</b> <i>BULLET_CHAR</i></dt> 
<dd>What character to use for bulleted lists  </dd> 
<dt><b>--enum-char</b> <i>ENUM_CHAR</i></dt> 
<dd>What character to use as punctuation after numerals in an enumerated list  </dd> 
<dt><b>--first-comment-is-literal</b> <i>[FIRST_COMMENT_IS_LITERAL]</i></dt> 
<dd>If comment markup is enabled, don't reflow the first comment block in each listfile. Use this to preserve formatting of your copyright/license statements.  </dd> 
<dt><b>--literal-comment-pattern</b> <i>LITERAL_COMMENT_PATTERN</i></dt> 
<dd>If comment markup is enabled, don't reflow any comment block which matches this (regex) pattern. Default is `None` (disabled).  </dd> 
<dt><b>--fence-pattern</b> <i>FENCE_PATTERN</i></dt> 
<dd>Regular expression to match preformat fences in comments default= ``r'^\s*([`~]{3}[`~]*)(.*)$'``  </dd> 
<dt><b>--ruler-pattern</b> <i>RULER_PATTERN</i></dt> 
<dd>Regular expression to match rulers in comments default= ``r'^\s*[^\w\s]{3}.*[^\w\s]{3}$'``  </dd> 
<dt><b>--explicit-trailing-pattern</b> <i>EXPLICIT_TRAILING_PATTERN</i></dt> 
<dd>If a comment line matches starts with this pattern then it is explicitly a trailing comment for the preceding argument. Default is '#&lt;'  </dd> 
<dt><b>--hashruler-min-length</b> <i>HASHRULER_MIN_LENGTH</i></dt> 
<dd>If a comment line starts with at least this many consecutive hash characters, then don't lstrip() them off. This allows for lazy hash rulers where the first hash char is not separated by space  </dd> 
<dt><b>--canonicalize-hashrulers</b> <i>[CANONICALIZE_HASHRULERS]</i></dt> 
<dd>If true, then insert a space between the first hash char and remaining hash chars in a hash ruler, and normalize its length to fill the column  </dd> 
<dt><b>--enable-markup</b> <i>[ENABLE_MARKUP]</i></dt> 
<dd>enable comment markup parsing and reflow  </dd>
</dl> <h2>OPTIONS AFFECTING THE LINTER</h2>
<dl> 
<dt><b>--disabled-codes</b> <i>[DISABLED_CODES ...]</i></dt> 
<dd>a list of lint codes to disable  </dd> 
<dt><b>--function-pattern</b> <i>FUNCTION_PATTERN</i></dt> 
<dd>regular expression pattern describing valid function names  </dd> 
<dt><b>--macro-pattern</b> <i>MACRO_PATTERN</i></dt> 
<dd>regular expression pattern describing valid macro names  </dd> 
<dt><b>--global-var-pattern</b> <i>GLOBAL_VAR_PATTERN</i></dt> 
<dd>regular expression pattern describing valid names for variables with global (cache) scope  </dd> 
<dt><b>--internal-var-pattern</b> <i>INTERNAL_VAR_PATTERN</i></dt> 
<dd>regular expression pattern describing valid names for variables with global scope (but internal semantic)  </dd> 
<dt><b>--local-var-pattern</b> <i>LOCAL_VAR_PATTERN</i></dt> 
<dd>regular expression pattern describing valid names for variables with local scope  </dd> 
<dt><b>--private-var-pattern</b> <i>PRIVATE_VAR_PATTERN</i></dt> 
<dd>regular expression pattern describing valid names for privatedirectory variables  </dd> 
<dt><b>--public-var-pattern</b> <i>PUBLIC_VAR_PATTERN</i></dt> 
<dd>regular expression pattern describing valid names for public directory variables  </dd> 
<dt><b>--argument-var-pattern</b> <i>ARGUMENT_VAR_PATTERN</i></dt> 
<dd>regular expression pattern describing valid names for function/macro arguments and loop variables.  </dd> 
<dt><b>--keyword-pattern</b> <i>KEYWORD_PATTERN</i></dt> 
<dd>regular expression pattern describing valid names for keywords used in functions or macros  </dd> 
<dt><b>--max-conditionals-custom-parser</b> <i>MAX_CONDITIONALS_CUSTOM_PARSER</i></dt> 
<dd>In the heuristic for C0201, how many conditionals to match within a loop in before considering the loop a parser.  </dd> 
<dt><b>--min-statement-spacing</b> <i>MIN_STATEMENT_SPACING</i></dt> 
<dd>Require at least this many newlines between statements  </dd> 
<dt><b>--max-statement-spacing</b> <i>MAX_STATEMENT_SPACING</i></dt> 
<dd>Require no more than this many newlines between statements  </dd> 
<dt><b>--max-returns</b> <i>MAX_RETURNS</i></dt> 
 
<dt><b>--max-branches</b> <i>MAX_BRANCHES</i></dt> 
 
<dt><b>--max-arguments</b> <i>MAX_ARGUMENTS</i></dt> 
 
<dt><b>--max-localvars</b> <i>MAX_LOCALVARS</i></dt> 
 
<dt><b>--max-statements</b> <i>MAX_STATEMENTS</i></dt> 

</dl> <h2>OPTIONS AFFECTING FILE ENCODING</h2>
<dl> 
<dt><b>--emit-byteorder-mark</b> <i>[EMIT_BYTEORDER_MARK]</i></dt> 
<dd>If true, emit the unicode byte-order mark (BOM) at the start of the file  </dd> 
<dt><b>--input-encoding</b> <i>INPUT_ENCODING</i></dt> 
<dd>Specify the encoding of the input file. Defaults to utf-8  </dd> 
<dt><b>--output-encoding</b> <i>OUTPUT_ENCODING</i></dt> 
<dd>Specify the encoding of the output file. Defaults to utf-8. Note that cmake only claims to support utf-8 so be careful when using anything else  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Josh Bialkowski</pre>
<pre>josh.bialkowski@gmail.com</pre>
 <h2>DISTRIBUTION</h2>
<p>The latest version of cmake-format may be downloaded from <a href="https://github.com/cheshirekow/cmake_format">https://github.com/cheshirekow/cmake_format</a></p>
