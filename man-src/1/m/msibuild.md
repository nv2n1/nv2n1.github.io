---
title: "msibuild(1)"
name: "msibuild"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msibuild/"
description: "msibuild – build Windows Installer packages"
---

<p>msibuild – build Windows Installer packages</p> <h2>SYNOPSIS</h2>
<pre><code>msibuild &lt;MSI file&gt; [&lt;option&gt; [&lt;option&gt; ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>msibuild</b> builds Windows Installer packages (.MSI files). Existing tables and streams in the package are overwritten. If the package doesn't exist, a new one is created with an empty database.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> &lt;<i>name</i>&gt; [&lt;<i>author</i>&gt;] [&lt;<i>template</i>&gt;] [&lt;<i>UUID</i>&gt;]</dt> 
<dd>Set summary information.</dd> 
<dt><b>-q &lt;</b><i>query</i><b>&gt;</b></dt> 
<dd>Execute one or more SQL queries.</dd> 
<dt><b>-i &lt;</b><i>table</i><b>&gt;</b><b>.idt</b><b></b></dt> 
<dd>Import the given table into the database.</dd> 
<dt><b>-a &lt;</b><i>stream</i><b>&gt; &lt;</b><i>file</i><b>&gt;</b></dt> 
<dd>Add &lt;<i>stream</i>&gt; to storage with the contents of &lt;<i>file</i>&gt;.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>msibuild</b> was written by Marc-André Lureau for Red Hat, Inc. based on the MSI build tool in Wine. This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>msibuild</b> version 0.93.</p>
