---
title: "debconf(7)"
name: "debconf"
section: "7"
letter: "d"
url: "/docs/linux/man/7-debconf/"
description: "debconf – run a debconf-using program"
---

<p>debconf – run a debconf-using program</p> <h2>SYNOPSIS</h2>
<pre><code> debconf [options] command [args]</code></pre><h2>DESCRIPTION</h2>
<p>Debconf is a configuration system for Debian packages. For a debconf overview and documentation for sysadmins, see <b><a href="/docs/linux/man/7-debconf/">debconf</a></b>(7).</p>
<p>The <b>debconf</b> program runs a program under debconf's control, setting it up to talk with debconf on stdio. The program's output is expected to be debconf protocol commands, and it is expected to read result codes on stdin. See <b><a href="/docs/linux/man/7-debconf-devel/">debconf-devel</a></b>(7) for details about the debconf protocol.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b><i>package</i>, <b>--owner=</b><i>package</i></dt> 
<dd>Tell debconf what package the command it is running is a part of. This is necessary to get ownership of registered questions right, and to support unregister and purge commands properly.</dd> 
<dt><b>-f</b><i>type</i>, <b>--frontend=</b><i>type</i></dt> 
<dd>Select the frontend to use.</dd> 
<dt><b>-p</b><i>value</i>, <b>--priority=</b><i>value</i></dt> 
<dd>Specify the minimum priority of question that will be displayed.</dd> 
<dt><b>-s</b>, <b>--showold</b></dt> 
<dd>Redisplay old, already seen questions.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To debug a shell script that uses debconf, you might use:</p>

<pre> DEBCONF_DEBUG=developer debconf my-shell-prog
</pre>
<p>Or, you might use this:</p>

<pre> debconf --frontend=readline sh -x my-shell-prog
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debconf-devel/">debconf-devel</a></b>(7), <b><a href="/docs/linux/man/7-debconf/">debconf</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p> <h2>HISTORY</h2>
<p>This manpage was &quot;borrowed&quot; from debconf.</p>
