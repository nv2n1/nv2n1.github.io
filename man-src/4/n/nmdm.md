---
title: "nmdm(4)"
name: "nmdm"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nmdm/"
description: "nmdm – nullmodem terminal driver"
---

<p><code>nmdm</code> – nullmodem terminal driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device nmdm</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>nmdm_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nmdm</code> driver provides two <a href="/docs/linux/man/4-tty/">tty</a>(4) devices connected by a virtual “null modem” cable.</p>
<p>If either of the two tty devices have the <code>CDSR_OFLOW</code> bit (“<code>stty dsrflow</code>”) set in their line discipline, the <code>nmdm</code> device will emulate the speed configured in the termios(4) settings. The speed emulation works independently in the two directions, controlled by the slower end's termios settings (<var>c_ispeed</var>, <var>c_ospeed</var>, <code>CS5 ... CS8</code>, <code>CSTOPB</code> and <code>PARENB</code>).</p> <h2>FILES</h2>
<dl> 
<dt>/dev/nmdm<var>N</var>[AB]</dt> 
<dd>nullmodem device nodes. Where the A node has a matching B node.</dd>
</dl>
<p>The <code>nmdm</code> driver implements “on-demand device creation” so simply accessing a given instance in /dev will create it.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-stty/">stty</a>(1), termios(4), <a href="/docs/linux/man/4-tty/">tty</a>(4)</p> <h2>HISTORY</h2>
<p>The <code>nmdm</code> driver first appeared in FreeBSD 4.4.</p>
