---

title: "a2ps(1)"
name: "a2ps"
section: "1"
letter: "a"
url: "/docs/linux/man/1-a2ps/"
description: "a2ps – format files for printing on a PostScript printer"
---

<p>a2ps – format files for printing on a PostScript printer</p> <h2>SYNOPSIS</h2>
<pre><code>a2ps [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Convert FILE(s) or standard input to PostScript. By default, the output is sent to the default printer. An output file may be specified with <b>-o</b>.</p>
<p>Mandatory arguments to long options are mandatory for short options too. Long options marked with `*' require a yes/no argument, corresponding short options stand for `yes'.</p>
<p>Tasks:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>display version</dd> 
<dt><b>--help</b></dt> 
<dd>display this help</dd> 
<dt><b>--guess</b></dt> 
<dd>report guessed types of FILES</dd> 
<dt><b>--which</b></dt> 
<dd>report the full path of library files named FILES</dd> 
<dt><b>--glob</b></dt> 
<dd>report the full path of library files matching FILES</dd> 
<dt><b>--list</b>=<i>defaults</i></dt> 
<dd>display default settings and parameters</dd> 
<dt><b>--list</b>=<i>TOPIC</i></dt> 
<dd>detailed list on TOPIC (delegations, encodings, features, variables, media, ppd, printers, prologues, style-sheets, user-options)</dd>
</dl>
<p>After having performed the task, exit successfully. Detailed lists may provide additional help on specific features.</p>
<p>Global:</p>
<dl> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>be really quiet</dd> 
<dt><b>-v</b>, <b>--verbose</b>[=<i>LEVEL</i>]</dt> 
<dd>set verbosity on, or to LEVEL</dd> 
<dt><b>-=</b>, <b>--user-option</b>=<i>OPTION</i></dt> 
<dd>use the user defined shortcut OPTION</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debugging features</dd> 
<dt><b>-D</b>, <b>--define</b>=<i>KEY[</i>:VALUE]</dt> 
<dd>unset variable KEY or set to VALUE</dd>
</dl>
<p>Sheets:</p>
<dl> 
<dt><b>-M</b>, <b>--medium</b>=<i>NAME</i></dt> 
<dd>use output medium NAME</dd> 
<dt><b>-r</b>, <b>--landscape</b></dt> 
<dd>print in landscape mode</dd> 
<dt><b>-R</b>, <b>--portrait</b></dt> 
<dd>print in portrait mode</dd> 
<dt><b>--columns</b>=<i>NUM</i></dt> 
<dd>number of columns per sheet</dd> 
<dt><b>--rows</b>=<i>NUM</i></dt> 
<dd>number of rows per sheet</dd> 
<dt><b>--major</b>=<i>DIRECTION</i></dt> 
<dd>first fill (DIRECTION=) rows, or columns</dd> 
<dt><b>-1</b>, <b>-2</b>, ..., <b>-9</b></dt> 
<dd>predefined font sizes and layouts for 1..9 virtuals</dd> 
<dt><b>-A</b>, <b>--file-align</b>=<i>MODE</i></dt> 
<dd>align separate files according to MODE (fill, rank page, sheet, or a number)</dd> 
<dt><b>-j</b>, <b>--borders</b>*</dt> 
<dd>print borders around columns</dd> 
<dt><b>--margin</b>[=<i>NUM</i>]</dt> 
<dd>define an interior margin of size NUM</dd>
</dl>
<p>The options <b>-1</b>.. <b>-9</b> affect several primitive parameters to set up predefined layouts with 80 columns. Therefore the order matters: `-R <b>-f40</b> <b>-2</b>' is equivalent to `-2'. To modify the layout, use `-2Rf40', or compose primitive options (`--columns', `--font-size' etc.).</p>
<p>Virtual pages:</p>
<dl> 
<dt><b>--line-numbers</b>=<i>NUM</i></dt> 
<dd>precede each NUM lines with its line number</dd> 
<dt><b>-C</b></dt> 
<dd>alias for <b>--line-numbers</b>=<i>5</i></dd> 
<dt><b>-f</b>, <b>--font-size</b>=<i>SIZE</i></dt> 
<dd>use font SIZE (float) for the body text</dd> 
<dt><b>-L</b>, <b>--lines-per-page</b>=<i>NUM</i></dt> 
<dd>scale the font to print NUM lines per virtual</dd> 
<dt><b>-l</b>, <b>--chars-per-line</b>=<i>NUM</i></dt> 
<dd>scale the font to print NUM columns per virtual</dd> 
<dt><b>-m</b>, <b>--catman</b></dt> 
<dd>process FILE as a man page (same as <b>-L66</b>)</dd> 
<dt><b>-T</b>, <b>--tabsize</b>=<i>NUM</i></dt> 
<dd>set tabulator size to NUM</dd>
</dl>
<p><b>--non-printable-format</b>=<i>FMT</i> specify how non-printable chars are printed</p>
<p>Headings:</p>
<dl> 
<dt><b>-B</b>, <b>--no-header</b></dt> 
<dd>no page headers at all</dd> 
<dt><b>-b</b>, <b>--header</b>[=<i>TEXT</i>]</dt> 
<dd>set page header</dd> 
<dt><b>-u</b>, <b>--underlay</b>[=<i>TEXT</i>]</dt> 
<dd>print TEXT under every page</dd> 
<dt><b>--center-title</b>[=<i>TEXT</i>]</dt> 
<dd>set page title to TITLE</dd> 
<dt><b>--left-title</b>[=<i>TEXT</i>]</dt> 
<dd>set left and right page title to TEXT</dd>
</dl>
<p><b>--right-title</b>[=<i>TEXT</i>]</p>
<dl> 
<dt><b>--left-footer</b>[=<i>TEXT</i>]</dt> 
<dd>set sheet footers to TEXT</dd>
</dl>
<p><b>--footer</b>[=<i>TEXT</i>]</p>
<p><b>--right-footer</b>[=<i>TEXT</i>]</p>
<p>The TEXTs may use special escapes.</p>
<p>Input:</p>
<dl> 
<dt><b>-a</b>, <b>--pages</b>[=<i>RANGE</i>]</dt> 
<dd>select the pages to print</dd> 
<dt><b>-c</b>, <b>--truncate-lines</b>*</dt> 
<dd>cut long lines</dd> 
<dt><b>-i</b>, <b>--interpret</b>*</dt> 
<dd>interpret tab, bs and ff chars</dd> 
<dt><b>--end-of-line</b>=<i>TYPE</i></dt> 
<dd>specify the eol char (TYPE: r, n, nr, rn, any)</dd> 
<dt><b>-X</b>, <b>--encoding</b>=<i>NAME</i></dt> 
<dd>use input encoding NAME</dd> 
<dt><b>-t</b>, <b>--title</b>=<i>NAME</i></dt> 
<dd>set the name of the job</dd> 
<dt><b>--stdin</b>=<i>NAME</i></dt> 
<dd>set the name of the input file stdin</dd> 
<dt><b>--print-anyway</b>*</dt> 
<dd>force binary printing</dd> 
<dt><b>-Z</b>, <b>--delegate</b>*</dt> 
<dd>delegate files to another application</dd> 
<dt><b>--toc</b>[=<i>TEXT</i>]</dt> 
<dd>generate a table of content</dd>
</dl>
<p>When delegations are enabled, a2ps may use other applications to handle the processing of files that should not be printed as raw information, e.g., HTML PostScript, PDF etc.</p>
<p>Pretty-printing:</p>
<dl> 
<dt><b>-E</b>, <b>--pretty-print</b>[=<i>LANG</i>]</dt> 
<dd>enable pretty-printing (set style to LANG)</dd> 
<dt><b>--highlight-level</b>=<i>LEVEL</i></dt> 
<dd>set pretty printing highlight LEVEL LEVEL can be none, normal or heavy</dd> 
<dt><b>-g</b></dt> 
<dd>alias for <b>--highlight-level</b>=<i>heavy</i></dd> 
<dt><b>--strip-level</b>=<i>NUM</i></dt> 
<dd>level of comments stripping</dd>
</dl>
<p>Output:</p>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>leave output to file FILE. If FILE is `-', leave output to stdout.</dd> 
<dt><b>--version-control</b>=<i>WORD</i></dt> 
<dd>override the usual version control</dd> 
<dt><b>--suffix</b>=<i>SUFFIX</i></dt> 
<dd>override the usual backup suffix</dd> 
<dt><b>-P</b>, <b>--printer</b>=<i>NAME</i></dt> 
<dd>send output to printer NAME</dd> 
<dt><b>-d</b></dt> 
<dd>send output to the default printer (this is the default behavior)</dd>
</dl>
<p>PostScript:</p>
<dl> 
<dt><b>--prologue</b>=<i>FILE</i></dt> 
<dd>include FILE.pro as PostScript prologue</dd> 
<dt><b>--ppd</b>[=<i>KEY</i>]</dt> 
<dd>automatic PPD selection or set to KEY</dd> 
<dt><b>-n</b>, <b>--copies</b>=<i>NUM</i></dt> 
<dd>print NUM copies of each page</dd> 
<dt><b>-s</b>, <b>--sides</b>=<i>MODE</i></dt> 
<dd>set the duplex MODE (`1' or `simplex', `2' or `duplex', `tumble')</dd> 
<dt><b>-S</b>, <b>--setpagedevice</b>=<i>K[</i>:V]</dt> 
<dd>pass a page device definition to output</dd> 
<dt><b>--statusdict</b>=<i>K[</i>:[:]V]</dt> 
<dd>pass a statusdict definition to the output</dd> 
<dt><b>-k</b>, <b>--page-prefeed</b></dt> 
<dd>enable page prefeed</dd> 
<dt><b>-K</b>, <b>--no-page-prefeed</b></dt> 
<dd>disable page prefeed</dd>
</dl>
<p>By default a2ps is tuned to do what you want to, so trust it. To pretty print the content of the `src' directory and a table of content, and send the result to the printer `lw',</p>
<dl> 
 
<dd>$ a2ps -P lw --toc src/*</dd>
</dl>
<p>To process the files `sample.ps' and `sample.html' and display the result,</p>
<dl> 
 
<dd>$ a2ps -P display sample.ps sample.html</dd>
</dl>
<p>To process a mailbox in 4 up,</p>
<dl> 
 
<dd>$ a2ps -=mail -4 mailbox</dd>
</dl>
<p>To print as a booklet on the default printer, which is duplex capable,</p>
<dl> 
 
<dd>$ a2ps -=book paper.dvi.gz -d</dd>
</dl> <h2>FILES</h2>
<p>a2ps reads several files before the command line options. In order, they are:</p>

<dl> 
<dt>1.</dt> 
<dd>The system configuration file (usually <i>/usr/local/etc/a2ps.cfg</i>) unless you have defined the environment variable <i>A2PS_CONFIG</i>, in which case a2ps reads the file it points to;  </dd> 
<dt>2.</dt> 
<dd>the user's home configuration file (<i>$HOME/.a2ps/a2psrc</i>)  </dd> 
<dt>3.</dt> 
<dd>the file <i>.a2psrc</i> in the current directory. <p>See the info manual for more information, including a description of the configuration file format.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Akim Demaille, Miguel Santana, and Reuben Thomas.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-a2ps@gnu.org <br/> GNU a2ps home page: &lt;https://www.gnu.org/software/a2ps/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-a2ps/">a2ps</a></b>(1), <b><a href="/docs/linux/man/1-card/">card</a></b>(1), <b><a href="/docs/linux/man/1-fixps/">fixps</a></b>(1), <b><a href="/docs/linux/man/1-pdiff/">pdiff</a></b>(1).</p>
<p>The full documentation for <b>a2ps</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>a2ps</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info a2ps</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
