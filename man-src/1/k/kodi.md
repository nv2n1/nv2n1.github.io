---

title: "kodi(1)"
name: "kodi"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kodi/"
description: "kodi.bin – Kodi main executable"
---

<p>kodi.bin – Kodi main executable</p> <h2>SYNOPSIS</h2>
<pre><code>kodi.bin [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This is the main executable that will run Kodi.</p> <h3>Arguments:</h3>
<dl> 
<dt><b>-fs</b></dt> 
<dd>Runs Kodi in full screen</dd> 
<dt><b>--standalone</b></dt> 
<dd>Kodi runs in a stand alone environment without a window manager and supporting applications. For example, that enables network settings.</dd> 
<dt><b>-p</b> or <b>--portable</b></dt> 
<dd>Kodi will look for configurations in install folder instead of ~/.kodi</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>--test</b> [<i>FILE</i>]</dt> 
<dd>Enable test mode. <i>FILE</i> must be readable.</dd> 
<dt><b>--settings=</b>&lt;<i>filename</i>&gt;</dt> 
<dd>Loads specified file after advancedsettings.xml replacing any settings specified. The <i>filename</i> must exist in special://xbmc/system/.</dd> 
<dt><b>--windowing=</b>&lt;<i>system</i>&gt;</dt> 
<dd>Select which windowing method to use. Available window systems are: x11 wayland gbm</dd>
</dl>
