---
title: "limnoria-botchk(1)"
name: "limnoria-botchk"
section: "1"
letter: "l"
url: "/docs/linux/man/1-limnoria-botchk/"
description: "limnoria-botchk – A script to start Limnoria if it's not already running."
---

<p>limnoria-botchk – A script to start Limnoria if it's not already running.</p> <h2>SYNOPSIS</h2>
<pre><code>limnoria-botchk [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>limnoria-botchk</b> is a script that will start Limnoria if it detects that one is not currently running. This can be useful for scheduling <i>limnoria</i>(1) to run via <i><a href="/docs/linux/man/8-cron/">cron</a></i>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Use verbose output when running the script.</dd> 
<dt><b>--botdir=</b><i>BOTDIR</i></dt> 
<dd>Determines which directory the bot be started in.</dd> 
<dt><b>--pidfile=</b><i>PIDFILE</i></dt> 
<dd>Specifies the name of the pidfile to look for. This should be relative to the given botdir.</dd> 
<dt><b>--limnoria=</b><i>LIMNORIA</i></dt> 
<dd>Specifies the location of <i>limnoria</i>(1). If this is not given, it is assumed that <i>limnoria</i>(1) is in the user's $PATH.</dd> 
<dt><b>--conffile=</b><i>CONFFILE</i></dt> 
<dd>Specifies the path to the bot's configuration file. This will be used when (re)starting the bot.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-python/">python</a></i>(1), <i>limnoria</i>(1), <i>limnoria-test</i>(1), <i>limnoria-wizard</i>(1), <i>limnoria-adduser</i>(1), <i>limnoria-plugin-doc</i>(1), <i>limnoria-plugin-create</i>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by James McCoy &lt;vega dot james at gmail dot com&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the Limnoria license, a BSD-style license.</p>
