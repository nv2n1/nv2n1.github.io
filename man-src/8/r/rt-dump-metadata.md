---
title: "rt-dump-metadata(8)"
name: "rt-dump-metadata"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-dump-metadata/"
description: "rt-dump-metadata – dump configuration metadata from an RT database"
---

<p>rt-dump-metadata – dump configuration metadata from an RT database</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-dump-metadata [--all]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;rt-dump-metadata&quot; is a tool that dumps configuration metadata from the Request Tracker database into XML format, suitable for feeding into &quot;rt-setup-database&quot;. To dump and load a full RT database, you should generally use the native database tools instead, as well as performing any necessary steps from UPGRADING.</p>
<p>This is NOT a tool for backing up an RT database. See also initialdata for more straightforward means of importing data.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--all&quot; or &quot;-a&quot;</dt> 
<dd>When run with &quot;--all&quot;, the dump will include all configuration metadata; otherwise, the metadata dump will only include 'local' configuration changes, i.e. those done manually in the web interface.</dd> 
<dt>&quot;--limit-to-privileged&quot; or &quot;-l&quot;</dt> 
<dd>Causes the dumper to only dump privileged users.</dd> 
<dt>&quot;--skip-disabled&quot; or &quot;-s&quot;</dt> 
<dd>Ignores disabled rows in the database.</dd>
</dl>
