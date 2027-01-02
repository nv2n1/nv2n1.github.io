---
title: "slcand(1)"
name: "slcand"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slcand/"
description: "slcand – manual page for slcand 2023.03-1build1"
---

<p>slcand – manual page for slcand 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>slcand [options] &lt;tty&gt; [canif-name]</code></pre><h2>DESCRIPTION</h2>
<p>./slcand - userspace daemon for serial line CAN interface driver SLCAN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>(send open command 'O\r')</dd> 
<dt><b>-c</b></dt> 
<dd>(send close command 'C\r')</dd> 
<dt><b>-f</b></dt> 
<dd>(read status flags with 'F\r' to reset error states)</dd> 
<dt><b>-l</b></dt> 
<dd>(send listen only command 'L\r', overrides <b>-o</b>)</dd> 
<dt><b>-s</b> &lt;speed&gt;</dt> 
<dd>(set CAN speed 0..8)</dd> 
<dt><b>-S</b> &lt;speed&gt;</dt> 
<dd>(set UART speed in baud)</dd> 
<dt><b>-t</b> &lt;type&gt;</dt> 
<dd>(set UART flow control type 'hw' or 'sw')</dd> 
<dt><b>-b</b> &lt;btr&gt;</dt> 
<dd>(set bit time register value)</dd> 
<dt><b>-F</b></dt> 
<dd>(stay in foreground; no daemonize)</dd> 
<dt><b>-h</b></dt> 
<dd>(show this help page)</dd>
</dl> <h2>EXAMPLES</h2>
<p>slcand -o -c -f -s6 ttyUSB0</p>
<p>slcand -o -c -f -s6 ttyUSB0 can0</p>
<p>slcand -o -c -f -s6 /dev/ttyUSB0</p>
