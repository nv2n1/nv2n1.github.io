---
title: "acpixtract(1)"
name: "acpixtract"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpixtract/"
description: "acpixtract – ACPICA source code conversion utility"
---

<p>acpixtract – ACPICA source code conversion utility</p> <h2>SYNOPSIS</h2>
<pre><code>acpixtract [&lt;option&gt;...] &lt;acpidump-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>acpixtract</b> command. The option list is taken from the acpixtract interactive help.</p>
<p><b>acpixtract</b> extracts binary ACPI tables from the output of the <b>acpidump</b> command (see the <b>pm-tools</b> package). A default invocation will extract the DSDT and all SSDTs.</p>
<p>Much more detailed documentation may be found at http://www.acpica.org/documentation/.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Extract all tables, not just DSDT/SSDT</dd> 
<dt><b>-l</b></dt> 
<dd>List table summaries, do not extract</dd> 
<dt><b>-s &lt;signature&gt;</b></dt> 
<dd>Extract all tables with &lt;signature&gt;  </dd>
</dl> <h2>AUTHOR</h2>
<p>acpixtract was written by Robert Moore &lt;robert.moore@intel.com&gt;.</p>
<p>This manual page was written by Al Stone &lt;ahs3@redhat.com&gt; for the Fedora project (but may be used by others).</p>
