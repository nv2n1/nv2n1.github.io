---
title: "slattach(8)"
name: "slattach"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slattach/"
description: "slattach – attach a network interface to a serial line"
---

<p>slattach – attach a network interface to a serial line</p> <h2>SYNOPSIS</h2>
<pre><code>slattach [-dehlLmnqv] [-c command] [-p proto] [-s speed]
    [tty]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slattach</b> is a tiny little program that can be used to put a normal terminal (&quot;serial&quot;) line into one of several &quot;network&quot; modes, thus allowing you to use it for point-to-point links to other computers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>tty</b></dt> 
<dd>Path to a serial device like <i>/dev/ttyS*</i>, <i>/dev/cua*</i> or <i>/dev/ptmx</i> to spawn a new pseudo tty.</dd> 
<dt><b>[-c command]</b></dt> 
<dd>Execute <b>command</b> when the line is hung up. This can be used to run scripts or re-establish connections when a link goes down.</dd> 
<dt><b>[-d]</b></dt> 
<dd>Enable debugging output. Useful when determining why a given setup doesn't work.</dd> 
<dt><b>[-h]</b></dt> 
<dd>Exit when the carrier is lost. This works on both /dev/tty and /dev/cua devices by directly monitoring the carrier status every 15 seconds.</dd> 
<dt><b>[-v]</b></dt> 
<dd>Enable verbose output. Useful in shell scripts.</dd> 
<dt><b>[-q]</b></dt> 
<dd>Operate in quiet mode - no messages at all.</dd> 
<dt><b>[-l]</b></dt> 
<dd>Create an UUCP-style lockfile for the device in /var/lock.</dd> 
<dt><b>[-n]</b></dt> 
<dd>Equivalent to the &quot;mesg n&quot; command.</dd> 
<dt><b>[-m]</b></dt> 
<dd>Do <b>not</b> initialize the line into 8 bits raw mode.</dd> 
<dt><b>[-e]</b></dt> 
<dd>Exit right after initializing device, instead of waiting for the line to hang up.</dd> 
<dt><b>[-L]</b></dt> 
<dd>Enable 3 wire operation. The terminal is moved into CLOCAL mode, carrier watching is disabled.</dd> 
<dt><b>[-p proto]</b></dt> 
<dd>Set a specific kind of protocol to use on the line. The default is set to <b>cslip</b>, i.e. compressed SLIP. Other possible values are <b>slip</b> (normal SLIP), <b>adaptive</b> (adaptive CSLIP/SLIP), <b>ppp</b> (Point-to-Point Protocol) and <b>kiss</b> (a protocol used for communicating with AX.25 packet radio terminal node controllers). The special argument <b>tty</b> can be used to put the device back into normal serial operation. Using 'ppp' mode is not normally useful as ppp requires an additional ppp daemon <b>pppd</b> to be active on the line. For kiss connections the <b>kissattach</b> program should be used.</dd> 
<dt><b>[-s speed]</b></dt> 
<dd>Set a specific line speed, other than the default.</dd>
</dl>
<p>If no arguments are given, the current terminal line (usually: the login device) is used. Otherwise, an attempt is made to claim the indicated terminal port, lock it, and open it.</p> <h2>FILES</h2>
<p><i>/dev/cua* /var/lock/LCK.* /dev/ttyS* /dev/ptmx</i></p> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8), <b>dip</b>(8), <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8), <b>sliplogin</b>(8)</p> <h2>AUTHORS</h2>
<p>Fred N. van Kempen, &lt;waltje@uwalt.nl.mugnet.org&gt; <br/> Alan Cox, &lt;Alan.Cox@linux.org&gt; <br/> Miquel van Smoorenburg, &lt;miquels@drinkel.ow.org&gt; <br/> George Shearer, &lt;gshearer@one.net&gt; <br/> Yossi Gottlieb, &lt;yogo@math.tau.ac.il&gt;</p>
