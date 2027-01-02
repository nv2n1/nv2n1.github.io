---
title: "rt-externalize-attachments(8)"
name: "rt-externalize-attachments"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-externalize-attachments/"
description: "rt-externalize-attachments – Move attachments from database to external storage"
---

<p>rt-externalize-attachments – Move attachments from database to external storage</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-externalize-attachments [options]</code></pre><h2>DESCRIPTION</h2>
<p>rt-externalize-attachments is used to move attachments out of the database to some external storage.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--age=AGE</dt> 
<dd>If age is given, then only attachments older than &quot;AGE&quot; days will be moved. By default everything is moved.</dd> 
<dt>--batchsize=NUM</dt> 
<dd>If batchsize is given, then only &quot;NUM&quot; number of attachments will be moved. By default everything is moved.</dd> 
<dt>--class=RT::Attachments or --class=RT::ObjectCustomFieldValues</dt> 
<dd>If class is given, only objects of the specificed class will be externalized.</dd> 
<dt>--ids=NUM,NUM</dt> 
<dd>Use &quot;--ids&quot; along with &quot;--class&quot; to explicitly externalize specified records.</dd> 
<dt>-h</dt> 
 
<dt>--help</dt> 
<dd>Display this documentation</dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Log a message (at level &quot;info&quot;) for each attachment, both before its upload begins and after it completes.</dd> 
<dt>--dry-run</dt> 
<dd>Make a trial run and do no changes (mostly the same output as a real run is produced). &quot;dry-run&quot; implies verbose output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;External-storage&quot; in RT_Config, RT::ExternalStorage</p>
