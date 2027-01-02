---
title: "powerline-daemon(1)"
name: "powerline-daemon"
section: "1"
letter: "p"
url: "/docs/linux/man/1-powerline-daemon/"
description: "powerline-daemon – Daemon that improves powerline performance."
---

<p>powerline-daemon – Daemon that improves powerline performance.</p> <h2>SYNOPSIS</h2>
<pre><code>powerline-daemon [--quiet] [--socket=S] [--kill] [--foreground]
                 [--replace]</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Without other options: do not complain about already running powerline-daemon instance. Will still exit with 1. With <b>--kill</b> and <b>--replace</b>: do not show any messages. With <b>--foreground</b>: ignored. Does not silence exceptions in any case.</dd> 
<dt><b>--socket</b>, <b>-s</b> <i>S</i></dt> 
<dd>Specify socket which will be used for connecting to daemon.</dd> 
<dt><b>--kill</b>, <b>-k</b></dt> 
<dd>Kill an already running instance.</dd> 
<dt><b>--foreground</b>, <b>-f</b></dt> 
<dd>Run in the foreground (don’t daemonize).</dd> 
<dt><b>--replace</b>, <b>-r</b></dt> 
<dd>Replace an already running instance.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl><h2>AUTHOR</h2>
<p>Written by Kim Silkebækken, Nikolay Pavlov, Kovid Goyal and contributors. The glyphs in the font patcher are created by Fabrizio Schiavi.</p> <h2>REPORTING BUGS</h2>
<p>Report powerline-daemon bugs to &lt;https://github.com/powerline/powerline/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b>powerline(1)</b></p>
