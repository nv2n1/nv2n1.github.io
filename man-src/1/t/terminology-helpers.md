---
title: "terminology-helpers(1)"
name: "terminology-helpers"
section: "1"
letter: "t"
url: "/docs/linux/man/1-terminology-helpers/"
description: "terminiology-helpers – programs that enhance terminology(1)"
---

<p>terminiology-helpers – programs that enhance <b>terminology(1)</b></p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>tyls [-h] [-a] [-s|-m] FILE1 [FILE2 ...]</b></dt> 
<dd>List directory contents with bells and whistles</dd> 
<dt><b>tyalpha [-h][-p] on|off|&lt;opacity level&gt;</b></dt> 
<dd>Set transparency level of the background. <p>&lt;opacity&gt; is between 0 and 100.</p> </dd> 
<dt><b>tybg [-h] [-p] [FILE1 FILE2 ...]</b></dt> 
<dd>Change the background image</dd> 
<dt><b>tycat [-h] [-s|-f|-c] [-g &lt;width&gt;x&lt;height&gt;] FILE1 [FILE2 ...]</b></dt> 
<dd>Display inline a media file or a URI</dd> 
<dt><b>typop [-h] FILE1 [FILE2 ...]</b></dt> 
<dd>Display in a popup a media file or a URI</dd> 
<dt><b>tyq [-h] FILE1 [FILE2 ...]</b></dt> 
<dd>Queue media files or URI to be popped up</dd> 
<dt><b>tysend [-h] FILE1 [FILE2 ...]</b></dt> 
<dd>Send files to the terminal (useful through ssh)  </dd>
</dl><h2>DESCRIPTION</h2>
<p>Terminology provides a number of companion tools to control advanced behavior. They allow in-line and popup display of media files, enhanced file listing, and control over visual appearance.</p>
<p>The escape codes used to implement these behaviors are documented in <b>EXTENDED ESCAPES FOR TERMINOLOGY</b> section of <b>terminology</b>(1).</p> <h2>SEE ALSO</h2>
<p><b>terminology</b>(1),</p>
 <h2>AUTHOR</h2>
<p>Terminology was written by Carsten Haitzler &lt;raster@rasterman.com&gt; and others. It is maintained by Boris Faure &lt;boris@fau.re&gt; and others. See AUTHORS file for other contributors.</p>
