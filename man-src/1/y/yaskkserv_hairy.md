---
title: "yaskkserv_hairy(1)"
name: "yaskkserv_hairy"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaskkserv_hairy/"
description: "yaskkserv_hairy – Yet Another SKK SERVer (feature-rich version)"
---

<p>yaskkserv_hairy – Yet Another SKK SERVer (feature-rich version)</p> <h2>SYNOPSIS</h2>
<pre><code>yaskkserv_hairy [OPTION] dictionary [dictionary...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>yaskkserv is a dictionary server for the SKK Japanese input method system. yaskkserv is written in C++ from scratch in consideration of embedded environment, but is compatible with skkserv on the protocol behavior.</p>
<p>yaskkserv_hairy supports server completion function in addition to features of yaskkserv_normal.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--check-update</b></dt> 
<dd>check update dictionary (default disable)</dd> 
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
<dt><b>--server-completion-midasi-length</b>=<i>LENGTH</i></dt> 
<dd>set midasi length (range [256 - 32768] default 2048)</dd> 
<dt><b>--server-completion-midasi-string-size</b>=<i>SIZE</i></dt> 
<dd>set midasi string size (range [16384 - 1048576] default 262144)</dd> 
<dt><b>--server-completion-test</b>=<i>type</i></dt> 
<dd>1:default 2:ignore slash 3:space 4:space and protocol 'c'</dd> 
<dt><b>--google-cache</b>=<i>ENTRIES</i></dt> 
<dd>cache (ENTRIES quantity) to access Google API. use with care.</dd> 
<dt><b>--google-japanese-input</b>=<i>type</i></dt> 
<dd>disable(default)/notfound/notfound-suggest-input/notfound-input-suggest/dictionary</dd> 
<dt><b>--google-japanese-input-timeout</b></dt> 
<dd>timeout seconds (default 2.5)</dd> 
<dt><b>--google-suggest</b></dt> 
<dd>enable google suggest for DICT-URL in addition to google japanese input</dd> 
<dt><b>--use-http</b></dt> 
<dd>use http instead of https to access google API</dd> 
<dt><b>--use-ipv6</b></dt> 
<dd>enable IPv6</dd> 
<dt><b>--no-daemonize</b></dt> 
<dd>run foreground (disable daemonize)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2014 Tadashi Watanabe.</p> <h2>SEE ALSO</h2>
<p><b>yaskkserv_normal</b>(1), <b>yaskkserv_simple</b>(1), <b>yaskkserv_make_dictionary</b>(1).</p> <h2>AUTHOR</h2>
<p>yaskkserv was written by Tadashi Watanabe &lt;wac@umiushi.org&gt;.</p>
<p>This manual page was written by KURASHIKI Satoru &lt;lurdan@gmail.com&gt;, for the Debian project (but may be used by others).</p>
