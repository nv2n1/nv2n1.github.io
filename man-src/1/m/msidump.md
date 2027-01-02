---
title: "msidump(1)"
name: "msidump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msidump/"
description: "msidump – dump the tables and streams contained in Windows Installer packages"
---

<p>msidump – dump the tables and streams contained in Windows Installer packages</p> <h2>SYNOPSIS</h2>
<pre><code>msidump [&lt;option&gt; [&lt;option&gt; ...]] &lt;MSI file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>msidump</b> dumps the tables and streams contained in Windows Installer packages (.MSI files).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--tables</b></dt> 
<dd>Dump the tables. This is the default.</dd> 
<dt><b>-s</b>, <b>--streams</b></dt> 
<dd>Dump the streams.</dd> 
<dt><b>-S</b>, <b>--signature</b></dt> 
<dd>Dump the signature, parsed as ASN.1.</dd> 
<dt><b>-d</b>, <b>--directory</b> &lt;<i>directory</i>&gt;</dt> 
<dd>Dump to the given <i>directory</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<p>More than one of <b>-t</b>, <b>-s</b> or <b>-S</b> may be specified.</p> <h2>AUTHORS</h2>
<p><b>msidump</b> was written by Marc-André Lureau for Red Hat, Inc. This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>msidump</b> version 0.93.</p>
