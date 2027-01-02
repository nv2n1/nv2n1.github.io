---
title: "extract_mohawk(6)"
name: "extract_mohawk"
section: "6"
letter: "e"
url: "/docs/linux/man/6-extract_mohawk/"
description: "extract_mohawk – Mohawk archive extraction tool"
---

<p>extract_mohawk – Mohawk archive extraction tool</p> <h2>SYNOPSIS</h2>
<pre><code>extract_mohawk [--raw|--convert] [--ftindex|--no-ftindex] [--ftflags|--no-ftflags] &lt;mohawk archive&gt; [&lt;tag id&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>extract_mohawk</b> extracts the resources contained in a Mohawk archive. (Mohawk archives are used by the Brøderbund Mohawk engine, in games such as Myst, Riven, the Living Books series, the Carmen Sandiego series...)</p>
<p>If <i>tag id</i> is specified, only matching resources are extracted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--raw</b></dt> 
<dd>dumps resources as raw binary dumps (this is the default setting).</dd> 
<dt><b>--convert</b></dt> 
<dd>converts resources where possible.</dd> 
<dt><b>--ftindex</b></dt> 
<dd>prepends the file table index to extracted resource names (this is the default setting).</dd> 
<dt><b>--no-ftindex</b></dt> 
<dd>doesn't prepend the file table index to extracted resource names.</dd> 
<dt><b>--ftflags</b></dt> 
<dd>prepends the file table flags to extracted resource names (this is the default setting).</dd> 
<dt><b>--no-ftflags</b></dt> 
<dd>doesn't prepend the file table flags to the extracted resource names.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>construct_mohawk</b>(6)</p> <h2>AUTHORS</h2>
<p>This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>scummvm-tools</b> version 2.0.</p>
