---
title: "rmsgcat(1)"
name: "rmsgcat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmsgcat/"
description: "rmsgcat – concatenates and merges PO files"
---

<p>rmsgcat – concatenates and merges PO files</p> <h2>SYNOPSIS</h2>
<pre><code>rmsgcat [OPTIONS] PO_FILE1 PO_FILE2 ...</code></pre><h2>DESCRIPTION</h2>
<p>Concatenates and merges PO files.</p> <h3>Specific options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>Write output to specified file (default: the standard output)</dd> 
<dt><b>--sort-by-msgid</b></dt> 
<dd>Sort output by msgid</dd> 
<dt><b>--sort-by-location</b></dt> 
<dd>Sort output by location</dd> 
<dt><b>--sort-by-file</b></dt> 
<dd>Sort output by location It is same as <b>--sort-by-location</b> Just for GNU gettext's msgcat compatibility</dd> 
<dt><b>--[no-]sort-output</b></dt> 
<dd>Sort output by msgid It is same as <b>--sort-by-msgid</b> Just for GNU gettext's msgcat compatibility</dd> 
<dt><b>--no-location</b></dt> 
<dd>Remove location information</dd> 
<dt><b>--no-all-comments</b></dt> 
<dd>Remove all comments</dd> 
<dt><b>--width</b>=<i>WIDTH</i></dt> 
<dd>Set output page width (78)</dd> 
<dt><b>--[no-]wrap</b></dt> 
<dd>Break long message lines, longer than the output page width, into several lines (true)</dd> 
<dt><b>--no-fuzzy</b></dt> 
<dd>Ignore fuzzy entries</dd> 
<dt><b>--no-report-warning</b></dt> 
<dd>Don't report warning messages</dd> 
<dt><b>--no-obsolete-entries</b></dt> 
<dd>Don't output obsolete entries</dd> 
<dt><b>--remove-header-field</b>=<i>FIELD</i></dt> 
<dd>Remove FIELD from header Specify this option multiple times to remove multiple header fields</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was created by Hleb Valoshka &lt;375gnu@gmail.com&gt;, using program help2man.</p>
