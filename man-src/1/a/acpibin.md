---

title: "acpibin(1)"
name: "acpibin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpibin/"
description: "acpibin – ACPI binary AML file utility"
---

<p>acpibin – ACPI binary AML file utility</p> <h2>SYNOPSIS</h2>
<pre><code>acpibin [&lt;option&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>acpibin</b> command. The option list is taken from the acpibin interactive help.</p>
<p><b>acpibin</b> is a command provided to perform some basic and common operations on AML binary files.</p>
<p>Much more detailed documentation may be found at http://www.acpica.org/documentation/.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c &lt;file1&gt; &lt;file2&gt;</b></dt> 
<dd>Compare two binary AML files</dd> 
<dt><b>-d &lt;in&gt; &lt;out&gt;</b></dt> 
<dd>Dump AML binary to text file</dd> 
<dt><b>-e &lt;sig&gt; &lt;in&gt; &lt;out&gt;</b></dt> 
<dd>Extract binary AML table from acpidump file</dd> 
<dt><b>-h &lt;file&gt;</b></dt> 
<dd>Display table header for binary AML file</dd> 
<dt><b>-s &lt;file&gt;</b></dt> 
<dd>Update checksum for binary AML file</dd> 
<dt><b>-t</b></dt> 
<dd>Terse mode  </dd>
</dl> <h2>AUTHOR</h2>
<p>acpibin was written by Robert Moore &lt;robert.moore@intel.com&gt;.</p>
<p>This manual page was written by Al Stone &lt;ahs3@redhat.com&gt; for the Fedora project (but may be used by others).</p>
