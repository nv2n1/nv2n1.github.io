---
title: "crashlist(1)"
name: "crashlist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashlist/"
description: "crashlist – Compile a CrashMail nodelist"
---

<p>crashlist – Compile a CrashMail nodelist</p> <h2>SYNOPSIS</h2>
<pre><code>crashlist dir</code></pre><h2>DESCRIPTION</h2>
<p>Builds an index for the nodelists in the specified directory (or in the current directory if no directory is specified). To find out what nodelists to read, CrashList uses a file called cmnodelist.prefs in the nodelist directory. The format of this file is as follows:</p>
<p>&lt;nodelist name&gt; [&lt;default zone&gt;]</p>
<p>As the name of the nodelist, you can either specify the full name of the nodelist or just the base name of the nodelist (without .xxx at the end). If you just specify the base name, CrashList will use the latest nodelist with that name (selected by date, not the extension). A default zone can be used for regional nodelists without a Zone line. All lines beginning with a semicolon are treated as comments. Pointlists should be in BinkleyTerm format and should be specified after the real nodelists.</p> <h2>SEE ALSO</h2>
<p><b>crashmail</b>(1), <b>crashgetnode</b>(1)</p> <h2>FILES</h2>
<p>Example cmnodelist.prefs:</p>
<pre> ; Configuration for CrashList
 ;
 ; Format: &lt;nodelist&gt; [&lt;default zone&gt;]
 NODELIST
 BTPOINT</pre> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;</p>
<p>This manual page was written by Peter Karlsson &lt;peter@softwolves.pp.se&gt;</p>
