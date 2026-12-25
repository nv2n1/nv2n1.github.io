---
title: "batcat(1)"
name: "batcat"
section: "1"
letter: "b"
url: "/docs/linux/man/1-batcat/"
description: "batcat – a cat(1) clone with syntax highlighting and Git integration."
---

<p>batcat – a <a href="/docs/linux/man/1-cat/">cat</a>(1) clone with syntax highlighting and Git integration.</p> <h2>USAGE</h2>
<dl> 
<dt>batcat [OPTIONS] [FILE]...</dt> 
 
<dt>batcat cache [CACHE-OPTIONS] [--build|--clear]</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>batcat prints the syntax-highlighted content of a collection of FILEs to the terminal. If no FILE is specified, or when FILE is '-', it reads from standard input.</p>
<p>batcat supports a large number of programming and markup languages. It also communicates with <a href="/docs/linux/man/1-git/">git</a>(1) to show modifications with respect to the git index. batcat automatically pipes its output through a pager (by default: less).</p>
<p>Whenever the output of batcat goes to a non-interactive terminal, i.e. when the output is piped into another process or into a file, batcat will act as a drop-in replacement for <a href="/docs/linux/man/1-cat/">cat</a>(1) and fall back to printing the plain file contents, unless an explicit style is requested.</p>
 <h2>OPTIONS</h2>
<p>General remarks: Command-line options like '-l'/'--language' that take values can be specified as either '--language value', '--language=value', '-l value' or '-lvalue'.</p>
<p><b>-A</b>, <b>--show-all</b></p>
<dl> 
 
<dd>Show non-printable characters like space, tab or newline. Use '--tabs' to control the width of the tab-placeholders.</dd>
</dl>
<p><b>--nonprintable-notation</b> &lt;notation&gt;</p>
<dl> 
 
<dd>Specify how to display non-printable characters when using --show-all. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt>caret</dt> 
<dd>Use character sequences like ^G, ^J, ^@, .. to identify non-printable characters</dd> 
<dt>unicode</dt> 
<dd>Use special Unicode code points to identify non-printable characters</dd>
</dl> <p><b>--binary</b> &lt;behavior&gt;</p>
<dl> 
 
<dd>How to treat binary content. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt>no-printing</dt> 
<dd>Do not print any binary content (default)</dd> 
<dt>as-text</dt> 
<dd>Treat binary content as normal text</dd>
</dl> <p><b>--completion</b> &lt;SHELL&gt;</p>
<dl> 
 
<dd>Show shell completion for a certain shell. Possible values: bash, fish, zsh, ps1</dd>
</dl>
<p><b>-p</b>, <b>--plain</b></p>
<dl> 
 
<dd>Only show plain style, no decorations. This is an alias for '--style=plain'. When '-p' is used twice ('-pp'), it also disables automatic paging (alias for '--style=plain <b>--paging</b>=<i>never</i>').</dd>
</dl>
<p><b>-l</b>, <b>--language</b> &lt;language&gt;</p>
<dl> 
 
<dd>Explicitly set the language for syntax highlighting. The language can be specified as a name (like 'C++' or 'LaTeX') or possible file extension (like 'cpp', 'hpp' or 'md'). Use '--list-languages' to show all supported language names and file extensions.</dd>
</dl>
<p><b>-H</b>, <b>--highlight-line</b> &lt;N:M&gt;...</p>
<dl> 
 
<dd>Highlight the specified line ranges with a different background color. For example:</dd>
</dl> <dl> 
<dt>--highlight-line 40</dt> 
<dd>highlights line 40</dd> 
<dt>--highlight-line 30:40</dt> 
<dd>highlights lines 30 to 40</dd> 
<dt>--highlight-line :40</dt> 
<dd>highlights lines 1 to 40</dd> 
<dt>--highlight-line 40:</dt> 
<dd>highlights lines 40 to the end of the file</dd> 
<dt>--highlight-line 30:+10</dt> 
<dd>highlights lines 30 to 40</dd>
</dl> <p><b>--file-name</b> &lt;name&gt;...</p>
<dl> 
 
<dd>Specify the name to display for a file. Useful when piping data to batcat from STDIN when batcat does not otherwise know the filename. Note that the provided file name is also used for syntax detection.</dd>
</dl>
<p><b>-d</b>, <b>--diff</b></p>
<dl> 
 
<dd>Only show lines that have been added/removed/modified with respect to the Git index. Use '--diff-context=N' to control how much context you want to see.</dd>
</dl>
<p><b>--diff-context</b> &lt;N&gt;...</p>
<dl> 
 
<dd>Include N lines of context around added/removed/modified lines when using '--diff'.</dd>
</dl>
<p><b>--tabs</b> &lt;T&gt;</p>
<dl> 
 
<dd>Set the tab width to T spaces. Use a width of 0 to pass tabs through directly</dd>
</dl>
<p><b>--wrap</b> &lt;mode&gt;</p>
<dl> 
 
<dd>Specify the text-wrapping mode (*auto*, never, character). The '--terminal-width' option can be used in addition to control the output width.</dd>
</dl>
<p><b>-S</b>, <b>--chop-long-lines</b></p>
<dl> 
 
<dd>Truncate all lines longer than screen width. Alias for '--wrap=never'.</dd>
</dl>
<p><b>--terminal-width</b> &lt;width&gt;</p>
<dl> 
 
<dd>Explicitly set the width of the terminal instead of determining it automatically. If prefixed with '+' or '-', the value will be treated as an offset to the actual terminal width. See also: '--wrap'.</dd>
</dl>
<p><b>-n</b>, <b>--number</b></p>
<dl> 
 
<dd>Only show line numbers, no other decorations. This is an alias for '--style=numbers'</dd>
</dl>
<p><b>--color</b> &lt;when&gt;</p>
<dl> 
 
<dd>Specify when to use colored output. The automatic mode only enables colors if an interactive terminal is detected. Possible values: *auto*, never, always.</dd>
</dl>
<p><b>--italic-text</b> &lt;when&gt;</p>
<dl> 
 
<dd>Specify when to use ANSI sequences for italic text in the output. Possible values: always, *never*.</dd>
</dl>
<p><b>--decorations</b> &lt;when&gt;</p>
<dl> 
 
<dd>Specify when to use the decorations that have been specified via '--style'. The automatic mode only enables decorations if an interactive terminal is detected. The always mode will show decorations even when piping output. Possible values: *auto*, never, always.</dd>
</dl>
<p><b>-f</b>, <b>--force-colorization</b></p>
<dl> 
 
<dd>Alias for '--decorations=always --color=always'. This is useful if the output of batcat is piped to another program, but you want to keep the colorization/decorations.</dd>
</dl>
<p><b>--paging</b> &lt;when&gt;</p>
<dl> 
 
<dd>Specify when to use the pager. To disable the pager, use '--paging=never' or its alias, <b>-P</b>. To disable the pager permanently, set BAT_PAGER to an empty string. To control which pager is used, see the '--pager' option. Possible values: *auto*, never, always.</dd>
</dl>
<p><b>--pager</b> &lt;command&gt;</p>
<dl> 
 
<dd>Determine which pager is used. This option will override the PAGER and BAT_PAGER environment variables. The default pager is 'less'. If you provide '--pager=builtin', use the built-in 'minus' pager. To control when the pager is used, see the '--paging' option. Example: '--pager &quot;less <b>-RF</b>&quot;'. <p>Note: By default, if the pager is set to 'less' (and no command-line options are specified), 'bat' will pass the following command line options to the pager: '-R'/'--RAW-CONTROL-CHARS', '-F'/'--quit-if-one-screen' and '-X'/'--no-init'. The last option ('-X') is only used for 'less' versions older than 530. The '-R' option is needed to interpret ANSI colors correctly. The second option ('-F') instructs less to exit immediately if the output size is smaller than the vertical size of the terminal. This is convenient for small files because you do not have to press 'q' to quit the pager. The third option ('-X') is needed to fix a bug with the '--quit-if-one-screen' feature in old versions of 'less'. Unfortunately, it also breaks mouse-wheel support in 'less'. If you want to enable mouse-wheel scrolling on older versions of 'less', you can pass just '-R' (as in the example above, this will disable the quit-if-one-screen feature). For less 530 or newer, it should work out of the box.</p> </dd>
</dl>
<p><b>-m</b>, <b>--map-syntax</b> &lt;glob-pattern:syntax-name&gt;...</p>
<dl> 
 
<dd>Map a glob pattern to an existing syntax name. The glob pattern is matched on the full path and the filename. For example, to highlight *.build files with the Python syntax, use -m '*.build:Python'. To highlight files named '.myignore' with the Git Ignore syntax, use -m '.myignore:Git Ignore'. Note that the right-hand side is the *name* of the syntax, not a file extension.</dd>
</dl>
<p><b>--ignored-suffix</b> &lt;ignored-suffix&gt;</p>
<dl> 
 
<dd>Ignore extension. For example: 'bat --ignored-suffix &quot;.dev&quot; my_file.json.dev' will use JSON syntax, and ignore '.dev'</dd>
</dl>
<p><b>--theme</b> &lt;theme&gt;</p>
<dl> 
 
<dd>Set the theme for syntax highlighting. Use <b>--list-themes</b> to see all available themes. To set a default theme, add the <b>--theme=&quot;...&quot;</b> option to the configuration file or export the <b>BAT_THEME</b> environment variable (e.g.: <b>export BAT_THEME=&quot;...&quot;</b>). <p>Special values:</p> </dd>
</dl> <dl> 
<dt>auto (<i>default</i>)</dt> 
<dd>Picks a dark or light theme depending on the terminal's colors. Use <b>--theme-light</b> and <b>--theme-dark</b> to customize the selected theme.</dd> 
<dt>auto:always</dt> 
<dd>Variation of <b>auto</b> where where the terminal's colors are detected even when the output is redirected.</dd> 
<dt>auto:system (macOS only)</dt> 
<dd>Variation of <b>auto</b> where the color scheme is detected from the system-wide preference instead.</dd> 
<dt>dark</dt> 
<dd>Use the dark theme specified by <b>--theme-dark</b>.</dd> 
<dt>light</dt> 
<dd>Use the light theme specified by <b>--theme-light</b>.</dd>
</dl> <p><b>--theme-dark</b> &lt;theme&gt;</p>
<dl> 
 
<dd>Sets the theme name for syntax highlighting used when the terminal uses a dark background. To set a default theme, add the <b>--theme-dark=&quot;...&quot;</b> option to the configuration file or export the <b>BAT_THEME_DARK</b> environment variable (e.g. <b>export BAT_THEME_DARK=&quot;...&quot;</b>). This option only has an effect when <b>--theme</b> option is set to <b>auto</b> or <b>dark</b>.</dd>
</dl>
<p><b>--theme-light</b> &lt;theme&gt;</p>
<dl> 
 
<dd>Sets the theme name for syntax highlighting used when the terminal uses a light background. To set a default theme, add the <b>--theme-light=&quot;...&quot;</b> option to the configuration file or export the <b>BAT_THEME_LIGHT</b> environment variable (e.g. <b>export BAT_THEME_LIGHT=&quot;...&quot;</b>). This option only has an effect when <b>--theme</b> option is set to <b>auto</b> or <b>light</b>.</dd>
</dl>
<p><b>--list-themes</b></p>
<dl> 
 
<dd>Display a list of supported themes for syntax highlighting.</dd>
</dl>
<p><b>-s</b>, <b>--squeeze-blank</b></p>
<dl> 
 
<dd>Squeeze consecutive empty lines into a single empty line.</dd>
</dl>
<p><b>--squeeze-limit</b> &lt;squeeze-limit&gt;</p>
<dl> 
 
<dd>Set the maximum number of consecutive empty lines to be printed.</dd>
</dl>
<p><b>--strip-ansi</b> &lt;when&gt;</p>
<dl> 
 
<dd>Specify when to strip ANSI escape sequences from the input. The automatic mode will remove escape sequences unless the syntax highlighting language is plain text. Possible values: auto, always, *never*.</dd>
</dl>
<p><b>--style</b> &lt;style-components&gt;</p>
<dl> 
 
<dd>Configure which elements (line numbers, file headers, grid borders, Git modifications, ..) to display in addition to the file contents. The argument is a comma-separated list of components to display (e.g. 'numbers,changes,grid') or a pre-defined style ('full'). To set a default style, add the '--style=&quot;..&quot;' option to the configuration file or export the BAT_STYLE environment variable (e.g.: export BAT_STYLE=&quot;..&quot;).</dd> 
 
<dd>When styles are specified in multiple places, the &quot;nearest&quot; set of styles take precedence. The command-line arguments are the highest priority, followed by the BAT_STYLE environment variable, and then the configuration file. If any set of styles consists entirely of components prefixed with &quot;+&quot; or &quot;-&quot;, it will modify the previous set of styles instead of replacing them.</dd> 
 
<dd>By default, the following components are enabled: changes, grid, header-filename, numbers, snip</dd> 
 
<dd>Possible values: *default*, full, auto, plain, changes, header, header-filename, header-filesize, grid, rule, numbers, snip.</dd>
</dl>
<p><b>-r</b>, <b>--line-range</b> &lt;N:M&gt;...</p>
<dl> 
 
<dd>Only print the specified range of lines for each file. For example:</dd>
</dl> <dl> 
<dt>--line-range 30:40</dt> 
<dd>prints lines 30 to 40</dd> 
<dt>--line-range :40</dt> 
<dd>prints lines 1 to 40</dd> 
<dt>--line-range 40:</dt> 
<dd>prints lines 40 to the end of the file</dd> 
<dt>--line-range 30:+10</dt> 
<dd>prints lines 30 to 40</dd>
</dl> <p><b>-L</b>, <b>--list-languages</b></p>
<dl> 
 
<dd>Display a list of supported languages for syntax highlighting.</dd>
</dl>
<p><b>-u</b>, <b>--unbuffered</b></p>
<dl> 
 
<dd>This option exists for POSIX-compliance reasons ('u' is for 'unbuffered'). The output is always unbuffered - this option is simply ignored.</dd>
</dl>
<p><b>--no-custom-assets</b></p>
<dl> 
 
<dd>Do not load custom assets.</dd>
</dl>
<p><b>--config-dir</b></p>
<dl> 
 
<dd>Show bat's configuration directory.</dd>
</dl>
<p><b>--cache-dir</b></p>
<dl> 
 
<dd>Show bat's cache directory.</dd>
</dl>
<p><b>--diagnostic</b></p>
<dl> 
 
<dd>Show diagnostic information for bug reports.</dd>
</dl>
<p><b>--acknowledgements</b></p>
<dl> 
 
<dd>Show acknowledgements.</dd>
</dl>
<p><b>--set-terminal-title</b></p>
<dl> 
 
<dd>Sets terminal title to filenames when using a pager.</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print this help message.</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show version information.</dd>
</dl> <h2>POSITIONAL ARGUMENTS</h2>
<p><b>&lt;FILE&gt;...</b></p>
<dl> 
 
<dd>Files to print and concatenate. Use a dash ('-') or no argument at all to read from standard input.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<p><b>cache</b> - Modify the syntax-definition and theme cache.</p> <h2>FILES</h2>
<p>batcat can also be customized with a configuration file. The location of the file is dependent on your operating system. To get the default path for your system, call:</p>
<p><b>batcat --config-file</b></p>
<p>Alternatively, you can use the BAT_CONFIG_PATH environment variable to point batcat to a non-default location of the configuration file.</p>
<p>To generate a default configuration file, call:</p>
<p><b>batcat --generate-config-file</b></p>
<p>These are related options:</p>
<p><b>--config-file</b></p>
<dl> 
 
<dd>Show path to the configuration file.</dd>
</dl>
<p><b>--generate-config-file</b></p>
<dl> 
 
<dd>Generates a default configuration file.</dd>
</dl>
<p><b>--no-config</b></p>
<dl> 
 
<dd>Do not use the configuration file.</dd>
</dl> <h2>ADDING CUSTOM LANGUAGES</h2>
<p>batcat supports Sublime Text <b>.sublime-syntax</b> language files, and can be customized to add additional languages to your local installation. To do this, add the <b>.sublime-syntax</b> language files to `<b>$(batcat --config-dir)/syntaxes</b>` and run `<b>batcat cache --build</b>`.</p>
<p><b>Example:</b></p>

<p>mkdir -p &quot;$(batcat --config-dir)/syntaxes&quot;
<br/>
cd &quot;$(batcat --config-dir)/syntaxes&quot;</p><p># Put new '.sublime-syntax' language definition files <br/> # in this folder (or its subdirectories), for example: <br/> git clone https://github.com/tellnobody1/sublime-purescript-syntax</p>
<p># And then build the cache. <br/> batcat cache --build</p> <p>Once the cache is built, the new language will be visible in `<b>batcat --list-languages</b>`. <br/> If you ever want to remove the custom languages, you can clear the cache with `<b>batcat cache --clear</b>`.</p>
 <h2>ADDING CUSTOM THEMES</h2>
<p>Similarly to custom languages, batcat supports Sublime Text <b>.tmTheme</b> themes. These can be installed to `<b>$(batcat --config-dir)/themes</b>`, and are added to the cache with `<b>batcat cache --build`.</b></p>
 <h2>INPUT PREPROCESSOR</h2>
<p>Much like <a href="/docs/linux/man/1-less/">less</a>(1) does, batcat supports input preprocessors via the LESSOPEN and LESSCLOSE environment variables. In addition, batcat attempts to be as compatible with less's preprocessor implementation as possible.</p>
<p>To use the preprocessor, call:</p>
<p><b>batcat --lessopen</b></p>
<p>Alternatively, the preprocessor may be enabled by default by adding the '--lessopen' option to the configuration file.</p>
<p>To temporarily disable the preprocessor if it is enabled by default, call:</p>
<p><b>batcat --no-lessopen</b></p>
<p>These are related options:</p>
<p><b>--lessopen</b></p>
<dl> 
 
<dd>Enable the $LESSOPEN preprocessor.</dd>
</dl>
<p><b>--no-lessopen</b></p>
<dl> 
 
<dd>Disable the $LESSOPEN preprocessor if enabled (overrides --lessopen)</dd>
</dl>
<p>For more information, see the &quot;INPUT PREPROCESSOR&quot; section of <a href="/docs/linux/man/1-less/">less</a>(1).</p>
 <h2>MORE INFORMATION</h2>
<p>For more information and up-to-date documentation, visit the batcat repo: <br/> <b>https://github.com/sharkdp/bat</b></p>
