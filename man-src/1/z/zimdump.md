---
title: "zimdump(1)"
name: "zimdump"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zimdump/"
description: "zimdump – dump a ZIM file"
---

<p>zimdump – dump a ZIM file</p> <h2>SYNOPSIS</h2>
<pre><code>zimdump [options] zimfile</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>zimfile</dt> 
<dd>The ZIM file to dump</dd> 
<dt><b>-F</b></dt> 
<dd>print fileinfo</dd> 
<dt><b>-N</b> NS</dt> 
<dd>print info about namespace</dd> 
<dt><b>-i</b></dt> 
<dd>print info about articles</dd> 
<dt><b>-d</b></dt> 
<dd>print data of articles</dd> 
<dt><b>-p</b></dt> 
<dd>print page</dd> 
<dt><b>-f</b> TITLE</dt> 
<dd>find article</dd> 
<dt><b>-u</b> URL</dt> 
<dd>find article by url</dd> 
<dt><b>-t</b></dt> 
<dd>sort (and find) articles by title instead of url</dd> 
<dt><b>-l</b></dt> 
<dd>list articles</dd> 
<dt><b>-L</b></dt> 
<dd>list articles as table</dd> 
<dt><b>-o</b> INDEX</dt> 
<dd>locate article by index</dd> 
<dt><b>-x</b></dt> 
<dd>print extra parameters</dd> 
<dt><b>-n</b> NS</dt> 
<dd>specify namespace (default 'A')</dd> 
<dt><b>-D</b> DIR</dt> 
<dd>dump all files into directory</dd> 
<dt><b>-s</b></dt> 
<dd>Use symlink to dump html redirect. Else create HTML redirect file.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose (print uncompressed length of articles when <b>-i</b> is set, print namespaces with counts with <b>-F</b>)</dd> 
<dt><b>-V</b></dt> 
<dd>print the software version number</dd> 
<dt><b>-Z</b></dt> 
<dd>dump index data</dd> 
<dt><b>-C</b></dt> 
<dd>verify checksum  </dd>
</dl>
