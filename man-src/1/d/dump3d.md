---
title: "dump3d(1)"
name: "dump3d"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dump3d/"
description: "dump3d – text dump of processed survey data file"
---

<p>dump3d – text dump of processed survey data file</p> <h2>SYNOPSIS</h2>
<pre><code>dump3d [--survey=SURVEY] [--rewind] [--show-dates] [--legs] INPUT_FILE</code></pre><h2>DESCRIPTION</h2>
<p>Dump out the entries in a processed survey data file - useful for debugging, and also provides a textual format which is fairly easy to parse if you want to write a simple script to pull out information from such files.</p>
<p>Don't be mislead by the &quot;3d&quot; in this tool's name - it can be used to dump a file in any format the &quot;img&quot; library can read, so it works with Survex <b>.3d</b> and <b>.pos</b> files, Compass <b>.plt</b> and <b>.plf</b> files, CMAP <b>.sht</b>, <b>.adj</b> and <b>.una</b> files.</p>
<p>If you're parsing the output in a script, you may want to use option <b>-legs</b> so you get a <b>LEG</b> item for each leg with from and to coordinates instead of each traverse being a <b>MOVE</b> item followed by a series of <b>LINE</b> items.</p>
<p>The <b>--show-dates</b> option uses <b>.</b> as the separator between date components by default (e.g. <b>2024.12.01</b>), but (since Survex 1.4.13) you can specify a different separator. If this separator is <b>.</b> then <b>-</b> is used between two dates which form a range, otherwise a space is used. For convenience, <b>-D</b> is provided as a short-cut for <b>--show-dates=-</b> which outputs dates in the ISO date format.</p>
<p>(The <b>--rewind</b> option is only provided to allow debugging and testing the <b>img_rewind()</b> function.)</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-s</b>, <b>--survey=</b><i>SURVEY</i></b></dt> 
<dd>only load the sub-survey with this prefix</dd> 
<dt><b><b>-r</b>, <b>--rewind</b></b></dt> 
<dd>rewind file and read it a second time</dd> 
<dt><b><b>-d</b>, <b>--show-dates[=SEPARATOR]</b></b></dt> 
<dd>show survey date information (if present)</dd> 
<dt><b><b>-D</b></b></dt> 
<dd>equivalent to --show-dates=-</dd> 
<dt><b><b>-l</b>, <b>--legs</b></b></dt> 
<dd>convert MOVE and LINE into LEG</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>display short help and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>output version information and exit</dd>
</dl><h2>SEE ALSO</h2>
<p><b>aven</b>(1), <b>cavern</b>(1), <b>diffpos</b>(1), <b>extend</b>(1), <b>sorterr</b>(1), <b>survexport</b>(1)</p> <h2>Copyright</h2>
<p>1998-2025</p>
