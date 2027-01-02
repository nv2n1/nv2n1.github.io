---
title: "subptools(1)"
name: "subptools"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subptools/"
description: "subptools – manipulates xml subtitles files"
---

<p>subptools – manipulates xml subtitles files</p> <h2>SYNOPSIS</h2>
<pre><code>subptools [-hrsvw] [-a hh:mm:ss,ms] [-c first[,last]] [-d seconds] [-e seconds] [-i file] [-o file] [-t format]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>subptools</b> command performs various manipulations on xml subtitles files, acting as a filter from standard input to standard output unless -i or -o options are used.</p>
<p>subtools can be used to handle so-called xml subtitles files, where each subtitle entry is actually a filename to be substituted for the entry, or to adjust timestamps on each subtitle entry.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-a, --adjust </b><i>hh:mm:ss,ms</i></dt> 
<dd>Adjust all time stamps so that the first tag begins at <i>hh:mm:ss,ms</i>.</dd> 
<dt><b>-c, --cut </b><i>first[,last]</i></dt> 
<dd>Write only entries numbered from <i>first</i> to <i>last</i>, where <i>last</i> defaults to the last entry of the file.</dd> 
<dt><b>-d, --shift </b><i>seconds</i></dt> 
<dd>Shift all time stamps by <i>seconds</i> seconds.</dd> 
<dt><b>-e, --expand </b><i>seconds</i></dt> 
<dd>Expand the subtitle hour by <i>seconds</i> seconds.</dd> 
<dt><b>-c, --convert </b><i>format</i></dt> 
<dd>Convert the xml subtitles file into a <i>srt</i> (default) or <i>spumux</i> file.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage and quit.</dd> 
<dt><b>-i, --input </b><i>filename</i></dt> 
<dd>Use file <i>filename</i> for input, defaults to stdin.</dd> 
<dt><b>-o, --output </b><i>filename</i></dt> 
<dd>Use file <i>filename</i> for output, defaults to stdout.</dd> 
<dt><b>-r, --renumber</b></dt> 
<dd>Renumber all entries.</dd> 
<dt><b>-s, --subst</b></dt> 
<dd>Substitute filename in each subtitle entry by the file contents.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-w, --strip</b></dt> 
<dd>Remove leading white space</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>subp2pgm</b>(1) <b><a href="/docs/linux/man/1-spumux/">spumux</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Manual page by Marc Espie, Olivier Rolland</p>
