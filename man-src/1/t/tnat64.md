---
title: "tnat64(1)"
name: "tnat64"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tnat64/"
description: "tnat64 – Shell wrapper to simplify the use of the tnat64(8) library to transparently allow an application to connect to IPv4 hosts via NAT64 on IPv6-only systems when the application doesn't support IPv6 itself."
---

<p><b>tnat64</b> - Shell wrapper to simplify the use of the tnat64(8) library to transparently allow an application to connect to IPv4 hosts via NAT64 on IPv6-only systems when the application doesn't support IPv6 itself.</p> <h2>SYNOPSIS</h2>
<pre><code>tnat64 [application [application's arguments]]
or tnat64 [on|off]
or tnat64</code></pre><h2>DESCRIPTION</h2>
<p><b>tnat64</b> is a wrapper between the tnat64 library and the application what you would like to run through NAT64.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[application </b><b>[application's arguments]]</b></dt> 
<dd>run the application as specified with the environment (LD_PRELOAD) set such that tnat64(8) will transparently forward all connections to the NAT64 via IPv6</dd> 
<dt><b>[on|off]</b></dt> 
<dd>this option adds or removes tnat64(8) from the LD_PRELOAD environment variable. When tnat64(8) is in this variable all executed applications are automatically NAT64-ed. If you want to use this function, you HAVE to source the shell script from yours, like this: &quot;source /usr/bin/tnat64&quot; or &quot;. /usr/bin/tnat64&quot; <br/> Example: <br/> &quot;. tnat64 on&quot; -- add the tnat64 lib to LD_PRELOAD <br/> &quot;. tnat64 off&quot; -- remove the tnat64 lib from LD_PRELOAD</dd> 
<dt><b>[show|sh]</b></dt> 
<dd>show the current value of the LD_PRELOAD variable</dd> 
<dt><b>&lt;without any argument&gt;</b></dt> 
<dd>create a new shell with LD_PRELOAD including tnat64(8).</dd>
</dl> <h2>AUTHOR</h2>
<p>This script was created by Tamas SZERB &lt;toma@rulez.org&gt; for the Debian package of tsocks. It (along with this manual page) have since been adapted into the main tsocks project and modified, and then modified to be used with tnat64.</p>
