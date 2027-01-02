---
title: "sys(1)"
name: "sys"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sys/"
description: "sys – Reports the compile-time CPU/operating system type"
---

<p>sys – Reports the compile-time CPU/operating system type</p> <h2>SYNOPSIS</h2>
<pre><code>sys</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sys</b> command displays the string set at compile time that indicates the local machine's CPU/operating system (OS) type, conventionally called the <i>sysname</i>. This string is the default for the value stored in kernel memory. The Cache Manager substitutes this string for the <i>@sys</i><i></i> variable which can occur in AFS pathnames; the <i>OpenAFS Quick Start</i> <i>Guide</i> and <i>OpenAFS Administration Guide</i> explain how using <i></i><i>@sys</i><i></i> can simplify cell configuration.</p>
<p>To set a new value in kernel memory, use the <b>fs sysname</b> command. To view the current value set in the kernel, use either <b>fs sysname</b> or <b>livesys</b>.</p> <h2>CAUTIONS</h2>
<p>You almost always want to use <b>livesys</b> rather than this command. The <b>sys</b> command displays a single value hard-coded at compile time. It does not query the Cache Manager for the current value and it does not report sysname lists. If you have changed the local system type with <b>fs</b> <b>sysname</b>, or if you run a version of <b>sys</b> compiled differently than the Cache Manager running on the system, the value returned will not match the behavior of the Cache Manager. The only reason to use <b>sys</b> is that <b>livesys</b> wasn't available in older versions of AFS.</p> <h2>OUTPUT</h2>
<p>The machine's system type appears as a text string:</p>

<pre>   I&lt;system_type&gt;
</pre> <h2>EXAMPLES</h2>
<p>The following example shows the output produced on a Sun Netra T1 running Solaris 10:</p>

<pre>   % sys
   sun4x_510
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs_sysname</b>(1), <b>livesys</b>(1)</p>
<p>The <i>OpenAFS Quick Start Guides</i> at &lt;http://docs.openafs.org/&gt;.</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
