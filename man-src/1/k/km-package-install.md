---
title: "km-package-install(1)"
name: "km-package-install"
section: "1"
letter: "k"
url: "/docs/linux/man/1-km-package-install/"
description: "km-package-install – Install a Keyman keyboard package"
---

<p>km-package-install – Install a Keyman keyboard package</p> <h2>SYNOPSIS</h2>
<pre><code>km-package-install
[-h] [-s] [-f KMPFILE] [-p PACKAGE] [-l LANGTAG] [--force] [--version] [-v] [-vv]</code></pre><h2>DESCRIPTION</h2>
<p>Install a Keyman keyboard package, either a local .kmp file or specify a keyboard id to download and install, optionally specifying a language for which to install the keyboard.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b>, <b>--shared</b></dt> 
<dd>Install to shared area <i>/usr/local</i></dd> 
<dt><b>-f</b>, <b>--file</b> KMPFILE</dt> 
<dd>Keyman kmp file</dd> 
<dt><b>-p</b>, <b>--package</b> PACKAGE</dt> 
<dd>Keyman package id</dd> 
<dt><b>-l</b>, <b>--bcp47</b> LANGTAG</dt> 
<dd>bcp47 language tag</dd> 
<dt><b>--force</b></dt> 
<dd>force installation of keyboard even if it is a downgrade to an older version of the keyboard</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose logging</dd> 
<dt><b>-vv</b>, <b>--veryverbose</b></dt> 
<dd>very verbose logging</dd>
</dl>
<p>Example: km-package-install <b>-s</b> <b>-p</b> sil_el_ethiopian_latin <b>--bcp47</b> ssy-latn</p> <h2>TAB COMPLETION</h2>
<p>You may use tab completion to find keyboard packages to install. The list comes from the network so there may be a small delay before tab completion will work the first time you use it. The list of packages is cached for one week.</p>
<p>The list is the full list including keyboards that do not work on Linux, so they won't necessarily install.</p> <h2>SEE ALSO</h2>
<p>km-config(1) km-package-list-installed(1) km-package-uninstall(1)</p>
