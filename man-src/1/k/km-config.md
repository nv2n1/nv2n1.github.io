---
title: "km-config(1)"
name: "km-config"
section: "1"
letter: "k"
url: "/docs/linux/man/1-km-config/"
description: "km-config – Launches Keyman Configuration for installing and showing information about Keyman keyboards"
---

<p>km-config – Launches Keyman Configuration for installing and showing information about Keyman keyboards</p> <h2>SYNOPSIS</h2>
<pre><code>km-config
[-h] [-i INSTALL] [--version] [-v] [-vv] [INSTALL]</code></pre><h2>DESCRIPTION</h2>
<p>Keyman makes it possible for you to type in over 1,000 languages on Windows, Linux, macOS, iPhone, iPad, Android tablets and phones, and even instantly in your web browser.</p>
<p>With the world's most powerful keyboarding engine, intuitive and rapid text input is now possible in your language, and for over 99% of the global population's mother tongues!</p>
<p>km-config shows the currently installed Keyman keyboard packages and allows you to view information about them. It enables you to download new keyboard packages from the website or install from local files.</p> <h3>positional arguments:</h3>
<dl> 
<dt>INSTALL</dt> 
<dd>download and/or install .kmp package. INSTALL can either be a downloaded .kmp file, a file:// URL pointing to a .kmp file, or a keyman:// URL, possibly with a bcp47=&lt;language&gt; specified (e.g. keyman://downl oad/keyboard/sil_el_ethiopian_latin?bcp47=ssy-latn).</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--install</b> INSTALL</dt> 
<dd>download and/or install .kmp package. INSTALL can either be a downloaded .kmp file, a file:// URL pointing to a .kmp file, or a keyman:// URL, possibly with a bcp47=&lt;language&gt; specified (e.g. keyman://downl oad/keyboard/sil_el_ethiopian_latin?bcp47=ssy-latn).</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose logging</dd> 
<dt><b>-vv</b>, <b>--veryverbose</b></dt> 
<dd>very verbose logging</dd>
</dl> <h2>SEE ALSO</h2>
<p>km-package-install(1) km-package-list-installed(1) km-package-uninstall(1)</p>
