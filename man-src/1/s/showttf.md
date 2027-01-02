---
title: "showttf(1)"
name: "showttf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-showttf/"
description: "showttf – decompose a font file into its various tables and display it"
---

<p>showttf – decompose a font file into its various tables and display it</p>
 <h2>SYNOPSIS</h2>
<pre><code>showttf [--verbose] [--headers] [--checkhead] fontfile</code></pre><h2>DESCRIPTION</h2>
<p><b>showttf</b> is a program which will decompose a truetype (or opentype) font file into its various tables and display the contents of those tables as best it can. It will also point out the errors it finds in the file. This is similar to MicroSoft's ttfdump (except the showttf shows some of Apple's tables which ttfdump does not), and to Apple's ftxdumperfuser (except the showttf shows some OpenType tables which Apple's ignores). And, of course, showttf is open source and runs on most any system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose -v</b></dt> 
<dd>Print additional information.</dd> 
<dt><b>--headers -h</b></dt> 
<dd>Print headers only</dd> 
<dt><b>--checkhead -c</b></dt> 
<dd>Check Head</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1) <b>acorn2sfd</b>(1) <b>ttf2eps</b>(1)</p> <h2>AUTHORS</h2>
<p><b>showttf</b> was written by by George Williams &lt;gww@silcom.com&gt;.</p>
<p>This manual page was written by Kestutis Biliunas &lt;kebil@kaunas.init.lt&gt;, for the Debian system (but may be used by others).</p>
<p>FontForge is currently maintained by the FontForge development team. See /usr/share/doc/fontforge/AUTHORS for a comprehensive list of contributors.</p>
