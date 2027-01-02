---
title: "addld(1)"
name: "addld"
section: "1"
letter: "a"
url: "/docs/linux/man/1-addld/"
description: "addld – Lexicon & Dictionary module creation tool for SWORD Project"
---

<p>addld – Lexicon &amp; Dictionary module creation tool for SWORD Project</p> <h2>SYNOPSIS</h2>
<pre><code>addld -a FILE key [PATH] addld -d FILE key addld -l FILE target_key link_name addld -c FILE</code></pre><h2>DESCRIPTION</h2>
<p>A command line utility to create and manipule Lexicon &amp; Dictionary SWORD modules. It can be used to add, delete and link L&amp;D keys within module. It can also be used to create new L&amp;D modules.</p>
<dl> 
<dt><b>-a FILE key [PATH]</b></dt> 
<dd>The form is used to add a key to a L&amp;D module. Optionally path can be used to the file with the entry.</dd> 
<dt><b>-d FILE key</b></dt> 
<dd>This form is used to delete a key from a file.</dd> 
<dt><b>-l FILE target_key link_name</b></dt> 
<dd>This form is used to link two keys in the module.</dd> 
<dt><b>-c FILE</b></dt> 
<dd>This is used to create a new module</dd>
</dl> <h2>OPTIONS</h2>
<p>To use 4-byte L&amp;D instead of 2-byte, insert a 4 immediately after the '-'.</p>
<p>To use zLD instead of 2-byte, insert a z immediately after the '-'.</p> <h2>Authors</h2>
<p>This manual page was written by Dmitrijs Ledkovs &lt;dmitrij.ledkov@gmail.com&gt; for Debian project but may be used by others.</p>
