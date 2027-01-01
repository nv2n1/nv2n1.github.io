---
title: "acpidump(1)"
name: "acpidump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpidump/"
description: "acpidump – ACPI table dump utility"
---

<p>acpidump – ACPI table dump utility</p> <h2>SYNOPSIS</h2>
<pre><code>acpidump [&lt;option&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>acpidump</b> command. The option list is taken from the interactive help.</p>
<p>The <b>acpidump</b> command extracts the ACPI tables currently in use from the running kernel in a form usable for later processing by the <b>acpixtract</b> command.</p>
<p>Invocation of <b>acpidump</b> without parameters will dump all available ACPI tables. Multiple mixed instances of the <b>-a</b> , <b>-f</b> , and <b>-n</b> parameters can be used.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Dump tables in binary format (versus the default human-readable form)  </dd> 
<dt><b>-h | -?</b></dt> 
<dd>Display this help message  </dd> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Redirect output to a file. This file can be used later by <b>acpixtract</b> to examine the contents of the ACPI tables.  </dd> 
<dt><b>-s</b></dt> 
<dd>Print table summaries only.  </dd> 
<dt><b>-v</b></dt> 
<dd>Print the version of this utility.  </dd> 
<dt><b>-z</b></dt> 
<dd>Verbose mode.  </dd> 
<dt><b>-a &lt;address&gt;</b></dt> 
<dd>Get a table from a physical address (must be superuser and you must be careful which address you use -- dmesg will typically report the addresses for the various tables).  </dd> 
<dt><b>-f &lt;binary-file&gt;</b></dt> 
<dd>Get a table from a binary file (see the <b>-b</b> option).  </dd> 
<dt><b>-n &lt;signature&gt;</b></dt> 
<dd>Get a table via it's name or signature (e.g., MADT or SSDT).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>acpixtract(1)</b></p>
 <h2>AUTHOR</h2>
<p>acpidump was written by Robert Moore &lt;robert.moore@intel.com&gt; and Chao Guan &lt;chao.guan@intel.com&gt;.</p>
<p>This manual page was written by Al Stone &lt;ahs3@redhat.com&gt; for the Fedora project (but may be used by others).</p>
