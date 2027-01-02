---
title: "efi-readvar(1)"
name: "efi-readvar"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efi-readvar/"
description: "efi-readvar – tool for showing secure variables"
---

<p>efi-readvar – tool for showing secure variables</p> <h2>SYNOPSIS</h2>
<pre><code>efi-readvar: [-v &lt;var&gt;] [-s &lt;list&gt;[-&lt;entry&gt;]] [-o &lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>with no arguments, prints out the entire secure variable database and expands the contents of hashes and X509 certificates. May be restricted to specific variables and specific signatures within variables. Note that EFI signature lists are numbered from zero and may contain one or more entries (also numbered from zero), so 0-0 represents the first entry of signature list zero.</p>
<p>List the contents of the UEFI signature databases</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> &lt;var&gt;</dt> 
<dd>list only the contents of &lt;var&gt;</dd> 
<dt><b>-s</b> &lt;list&gt;[-&lt;entry&gt;]</dt> 
<dd>list only a given signature list (and optionally</dd>
<dd>only a given entry in that list</dd></dl>
<dl> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>output the requested signature lists to &lt;file&gt;</dd>
</dl> <h2>EXAMPLES</h2>
<p>To see all the variables, type</p>
<p>efi-readvars</p>
<p>To see the second entry of signature list 1 for the db variable, do</p>
<p>efi-readvars -v db -s 1-1</p>
<p>To see all entries of signature list 0 for the KEK</p>
<p>efi-readvars -v KEK -s 0</p>
