---
title: "yaskkserv_simple(1)"
name: "yaskkserv_simple"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaskkserv_simple/"
description: "yaskkserv_simple – Yet Another SKK SERVer (simple version)"
---

<p>yaskkserv_simple – Yet Another SKK SERVer (simple version)</p> <h2>SYNOPSIS</h2>
<pre><code>yaskkserv_simple [OPTION] dictionary</code></pre><h2>DESCRIPTION</h2>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>yaskkserv is a dictionary server for the SKK Japanese input method system. yaskkserv is written in C++ from scratch in consideration of embedded environment, but is compatible with skkserv on the protocol behavior.</p>
<p>yaskkserv_simple can handle only one dictionary. Many other features are also disabled, but it offers fast basic functions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>enable debug mode (default disable)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b>=<i>LEVEL</i></dt> 
<dd>loglevel (range [0 - 9] default 1)</dd> 
<dt><b>-m</b>, <b>--max-connection</b>=<i>N</i></dt> 
<dd>max connection (default 8)</dd> 
<dt><b>-p</b>, <b>--port</b>=<i>PORT</i></dt> 
<dd>set port (default 1178)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>enable debug mode (default disable)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b>=<i>LEVEL</i></dt> 
<dd>loglevel (range [0 - 9] default 1)</dd> 
<dt><b>-m</b>, <b>--max-connection</b>=<i>N</i></dt> 
<dd>max connection (default 8)</dd> 
<dt><b>-p</b>, <b>--port</b>=<i>PORT</i></dt> 
<dd>set port (default 1178)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006, 2007, 2008 Tadashi Watanabe.</p> <h2>SEE ALSO</h2>
<p><b>yaskkserv_hairy</b>(1), <b>yaskkserv_normal</b>(1), <b>yaskkserv_make_dictionary</b>(1).</p> <h2>AUTHOR</h2>
<p>yaskkserv was written by Tadashi Watanabe &lt;wac@umiushi.org&gt;.</p>
<p>This manual page was written by KURASHIKI Satoru &lt;lurdan@gmail.com&gt;, for the Debian project (but may be used by others).</p>
