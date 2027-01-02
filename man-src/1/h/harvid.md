---
title: "harvid(1)"
name: "harvid"
section: "1"
letter: "h"
url: "/docs/linux/man/1-harvid/"
description: "harvid – video server"
---

<p>harvid – video server</p> <h2>SYNOPSIS</h2>
<pre><code>harvid [OPTION] [document-root]</code></pre><h2>DESCRIPTION</h2>
<p>harvid - http ardour video server</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b> &lt;cmdlist&gt;, <b>--admin</b> &lt;cmdlist&gt;</dt> 
<dd>space separated list of allowed admin commands. An exclamation-mark before a command disables it. default: 'flush_cache'; available: flush_cache, purge_cache, shutdown</dd> 
<dt><b>-c</b> &lt;path&gt;, <b>--chroot</b> &lt;path&gt;</dt> 
<dd>change system root - jails server to this path</dd> 
<dt><b>-C</b> &lt;frames&gt;</dt> 
<dd>set initial frame-cache size (default: 128)</dd> 
<dt><b>-D</b>, <b>--daemonize</b></dt> 
<dd>fork into background and detach from TTY</dd> 
<dt><b>-g</b> &lt;name&gt;, <b>--groupname</b> &lt;name&gt;</dt> 
<dd>assume this user-group</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-F</b> &lt;feat&gt;, <b>--features</b> &lt;feat&gt;</dt> 
<dd>space separated list of optional features. An exclamation-mark before a features disables it. default: 'index'; available: index, seek, flatindex, keepraw</dd> 
<dt><b>-l</b> &lt;path&gt;, <b>--logfile</b> &lt;path&gt;</dt> 
<dd>specify file for log messages</dd> 
<dt><b>-M</b>, <b>--memlock</b></dt> 
<dd>attempt to lock memory (prevent cache paging)</dd> 
<dt><b>-p</b> &lt;num&gt;, <b>--port</b> &lt;num&gt;</dt> 
<dd>TCP port to listen on (default 1554)</dd> 
<dt><b>-P</b> &lt;listenaddr&gt;</dt> 
<dd>IP address to listen on (default 0.0.0.0)</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>inhibit usual output (may be used thrice)</dd> 
<dt><b>-s</b>, <b>--syslog</b></dt> 
<dd>send messages to syslog</dd> 
<dt><b>-t</b> &lt;thread-limit&gt;</dt> 
<dd>set maximum decoder-threads (default: 8)</dd> 
<dt><b>-T</b> &lt;sec&gt;, <b>--timeout</b> &lt;secs&gt;</dt> 
<dd>set a timeout after which the server will terminate if no new request arrives</dd> 
<dt><b>-u</b> &lt;name&gt;, <b>--username</b> &lt;name&gt;</dt> 
<dd>server will act as this user</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print more information (may be used twice)</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version information and exit</dd>
</dl>
<p>The default document-root (if unspecified) is the system root: / or C:\.</p>
<p>If both syslog and logfile are given that last specified option will be used.</p>
<p><b>--verbose</b> and <b>--quiet</b> are additive. The default is to print warnings and above only. Available log-levels are 'mute', 'critical, 'error', 'warning' and 'info'.</p>
<p>The <b>--features</b> option allows one to enable or disable <i>/seek</i> and <i>/index</i> http-handlers and change their respone: The 'flatindex' option concerns /index&amp;flatindex=1 which recursively indexes all video file. It is disabled by defaults since a recursive search of the default docroot / can takes a very long time. When requesting png or jpeg images harvid decodes a raw RGB frame and then encodes it again. If 'keepraw' feature is enabled, both the raw RGB and encoded image are kept in cache. The default is to invaldate the RGB frame after encoding the image.</p> <h2>EXAMPLES</h2>
<p>harvid -A '!flush_cache purge_cache shutdown' -C 256 /tmp/</p>
<p>sudo harvid -c /tmp/ -u nobody -g nogroup /</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;robin@gareus.org&gt; or https://github.com/x42/harvid/issues <br/> Website http://x42.github.com/harvid/</p>
<p>Compiled with Lavf58.45.100 Lavc58.91.100 Lavu56.51.100</p> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2002-2013, 2022 Robin Gareus &lt;robin@gareus.org&gt;</p>
