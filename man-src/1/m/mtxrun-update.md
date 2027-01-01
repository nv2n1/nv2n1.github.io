---
title: "mtxrun-update(1)"
name: "mtxrun-update"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtxrun-update/"
description: "mtx-update – ConTeXt Minimals Updater"
---

<p> mtx-update – ConTeXt Minimals Updater</p> <h2>SYNOPSIS</h2>
<pre><code>mtxrun --script update [ OPTIONS ... ] [ FILENAMES ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ConTeXt Minimals Updater</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--platform=string</b></dt> 
<dd>platform (windows, linux, linux-64, osx-intel, osx-ppc, linux-ppc)</dd> 
<dt><b>--server=string</b></dt> 
<dd>repository url (rsync://contextgarden.net)</dd> 
<dt><b>--module=string</b></dt> 
<dd>repository url (minimals)</dd> 
<dt><b>--repository=string</b></dt> 
<dd>specify version (current, experimental)</dd> 
<dt><b>--context=string</b></dt> 
<dd>specify version (current, latest, beta, yyyy.mm.dd)</dd> 
<dt><b>--rsync=string</b></dt> 
<dd>rsync binary (rsync)</dd> 
<dt><b>--texroot=string</b></dt> 
<dd>installation directory (not guessed for the moment)</dd> 
<dt><b>--engine=string</b></dt> 
<dd>tex engine (luatex, pdftex, xetex)</dd> 
<dt><b>--modules=string</b></dt> 
<dd>extra modules (can be list or 'all')</dd> 
<dt><b>--fonts=string</b></dt> 
<dd>additional fonts (can be list or 'all')</dd> 
<dt><b>--goodies=string</b></dt> 
<dd>extra binaries (like scite and texworks)</dd> 
<dt><b>--force</b></dt> 
<dd>instead of a dryrun, do the real thing</dd> 
<dt><b>--update</b></dt> 
<dd>update minimal tree</dd> 
<dt><b>--make</b></dt> 
<dd>also make formats and generate file databases</dd> 
<dt><b>--keep</b></dt> 
<dd>don't delete unused or obsolete files</dd> 
<dt><b>--state</b></dt> 
<dd>update tree using saved state</dd> 
<dt><b>--cygwin</b></dt> 
<dd>adapt drive specs to cygwin</dd> 
<dt><b>--mingw</b></dt> 
<dd>assume mingw binaries being used</dd> 
<dt><b>--silent</b></dt> 
<dd>less (or no) logging</dd>
</dl> <h2>AUTHOR</h2>
<p>More information about ConTeXt and the tools that come with it can be found at:</p>

<p><b>maillist:</b> ntg-context@ntg.nl / http://www.ntg.nl/mailman/listinfo/ntg-context</p>
<p><b>webpage:</b> http://www.pragma-ade.nl / http://tex.aanhet.net</p>
<p><b>wiki:</b> http://contextgarden.net</p>
