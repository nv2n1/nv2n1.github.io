---

title: "tsocks(1)"
name: "tsocks"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsocks/"
description: "tsocks – Shell wrapper to simplify the use of the tsocks(8) library to transparently allow an application to use a SOCKS proxy"
---

<p><b>tsocks</b> - Shell wrapper to simplify the use of the <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8) library to transparently allow an application to use a SOCKS proxy</p> <h2>SYNOPSIS</h2>
<pre><code>tsocks [application [application's arguments]]
or tsocks [-on|-off]
or tsocks</code></pre><h2>DESCRIPTION</h2>
<p><b>tsocks</b> is a wrapper between the tsocks library and the application what you would like to run socksified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[application </b><b>[application's arguments]]</b></dt> 
<dd>run the application as specified with the environment (LD_PRELOAD) set such that <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8) will transparently proxy SOCKS connections in that program</dd> 
<dt><b>[-on|-off]</b></dt> 
<dd>this option adds or removes <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8) from the LD_PRELOAD environment variable. When <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8) is in this variable all executed applications are automatically socksified. If you want to use this function, you HAVE to source the shell script from yours, like this: &quot;source /usr/bin/tsocks&quot; or &quot;. /usr/bin/tsocks&quot; <br/> Example: <br/> &quot;. tsocks -on&quot; -- add the tsocks lib to LD_PRELOAD (don't forget the leading dot!) <br/> &quot;. tsocks -off&quot; -- remove the tsocks lib from LD_PRELOAD (don't forget the leading dot!)</dd> 
<dt><b>[-show|-sh]</b></dt> 
<dd>show the current value of the LD_PRELOAD variable</dd> 
<dt><b>&lt;without any argument&gt;</b></dt> 
<dd>create a new shell with LD_PRELOAD including <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8).</dd>
</dl> <h2>SEE ALSO</h2>
<p>tsocks.conf(5) <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8)</p> <h2>AUTHOR</h2>
<p>This script was created by Tamas SZERB &lt;toma@rulez.org&gt; for the debian package of tsocks. It (along with this manual page) have since been adapted into the main tsocks project and modified.</p>
