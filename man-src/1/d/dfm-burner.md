---
title: "dfm-burner(1)"
name: "dfm-burner"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dfm-burner/"
description: "dfm-burner – optical disc burning tool for DDE"
---

<p>dfm-burner – optical disc burning tool for DDE</p> <h2>SYNOPSIS</h2>
<pre><code>dfm-burner &lt;command&gt; [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Optical disc burning tool for Deepin File Manager. Use 'dfm-burner info /dev/sr0' to check disc status before burning.</p> <h3>Commands:</h3>
<dl> 
<dt>info</dt> 
<dd>Show disc info (type, capacity, free space)</dd> 
<dt>burn</dt> 
<dd>Burn files or folders to disc</dd> 
<dt>write-iso</dt> 
<dd>Write an .iso image to disc</dd> 
<dt>dump-iso</dt> 
<dd>Read disc and save as .iso image</dd> 
<dt>erase</dt> 
<dd>Erase a rewritable disc (CD-RW, DVD-RW, BD-RE)</dd> 
<dt>check</dt> 
<dd>Scan disc for read errors</dd> 
<dt>checksum</dt> 
<dd>SM3 checksum verification (gen / verify)</dd> 
<dt>pw</dt> 
<dd>Incremental file operations (UDF packet writing)</dd>
</dl> <h3>Tips:</h3>
<dl> 
<dt>- Find your device:</dt> 
<dd>ls /dev/sr*</dd> 
<dt>- Get started:</dt> 
<dd>dfm-burner info <i>/dev/sr0</i></dd> 
<dt>- Quick burn:</dt> 
<dd>dfm-burner burn <i>/dev/sr0</i> ./my-folder</dd>
</dl>
<p>Run 'dfm-burner &lt;command&gt; <b>--help</b>' for details.</p>
