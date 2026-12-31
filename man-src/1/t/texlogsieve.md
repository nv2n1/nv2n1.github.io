---

title: "texlogsieve(1)"
name: "texlogsieve"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texlogsieve/"
description: "texlogsieve – filter and summarize LaTeX log files"
---

<p>texlogsieve – filter and summarize LaTeX log files</p>
 <h2>SYNOPSIS</h2>
<pre><code>texlogsieve [OPTION]... [INPUT FILE]</code></pre><h2>DESCRIPTION</h2>
<p>texlogsieve reads a LaTeX log file (or the standard input if no file is specified), filters out less relevant messages, and displays a summary report.</p>
<p>texlogsieve <b>must</b> be run from the same directory as [pdf|lua|xe]latex, because it searches for the files used during compilation (packages loaded from the current directory, files included with \input etc.). Also, since it cannot detect if LaTeX stops for user input, you should <b>really</b> run LaTeX in <i>nonstopmode</i> when texlogsieve is reading from a pipe.</p>
<p>The program goes to great lengths to correctly handle TeX line wrapping. It understands the <i>max_print_line</i> TeX configuration variable and reads its value from the same places as TeX. Setting <i>max_print_line</i> to a value larger than 9999 makes texlogsieve ignore line wrapping.</p>
<p>The defaults are reasonable; hopefully, you can just do</p>
 <pre>[pdf|lua|xe]latex -interaction nonstopmode myfile.tex | texlogsieve
</pre> <p>or</p>
 <pre>texlogsieve myfile.log
</pre> <p>and be satisfied with the result.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--page-delay</b>, <b>--no-page-delay</b></dt> 
<dd>Enable/disable grouping messages by page before display. When enabled, messages are only output after the current page is finished (shipout). The advantage is that the page number is included in the message (default enabled).  </dd> 
<dt><b>--summary</b>, <b>--no-summary</b></dt> 
<dd>Enable/disable final summary (default enabled).  </dd> 
<dt><b>--only-summary</b></dt> 
<dd>No messages, show only the final summary (default disabled).  </dd> 
<dt><b>--shipouts</b>, <b>--no-shipouts</b></dt> 
<dd>Enable/disable reporting shipouts (default disabled with page-delay, enabled with no-page-delay).  </dd> 
<dt><b>--file-banner</b>, <b>--no-file-banner</b></dt> 
<dd>Show/don't show the “From file...” banner messages (default enabled, except with level DEBUG as that would be redundant and confusing).  </dd> 
<dt><b>--repetitions</b>, <b>--no-repetitions</b></dt> 
<dd>Allow/prevent repeated messages (default disabled, i.e., repeated messages are supressed).  </dd> 
<dt><b>--be-redundant</b>, <b>--no-be-redundant</b></dt> 
<dd>Present/suppress ordinary messages that will also appear in the summary. This affects messages that have special summaries (such as under/overfull boxes or undefined citations). With --no-be-redundant (the default), these messages are filtered out and only appear in the final summary.  </dd> 
<dt><b>--box-detail</b>, <b>--no-box-detail</b></dt> 
<dd>Include/exclude detailed information on under/overfull boxes in the final summary. With --no-box-detail, the summary presents only a list of pages and files that had under/overfull boxes (default enabled).  </dd> 
<dt><b>--ref-detail</b>, <b>--no-ref-detail</b></dt> 
<dd>Include/exclude detailed information on undefined references in the final summary. With --no-ref-detail, the summary presents only a list of undefined references, without page numbers and filenames (default enabled).  </dd> 
<dt><b>--cite-detail</b>, <b>--no-cite-detail</b></dt> 
<dd>Include/exclude detailed information on undefined citations in the final summary. With --no-cite-detail, the summary presents only a list of undefined citations, without page numbers and filenames (default enabled).  </dd> 
<dt><b>--summary-detail</b>, <b>--no-summary-detail</b></dt> 
<dd>Toggle --box-detail, --ref-detail, and --cite-detail at once.  </dd> 
<dt><b>--heartbeat</b>, <b>--no-heartbeat</b></dt> 
<dd>Enable/disable progress gauge in page-delay mode (default enabled).  </dd> 
<dt><b>--color</b>, <b>--no-color</b></dt> 
<dd>Enable/disable colored output. On Windows, this will only work with an up-to-date Windows 10 or later (default disabled).  </dd> 
<dt><b>--tips</b>, <b>--no-tips</b></dt> 
<dd>Enable/disable suggesting fixes for some known warnings (default enabled).  </dd> 
<dt><b>-l</b> <i>LEVEL</i>, <b>--minlevel</b>=<i>LEVEL</i></dt> 
<dd>Filter out messages with severity level lower than LEVEL. Valid levels are DEBUG (no filtering), INFO, WARNING, CRITICAL, and UNKNOWN (default WARNING).  </dd> 
<dt><b>-u</b>, <b>--unwrap-only</b></dt> 
<dd>Do not filter messages and do not output the summary, only unwrap long, wrapped lines. The output should be very similar (but not equal) to the input file, but with wrapped lines reconstructed. This activates -l debug, --no-summary, --no-page-delay, --repetitions, --be-redundant, --shipouts, and --no-file-banner, and also supresses the verbose “open/close file” and “shipout” messages, simulating instead the TeX format, with parens and square brackets. This is useful if you prefer the reports generated by some other tool but want to benefit from texlogsieve's line unwrapping algorithm; the output generated by this option should be parseable by other tools (but you probably need to coerce the other tool not to try to unwrap lines).  </dd> 
<dt><b>--silence-package</b>=<i>PKGNAME</i></dt> 
<dd>Filter out messages that can be identified as coming from the given package. Use this option multiple times to suppress messages from several different packages.  </dd> 
<dt><b>--silence-string</b>=<i>EXCERPT OF UNWANTED MESSAGE</i></dt> 
<dd>Filter out messages that contain the given string (you only need to provide part of the message text for the whole message to be suppressed). Use this option multiple times to suppress several different messages. The string should be a single line, but that is not a problem for multiline log messages: space characters in the provided string match any sequence of whitespace characters in the message, including newlines. If needed, you may precede the string with “////”, in which case you can use lua-style pattern matching (<a href="https://www.lua.org/pil/20.2.html">https://www.lua.org/pil/20.2.html</a>). Note that the string is used verbatim: you may need to enclose it in quotes or escape special characters such as “\” for the benefit of the shell, but such quoting and escaping is unnecessary (and harmful) in the configuration file.  </dd> 
<dt><b>--silence-file</b>=<i>FILENAME OR FILE GLOB</i></dt> 
<dd>Filter out messages that have been generated while the given file was being processed. Do <b>not</b> use absolute or relative paths, only filenames. Simple file globs, such as “*.cls”, work as expected. If you are only using packages you already know, silencing “*.sty” may be a good idea (note that this does not suppress all messages from all packages, only the messages generated while the packages are being loaded). Use this option multiple times to suppress messages from several different files.  </dd> 
<dt><b>--semisilence-file</b>=<i>FILENAME OR FILE GLOB</i></dt> 
<dd>Just like the previous option, but non-recursive. This means that messages generated while the given file was being processed are excluded, but messages generated by some other file that was opened by it are not. For example, if “chapters.tex” includes (with \input) the files “chapter1.tex” and “chapter2.tex”, using “--silence-file=chapters.tex” will prevent messages generated by any of the three files from being displayed. If, however, you use “--semisilence-file=chapters.tex”, messages generated by chapters.tex will be suppressed, but messages generated by chapter1.tex or chapter2.tex will not.  </dd> 
<dt><b>--add-[debug|info|warning|critical]-message</b>=<i>MESSAGE</i></dt> 
<dd>Add MESSAGE to the list of messages known to the program with the given severity level; see Section UNRECOGNIZED MESSAGES below for more information about this. Like --silence-string, these should be a single line; unlike --silence-string, you need to embed \n explicitly to indicate line breaks (this is literally a backslash character followed by the letter “n”, <b>not</b> a linefeed character). You may precede the string with “////” to use lua-style pattern matching, but embedding \n to indicate line breaks is unavoidable. Use these options multiple times to add many different messages.  </dd> 
<dt><b>--set-to-level-[debug|info|warning|critical]</b>=<i>EXCERPT OF MESSAGE</i></dt> 
<dd>Redefine the severity level of messages that contain the provided string to the given level. Check the explanation for --silence-string, as this works in a similar way. Use these options multiple times to change the severity level of many different messages.  </dd> 
<dt><b>-c</b> <i>CFGFILE</i>, <b>--config-file</b>=<i>CFGFILE</i></dt> 
<dd>Read options from the given configuration file in addition to the default config files (see the <b>CONFIGURATION FILE</b> section).  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print the list of configuration files read and a short summary of the most important active configuration options.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show concise options description.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print program version.  </dd>
</dl> <h2>UNRECOGNIZED MESSAGES</h2>
<p>texlogsieve automatically handles messages such as “Package blah Info:...” or “LaTeX Warning:...”. However, many messages do not follow this pattern. To do its thing, texlogsieve should know about these other messages beforehand.</p>

<p>While texlogsieve recognizes quite a few messages out of the box, you may run into a message generated by some package that it does not know about (you can check for this using “-l unknown”). If that is the case, you can use the --add-[debug|info|warning|critical]-message options to add it to the list of messages known to the program.</p>
 <h2>CONFIGURATION FILE</h2>
<p>texlogsieve always searches automatically for the (optional) <i>texlogsieverc</i> configuration file in <i>$TEXINPUTS</i> (i.e., it searches using Kpathsea). In the default configuration, the current directory is in <i>$TEXINPUTS</i>, so adding a config file with that name to the project directory is enough to make it work. Options in the config file are exactly the same as the long command-line options described above, but without the preceding “--” characters. Lines starting with a “#” sign are comments. An example configuration file:</p>
 <pre>no-page-delay
# no-page-delay enables shipouts, but we do not want that
no-shipouts
silence-string = Hyperreferences in rotated content will be misplaced
# no need to escape the &quot;\&quot; (or any other) character
silence-string = Using \overbracket and \underbracket from `mathtools'
# silence a string using lua pattern matching
silence-string = ////luaotfload | aux : font no %d+ %(.-%)
silence-files = *.sty
</pre> <p>If you'd like to also have a generic configuration file for all your projects (a good idea), put it at <i>$HOME/.texlogsieverc</i> in unix-like systems; in Windows, put it either at <i>%LOCALAPPDATA%\texlogsieverc</i> (<i>C:\Users\&lt;username&gt;\AppData\Local</i>) or <i>%APPDATA%\texlogsieverc</i> (<i>C:\Documents and</i> <i>Settings\&lt;username&gt;\Application Data</i> or <i>C:\Users\&lt;username&gt;\AppData\Roaming).</i></p>
 <h2>LIMITATIONS</h2>
<p>texlogsieve does not try to do anything smart about error messages (but it shows a warning in the summary if one is detected; check the <b>TIPS</b> section of the pdf documentation regarding this); if there is an error, you probably want to take a look directly at the log file anyway. It also cannot detect if LaTeX stops for user input, so you should <b>really</b> run LaTeX in <i>nonstopmode</i> when texlogsieve is reading from a pipe.</p>
<p>Since it needs to know what messages to expect, texlogsieve is currently geared towards LaTeX; I have no idea how it would work with ConTeXt or plain TeX. Still, adding support to them should not be too difficult.</p>
 <h2>SEE ALSO</h2>
<p>The pdf documentation (in TeXLive, try <i>texdoc texlogsieve</i>) is a little more verbose than this manpage and includes a <b>TIPS</b> section you may find useful.</p>
<p>If you want to know more about the TeX log file and the workings of the program, check the initial comments in the code.</p>
 <h2>BUGS AND DEVELOPMENT</h2>
<p><a href="https://gitlab.com/lago/texlogsieve">https://gitlab.com/lago/texlogsieve</a></p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2021-2026 Nelson Lago &lt;lago@ime.usp.br&gt; <br/> License GPLv3+: GNU GPL version 3 or later <a href="https://gnu.org/licenses/gpl.html">https://gnu.org/licenses/gpl.html</a>.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
