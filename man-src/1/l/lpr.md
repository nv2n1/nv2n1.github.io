---

title: "lpr(1)"
name: "lpr"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lpr/"
description: "lpr – print files"
---

<p>lpr – print files</p> <h2>SYNOPSIS</h2>
<pre><code>lpr [ -H server[:port] ] [
    -E ] [ -U username ] [ -P
    destination[/instance] ] [ -#
    num-copies [ -h ] [ -l ] [ -m ] [ -o
    option[=value] ] [ -p ] [ -q ] [
    -r ] [ -C title ] [ -J title ] [
    -T title ] [ file(s) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lpr</b> submits files for printing. Files named on the command line are sent to the named printer or the default destination if no destination is specified. If no files are listed on the command-line, <b>lpr</b> reads the print file from the standard input.</p> <h3>THE DEFAULT DESTINATION</h3>
<p>CUPS provides many ways to set the default destination. The <b>LPDEST</b> and <b>PRINTER</b> environment variables are consulted first. If neither are set, the current default set using the <b><a href="/docs/linux/man/1-lpoptions/">lpoptions</a></b>(1) command is used, followed by the default set using the <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8) command.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <i>lpr</i>:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-H </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Specifies an alternate server. Note: This option must occur before all others.</dd> 
<dt><b>-C &quot;</b><i>name</i><b>&quot;</b></dt> 
 
<dt><b>-J &quot;</b><i>name</i><b>&quot;</b></dt> 
 
<dt><b>-T &quot;</b><i>name</i><b>&quot;</b></dt> 
<dd>Sets the job name/title.</dd> 
<dt><b>-P </b><i>destination</i>[<b>/</b><i>instance</i>]</dt> 
<dd>Prints files to the named printer.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Specifies an alternate username.</dd> 
<dt><b>-# </b><i>copies</i></dt> 
<dd>Sets the number of copies to print.</dd> 
<dt><b>-h</b></dt> 
<dd>Disables banner printing. This option is equivalent to <i>-o job-sheets=none</i>.</dd> 
<dt><b>-l</b></dt> 
<dd>Specifies that the print file is already formatted for the destination and should be sent without filtering. This option is equivalent to <i>-o raw</i>.</dd> 
<dt><b>-m</b></dt> 
<dd>Send an email on job completion.</dd> 
<dt><b>-o </b><i>option</i>[<b>=</b><i>value</i>]</dt> 
<dd>Sets a job option. See &quot;COMMON JOB OPTIONS&quot; below.</dd> 
<dt><b>-p</b></dt> 
<dd>Specifies that the print file should be formatted with a shaded header with the date, time, job name, and page number. This option is equivalent to <i>-o prettyprint</i> and is only useful when printing text files.</dd> 
<dt><b>-q</b></dt> 
<dd>Hold job for printing.</dd> 
<dt><b>-r</b></dt> 
<dd>Specifies that the named print files should be deleted after submitting them.</dd>
</dl> <h3>COMMON JOB OPTIONS</h3>
<p>Aside from the printer-specific options reported by the <b><a href="/docs/linux/man/1-lpoptions/">lpoptions</a></b>(1) command, the following generic options are available:</p>
<dl> 
<dt><b>-o job-sheets=</b><i>name</i></dt> 
<dd>Prints a cover page (banner) with the document. The &quot;name&quot; can be &quot;classified&quot;, &quot;confidential&quot;, &quot;secret&quot;, &quot;standard&quot;, &quot;topsecret&quot;, or &quot;unclassified&quot;.</dd> 
<dt><b>-o media=</b><i>size</i></dt> 
<dd>Sets the page size to <i>size</i>. Most printers support at least the size names &quot;a4&quot;, &quot;letter&quot;, and &quot;legal&quot;.</dd> 
<dt><b>-o number-up=</b>{<i>2|4|6|9|16</i>}</dt> 
<dd>Prints 2, 4, 6, 9, or 16 document (input) pages on each output page.</dd> 
<dt><b>-o orientation-requested=4</b></dt> 
<dd>Prints the job in landscape (rotated 90 degrees counter-clockwise).</dd> 
<dt><b>-o orientation-requested=5</b></dt> 
<dd>Prints the job in landscape (rotated 90 degrees clockwise).</dd> 
<dt><b>-o orientation-requested=6</b></dt> 
<dd>Prints the job in reverse portrait (rotated 180 degrees).</dd> 
<dt><b>-o print-quality=3</b></dt> 
 
<dt><b>-o print-quality=4</b></dt> 
 
<dt><b>-o print-quality=5</b></dt> 
<dd>Specifies the output quality - draft (3), normal (4), or best (5).</dd> 
<dt><b>-o sides=one-sided</b></dt> 
<dd>Prints on one side of the paper.</dd> 
<dt><b>-o sides=two-sided-long-edge</b></dt> 
<dd>Prints on both sides of the paper for portrait output.</dd> 
<dt><b>-o sides=two-sided-short-edge</b></dt> 
<dd>Prints on both sides of the paper for landscape output.</dd>
</dl> <h2>NOTES</h2>
<p>The <i>-c</i>, <i>-d</i>, <i>-f</i>, <i>-g</i>, <i>-i</i>, <i>-n</i>, <i>-t</i>, <i>-v</i>, and <i>-w</i> options are not supported by CUPS and produce a warning message if used.</p> <h2>EXAMPLES</h2>
<p>Print two copies of a document to the default printer:</p>
<pre>    lpr -# 2 filename
</pre>
<p>Print a double-sided legal document to a printer called &quot;foo&quot;:</p>
<pre>    lpr -P foo -o media=legal -o sides=two-sided-long-edge filename
</pre>
<p>Print a presentation document 2-up to a printer called &quot;foo&quot;:</p>
<pre>    lpr -P foo -o number-up=2 filename</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), <b><a href="/docs/linux/man/1-lpoptions/">lpoptions</a></b>(1), <b><a href="/docs/linux/man/1-lpq/">lpq</a></b>(1), <b><a href="/docs/linux/man/1-lprm/">lprm</a></b>(1), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
