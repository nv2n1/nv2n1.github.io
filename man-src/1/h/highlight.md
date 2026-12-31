---

title: "highlight(1)"
name: "highlight"
section: "1"
letter: "h"
url: "/docs/linux/man/1-highlight/"
description: "Highlight – a universal sourcecode to formatted text converter"
---

<p>Highlight – a universal sourcecode to formatted text converter</p>
 <h2>SYNOPSIS</h2>
<pre><code>highlight [OPTIONS]... [FILES]...</code></pre><h2>DESCRIPTION</h2>
<p><b>Highlight</b> converts sourcecode to HTML, XHTML, RTF, ODT, LaTeX, TeX, BBCode, Pango markup, SVG, XTERM or ANSI escape sequences. There are several colour themes available. <b>Highlight</b> recognizes keywords, numbers, strings, comments, symbols and preprocessor directives. It supports about 180 programming languages, which are defined in Lua scripts.</p>

<p>It's easily possible to enhance highlight's database of programming languages and colour themes. See the README file for details.</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-B</b>, <b>--batch-recursive</b>=&lt;<i>wildcard</i>&gt;</dt> 
<dd>convert all files matching the wildcard (uses recursive search)</dd> 
<dt><b>-D</b>, <b>--data-dir</b>=&lt;<i>path</i>&gt;</dt> 
<dd>set path to highlight data directory</dd> 
<dt><b>--config-file</b>=&lt;<i>file</i>&gt;</dt> 
<dd>set path to a lang or theme file</dd> 
<dt><b>-h</b>, <b>--help</b>[=<i>topic</i>]</dt> 
<dd>print this help or a topic description &lt;topic&gt; = [syntax, theme, plugin, config]</dd> 
<dt><b>-i</b>, <b>--input</b>=&lt;<i>file</i>&gt;</dt> 
<dd>name of input file</dd> 
<dt><b>-o</b>, <b>--output</b>=&lt;<i>file</i>&gt;</dt> 
<dd>name of output file</dd> 
<dt><b>-d</b>, <b>--outdir</b>=&lt;<i>output directory</i>&gt;</dt> 
<dd>name of output directory</dd> 
<dt><b>-P</b>, <b>--progress</b></dt> 
<dd>print progress bar in batch mode</dd> 
<dt><b>-S</b>, <b>--syntax</b>=&lt;<i>type</i>|<i>path</i>&gt;</dt> 
<dd>set type of source code, necessary if input file suffix is missing. The syntax may also be defined as path of the language file.</dd> 
<dt><b>--syntax-by-name</b>=&lt;<i>name</i>&gt;</dt> 
<dd>specify type of source code by given name. Will not read a file of this name, useful for stdin and to determine the syntax of the file before piping its content to highlight. This option overrides --syntax.</dd> 
<dt><b>--syntax-supported</b></dt> 
<dd>test if the given syntax can be loaded and print the result (assumes -S or --syntax-by-name)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print debug info to stderr; repeat to show more information</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress progress info in batch mode</dd> 
<dt><b>--force</b>[=<i>syntax</i>]</dt> 
<dd>generate output if input syntax is unknown. The fallback syntax may be set here, Plain Text is default.</dd> 
<dt><b>--list-scripts</b>=&lt;<i>type</i>&gt;</dt> 
<dd>list installed scripts &lt;type&gt; = [langs, themes, plugins]</dd> 
<dt><b>--list-cat</b>=&lt;<i>categories</i>&gt;</dt> 
<dd>filter the scripts by the given categories (example: --list-cat='source;script')</dd> 
<dt><b>--max-size</b>=&lt;<i>size</i>&gt;</dt> 
<dd>set maximum input file size (examples: 512M, 1G; default: 256M)</dd> 
<dt><b>--plug-in</b>=&lt;<i>script</i>&gt;</dt> 
<dd>execute Lua plug-in script; repeat option to apply multiple plug-ins</dd> 
<dt><b>--plug-in-param</b></dt> 
<dd>set plug-in input parameter. This might be an input file name (ie. 'tags').</dd> 
<dt><b>--print-config</b></dt> 
<dd>print path configuration</dd> 
<dt><b>--print-style</b></dt> 
<dd>print stylesheet only (see --style-outfile)</dd> 
<dt><b>--skip</b>=&lt;<i>list</i>&gt;</dt> 
<dd>ignore listed unknown file types (example: --skip='bak;c~;h~')</dd> 
<dt><b>--stdout</b></dt> 
<dd>output to stdout (batch mode, --print-style)</dd> 
<dt><b>--validate-input</b></dt> 
<dd>test if input is a valid text file</dd> 
<dt><b>--service-mode</b></dt> 
<dd>run in service mode, not stopping until signaled</dd> 
<dt><b>--version</b></dt> 
<dd>print version and copyright info  </dd>
</dl> <h2>OUTPUT FORMATTING OPTIONS</h2>
<dl> 
<dt><b>-O</b>, <b>--out-format</b>=&lt;<i>format</i>&gt;</dt> 
<dd>output file in given format &lt;format&gt;=[html, xhtml, latex, tex, rtf, odt, ansi, xterm256, truecolor, bbcode, pango, svg]</dd> 
<dt><b>-c</b>, <b>--style-outfile</b>=&lt;<i>file</i>&gt;</dt> 
<dd>name of style definition file</dd> 
<dt><b>-T</b>, <b>--doc-title</b></dt> 
<dd>document title</dd> 
<dt><b>-e</b>, <b>--style-infile</b>=&lt;<i>file</i>&gt;</dt> 
<dd>name of file to be included in style-outfile</dd> 
<dt><b>-f</b>, <b>--fragment</b></dt> 
<dd>omit header and footer of the output document (see --keep-injections)</dd> 
<dt><b>-F</b>, <b>--reformat</b>=&lt;<i>style</i>&gt;</dt> 
<dd>reformat output in given style. &lt;style&gt;=[allman, gnu, google, horstmann, java, kr, linux, lisp, mozilla, otbs, pico, vtk, ratliff, stroustrup, webkit, whitesmith]</dd> 
<dt><b>-I</b>, <b>--include-style</b></dt> 
<dd>include style definition in output</dd> 
<dt><b>-J</b>, <b>--line-length</b>=&lt;<i>num</i>&gt;</dt> 
<dd>line length before wrapping (see -V, -W)</dd> 
<dt><b>-j</b>, <b>--line-number-length</b>=&lt;<i>num</i>&gt;</dt> 
<dd>line number length incl. left padding. Default length: 5</dd> 
<dt><b>-k</b>, <b>--font</b>=&lt;<i>font</i>&gt;</dt> 
<dd>set font (specific to output format)</dd> 
<dt><b>-K</b>, <b>--font-size</b>=&lt;<i>num?</i>&gt;</dt> 
<dd>set font size (specific to output format)</dd> 
<dt><b>-l</b>, <b>--line-numbers</b></dt> 
<dd>print line numbers in output file</dd> 
<dt><b>-m</b>, <b>--line-number-start</b>=&lt;<i>cnt</i>&gt;</dt> 
<dd>start line numbering with cnt (assumes -l)</dd> 
<dt><b>--line-range</b>=&lt;<i>start</i>-<i>end</i>&gt;</dt> 
<dd>output only lines from number &lt;start&gt; to &lt;end&gt;</dd> 
<dt><b>-s</b>, <b>--style</b>=&lt;<i>style name</i>|<i>path</i>&gt;</dt> 
<dd>set highlighting style (theme). Add 'base16/' prefix to use a Base16 theme. The theme may also be defined as path of the theme file.</dd> 
<dt><b>-t</b> <b>--replace-tabs</b>=&lt;<i>num</i>&gt;</dt> 
<dd>replace tabs by num spaces</dd> 
<dt><b>-u</b>, <b>--encoding</b>=&lt;<i>enc</i>&gt;</dt> 
<dd>set output encoding which matches input file encoding; omit encoding information if set to &quot;NONE&quot;</dd> 
<dt><b>-V</b>, <b>--wrap-simple</b></dt> 
<dd>wrap lines after 80 (default) characters without indenting function parameters and statements.</dd> 
<dt><b>-W</b>, <b>--wrap</b></dt> 
<dd>wrap lines after 80 (default) characters (use with caution).</dd> 
<dt><b>-z</b>, <b>--zeroes</b></dt> 
<dd>fill leading space of line numbers with zeroes</dd> 
<dt><b>--isolate</b></dt> 
<dd>output each syntax token in separate tags (verbose output)</dd> 
<dt><b>--keep-injections</b></dt> 
<dd>output plug-in header and footer injections in spite of -f</dd> 
<dt><b>--kw-case</b>=&lt;<i>upper</i>|<i>lower</i>|<i>capitalize</i>&gt;</dt> 
<dd>output all keywords in given case if language is not case sensitive</dd> 
<dt><b>--no-trailing-nl</b>[=<i>mode</i>]</dt> 
<dd>omit trailing newline. If mode is &quot;empty-file&quot;, omit only for empty input</dd> 
<dt><b>--no-version-info</b></dt> 
<dd>omit version info comment</dd> 
<dt><b>--wrap-no-numbers</b></dt> 
<dd>omit line numbers of wrapped lines (assumes -l)  </dd>
</dl> <h2>(X)HTML OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--anchors</b></dt> 
<dd>attach anchors to line numbers (HTML only)</dd> 
<dt><b>-y</b>, <b>--anchor-prefix</b>=&lt;<i>str</i>&gt;</dt> 
<dd>set anchor name prefix</dd> 
<dt><b>-N</b>, <b>--anchor-filename</b></dt> 
<dd>use input file name as anchor name</dd> 
<dt><b>-C</b>, <b>--print-index</b></dt> 
<dd>print index file with links to all output files</dd> 
<dt><b>-n</b>, <b>--ordered-list</b></dt> 
<dd>print lines as ordered list items</dd> 
<dt><b>--class-name</b>=&lt;<i>str</i>&gt;</dt> 
<dd>set CSS class name prefix; omit class name if set to &quot;NONE&quot;</dd> 
<dt><b>--inline-css</b></dt> 
<dd>output CSS within each tag (verbose output)</dd> 
<dt><b>--enclose-pre</b></dt> 
<dd>enclose fragmented output with pre tag (assumes -f)  </dd>
</dl> <h2>LATEX OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--babel</b></dt> 
<dd>disable Babel package shorthands</dd> 
<dt><b>-r</b>, <b>--replace-quotes</b></dt> 
<dd>replace double quotes by \dq</dd> 
<dt><b>--beamer</b></dt> 
<dd>adapt output for the Beamer package</dd> 
<dt><b>--pretty-symbols</b></dt> 
<dd>improve appearance of brackets and other symbols  </dd>
</dl> <h2>RTF OPTIONS</h2>
<dl> 
<dt><b>--page-color</b></dt> 
<dd>include page color attributes</dd> 
<dt><b>-x</b>, <b>--page-size</b>=&lt;<i>size</i>&gt;</dt> 
<dd>set page size, &lt;size&gt;=[a3, a4, a5, b4, b5, b6, letter]</dd> 
<dt><b>--char-styles</b></dt> 
<dd>include character stylesheets  </dd>
</dl> <h2>SVG OPTIONS</h2>
<dl> 
<dt><b>--height</b>=&lt;<i>h</i>&gt;</dt> 
<dd>set image height (units allowed)</dd> 
<dt><b>--width</b>=&lt;<i>w</i>&gt;</dt> 
<dd>set image size (see --height)  </dd>
</dl> <h2>TERMINAL ESCAPE OUTPUT OPTIONS (XTERM256 OR TRUECOLOR)</h2>
<dl> 
<dt><b>--canvas</b>[=<i>width</i>]</dt> 
<dd>set background colour padding (default: 80)  </dd>
</dl> <h2>LANGUAGE SERVER OPTIONS</h2>
<dl> 
<dt><b>--ls-profile</b>=&lt;<i>server</i>&gt;</dt> 
<dd>load LSP configuration from lsp.conf</dd> 
<dt><b>--ls-delay</b>=&lt;<i>ms</i>&gt;</dt> 
<dd>set server initialization delay in milliseconds</dd> 
<dt><b>--ls-exec</b>=&lt;<i>bin</i>&gt;</dt> 
<dd>set server executable name</dd> 
<dt><b>--ls-option</b>=&lt;<i>option</i>&gt;</dt> 
<dd>set server CLI option (can be repeated)</dd> 
<dt><b>--ls-hover</b></dt> 
<dd>execute hover requests (HTML output only)</dd> 
<dt><b>--ls-semantic</b></dt> 
<dd>query server for semantic token types (requires LSP 3.16)</dd> 
<dt><b>--ls-syntax</b>=&lt;<i>lang</i>&gt;</dt> 
<dd>set syntax which is understood by the server</dd> 
<dt><b>--ls-syntax-error</b></dt> 
<dd>retrieve syntax error information (assumes --ls-hover or --ls-semantic)</dd> 
<dt><b>--ls-workspace</b>=&lt;<i>dir</i>&gt;</dt> 
<dd>set workspace directory to initialize the server</dd> 
<dt><b>--ls-legacy</b></dt> 
<dd>do not require a server capabilities response  </dd>
</dl> <h2>ENV VARIABLES</h2>
<p>Highlight recognizes these variables:</p>
<dl> 
<dt><i>HIGHLIGHT_DATADIR</i></dt> 
<dd>sets the path to highlight's configuration scripts</dd> 
<dt><i>HIGHLIGHT_OPTIONS</i></dt> 
<dd>may contain command line options, but no input file paths.  </dd>
</dl> <h2>HINTS</h2>
<p>If no in- or output files are specified, stdin and stdout will be used for in- or output. Reading from stdin can also be triggered by the '-' option.</p>
<p>Default output format: xterm256 or truecolor if appropriate, HTML otherwise.</p>
<p>Style definitions are stored in highlight.css (HTML, XHTML, SVG) or highlight.sty (LaTeX, TeX) if neither -c nor -I is given. For CSS, definitions are stored in the output document header with -I, if -f is also given there will be no style definitions.</p>
<p>Reformatting code (-F) will only work with C, C++, C# and Java input files.</p>
<p>LSP features require absolute input paths and disable reformatting (-F).</p>
 <h2>BUGS</h2>
<p>Wrapping lines with -V or -W will cause faulty highlighting of long single line comments and directives. Using line-range might interfere with multi line syntax elements. Use with caution.</p> <h2>FILES</h2>
<p>The configuration files are stored in <i>/usr/share/highlight/</i>. Language definitions, themes and plugins are located in subdirectories.</p>
<p>Documentation files are stored in <i>/usr/share/doc/highlight/</i>, configuration files in <i>/etc/highlight/</i>.</p>
<p>See README how to install own scripts in the home directory.</p> <h2>EXAMPLES</h2>
<p>Single file conversion:</p>
<p>highlight -o hello.html -i hello.c</p>
<p>highlight -o hello.html hello.c</p>
<p>highlight -o hello.html -S c &lt; hello.c</p>
<p>highlight -S c &lt; hello.c &gt; hello.html</p>
<p>Note that a file highlight.css is created in the current directory.</p>
<p>Batch file processing:</p>
<p>highlight --out-format=xhtml -B '*.cpp' -d /home/you/html_code/</p>
<p>converts all *.cpp files in the current directory and its subdirectories to xhtml files, and stores the output in /home/you/html_code.</p>
<p>highlight --out-format=latex * -d /home/you/latex_code/</p>
<p>converts all files to LaTeX, stored in /home/you/latex_code/.</p>
<p>Use --quiet to improve performance of batch file processing (recommended for usage in shell scripts).</p>
<p>Use highlight --out-format=xterm256 &lt;yourfile&gt; | less -R to display a source file in a terminal.</p>
<p>Run highlight --list-scripts=langs to see all supported syntax types.</p>
 <h2>AUTHORS</h2>
<p>Andre Simon &lt;as@andre-simon.de&gt;</p> <h2>SEE ALSO</h2>
<p>README files and http://www.andre-simon.de/.</p>
