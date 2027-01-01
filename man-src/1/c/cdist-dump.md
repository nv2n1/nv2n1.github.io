---
title: "cdist-dump(1)"
name: "cdist-dump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdist-dump/"
description: "cdist-dump – Dump data from local cdist cache"
---

<p>cdist-dump – Dump data from local cdist cache</p> <h2>SYNOPSIS</h2>
<pre><code>cdist-dump [options] [host...]</code></pre><h2>DESCRIPTION</h2>
<p>cdist-dump is a helper script that dumps data from local cdist cache for specified hosts. If host is not specified then all data from cache directory is dumped. Default cache directory is '~/.cdist/cache'.</p>
<p>cdist-dump can be used for debugging existing types, host configuration and new types.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a</b></dt> 
<dd>dump all</dd> 
<dt><b>-C CACHE-DIR</b></dt> 
<dd>use specified CACHE-DIR (default: ~/.cdist/cache)</dd> 
<dt><b>-c</b></dt> 
<dd>dump code-*</dd> 
<dt><b>-d DELIMITER</b></dt> 
<dd>delimiter used for filename and line number prefix (default: ':')</dd> 
<dt><b>-E</b></dt> 
<dd>dump global explorers</dd> 
<dt><b>-e</b></dt> 
<dd>dump type explorers</dd> 
<dt><b>-F</b></dt> 
<dd>disable filename prefix (enabled by default)</dd> 
<dt><b>-f</b></dt> 
<dd>enable filename prefix (default)</dd> 
<dt><b>-g</b></dt> 
<dd>dump gencode-*</dd> 
<dt><b>-h</b></dt> 
<dd>show this help screen and exit</dd> 
<dt><b>-L</b></dt> 
<dd>disable line number prefix (default)</dd> 
<dt><b>-l</b></dt> 
<dd>enable line number prefix (disabled by default)</dd> 
<dt><b>-m</b></dt> 
<dd>dump messages</dd> 
<dt><b>-o</b></dt> 
<dd>dump executions' stdout</dd> 
<dt><b>-p</b></dt> 
<dd>dump parameters</dd> 
<dt><b>-r</b></dt> 
<dd>dump executions' stderr</dd> 
<dt><b>-V</b></dt> 
<dd>show version and exit</dd> 
<dt><b>-v</b></dt> 
<dd>increase verbosity</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Dump all
% cdist-dump -a
# Dump only code-* output
% cdist-dump -c
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist</b>(1)</p> <h2>AUTHORS</h2>
<p>Darko Poljak &lt;&lt;darko.poljak--@--ungleich.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Darko Poljak. Free use of this software is granted under the terms of the GNU General Public License v3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
