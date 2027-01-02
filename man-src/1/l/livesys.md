---
title: "livesys(1)"
name: "livesys"
section: "1"
letter: "l"
url: "/docs/linux/man/1-livesys/"
description: "livesys – Reports the configured CPU/operating system type"
---

<p>livesys – Reports the configured CPU/operating system type</p> <h2>SYNOPSIS</h2>
<pre><code>livesys</code></pre><h2>DESCRIPTION</h2>
<p>The <b>livesys</b> command displays the string stored in kernel memory that indicates the local machine's CPU/operating system (OS) type, conventionally called the <i>sysname</i>. The Cache Manager substitutes this string for the <i>@sys</i><i></i> variable which can occur in AFS pathnames; the <i>OpenAFS Quick Start Guides</i> and <i>OpenAFS Administration Guide</i> explain how using <i></i><i>@sys</i><i></i> can simplify cell configuration.</p>
<p>To set a new value in kernel memory, use the <b>fs sysname</b> command, which can also be used to view the current value. If a sysname list was set using <b>fs sysname</b>, only the first value in the list will be reported by <b>livesys</b>.</p> <h2>CAUTIONS</h2>
<p>To see the full sysname list, use <b>fs sysname</b> rather than this command. <b>livesys</b> is mostly useful for scripts that need to know the primary sysname for the local system (to create directories that will later be addressed using <i>@sys</i><i></i>, for example).</p>
<p><b>livesys</b> first appeared in OpenAFS 1.2.2. Scripts that need to support older versions of AFS should parse the output of <b>fs sysname</b> or use <b>sys</b>.</p> <h2>OUTPUT</h2>
<p>The machine's system type appears as a text string, by itself, on a single line.</p> <h2>EXAMPLES</h2>
<p>The following example shows the output produced on a Linux system with a 2.6 kernel:</p>

<pre>   % livesys
   i386_linux26
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs_sysname</b>(1), <b>sys</b>(1)</p>
<p>The <i>OpenAFS Quick Start Guides</i> at &lt;http://docs.openafs.org/&gt;.</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>Copyright 2005 Russ Allbery &lt;rra@stanford.edu&gt;</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was written by Russ Allbery based on the <b>sys</b> man page.</p>
