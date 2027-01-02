---
title: "pelican-themes(1)"
name: "pelican-themes"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pelican-themes/"
description: "pelican-themes – install themes for Pelican"
---

<p>pelican-themes – install themes for Pelican</p> <h2>DESCRIPTION</h2>
<p>usage: pelican-themes [-h] [-l | <b>-p</b> | <b>-V]</b> [-i theme path [theme path ...]]</p>
<dl> 
<dt>[-r theme name [theme name ...]]</dt> 
<dd>[-U theme path [theme path ...]] [-s theme path [theme path ...]] [-c] [-v]</dd>
</dl>
<p>Install themes for Pelican</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Show the themes already installed and exit</dd> 
<dt><b>-p</b>, <b>--path</b></dt> 
<dd>Show the themes path and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version of this script</dd> 
<dt><b>-i</b> theme path [theme path ...], <b>--install</b> theme path [theme path ...]</dt> 
<dd>The themes to install</dd> 
<dt><b>-r</b> theme name [theme name ...], <b>--remove</b> theme name [theme name ...]</dt> 
<dd>The themes to remove</dd> 
<dt><b>-U</b> theme path [theme path ...], <b>--upgrade</b> theme path [theme path ...]</dt> 
<dd>The themes to upgrade</dd> 
<dt><b>-s</b> theme path [theme path ...], <b>--symlink</b> theme path [theme path ...]</dt> 
<dd>Same as `--install', but create a symbolic link instead of copying the theme. Useful for theme development</dd> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>Remove the broken symbolic links of the theme path</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output</dd>
</dl>
