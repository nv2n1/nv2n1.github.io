---
title: "csscapture_py3(1)"
name: "csscapture_py3"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csscapture_py3/"
description: "csscapture – Downloads CSS stylesheets."
---

<p><b>csscapture - Downloads CSS stylesheets.</b></p> <h2>SYNOPSIS</h2>
<pre><code>csscapture [options...] URL</code></pre><h2>DESCRIPTION</h2>
<p><b>CSSCapture downloads all referenced CSS stylesheets of a given</b> <i>URL</i> and saves them to a given target directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, <b>--debug</b></b></dt> 
<dd>Show debug messages during capturing.</dd> 
<dt><b>-h, <b>--help</b></b></dt> 
<dd>Show help message and exit.</dd> 
<dt><b>-m. <b>--minified</b></b></dt> 
<dd>Saves minified version of captured files.</dd> 
<dt><b>-n, <b>--notsave</b></b></dt> 
<dd>If given, files are NOT saved, only log is written.</dd> 
<dt><b>-s<i> DIR</i>, <b>--saveto</b>=<i>DIR</i></b></dt> 
<dd>Save retrieved files to <i>DIR</i>, defaults to <b>./_CSSCapture_SAVED</b>.</dd> 
<dt><b>-u<i> UA</i>, <b>--useragent</b>=<i>UA</i></b></dt> 
<dd>Useragent to use for request of <i>URL</i>, default is urllib2s default.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>/usr/share/doc/python-cssutils-doc/docs/html/docs/index.html</dt> 

</dl>
