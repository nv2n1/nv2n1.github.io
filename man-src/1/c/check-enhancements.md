---
title: "check-enhancements(1)"
name: "check-enhancements"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check-enhancements/"
description: "check-enhancements – show enhancement packages"
---

<p>check-enhancements – show enhancement packages</p> <h2>SYNOPSIS</h2>
<pre><code>check-enhancements ( -ip | -ie | -h | --verbose | --version )</code></pre><h2>OPTIONS</h2>
<dl> 
 
<dd>Program options start with dash or double dash, otherwise they are interpreted as package names. Only non-installed enhancement packages are printed out by default, use <b>-ie</b> to show them all.</dd>
</dl>
<p><b>-ip</b>, <b>--ip</b>, <b>-installed-packages</b>, <b>--installed-packages</b></p>
<dl> 
 
<dd>Show enhancements of all installed packages (could be slow)</dd>
</dl>
<p><b>-ie</b>, <b>--ie</b>, <b>-installed-enhancements</b>, <b>--installed-enhancements</b></p>
<dl> 
 
<dd>Show installed enhancement packages too</dd>
</dl>
<p><b>-h</b>, <b>-help</b>, <b>--help</b></p>
<p><b>-version</b>, <b>--version</b></p>
<p><b>-verbose</b>, <b>--verbose</b></p> <h2>EXAMPLES</h2>
<p># check enhancement packages of all installed packages</p>
<dl> 
 
<dd>check-enhancements -ip</dd>
</dl>
<p># check enhancement packages of selected packages</p>
<dl> 
 
<dd>check-enhancements pkg1 pkgN</dd>
</dl>
