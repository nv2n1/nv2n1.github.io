---
title: "limnoria(1)"
name: "limnoria"
section: "1"
letter: "l"
url: "/docs/linux/man/1-limnoria/"
description: "limnoria – A robust and user friendly Python IRC bot"
---

<p>limnoria – A robust and user friendly Python IRC bot</p> <h2>SYNOPSIS</h2>
<pre><code>limnoria [options] configFile</code></pre><h2>DESCRIPTION</h2>
<p><b>Limnoria</b> is a robust, user-friendly, and programmer-friendly Python IRC bot. It aims to be an adequate replacement for most existing IRC bots. It includes a very flexible and powerful ACL system for controlling access to commands, as well as more than 50 builtin plugins providing around 400 actual commands.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-P</b>, <b>--profile</b></dt> 
<dd>Enable profiling.</dd> 
<dt><b>-n</b><i> NICK</i><b>, --nick=</b><i>NICK</i></dt> 
<dd>Nick the bot should use.</dd> 
<dt><b>-u</b><i> USER</i><b>, --user=</b><i>USER</i></dt> 
<dd>Full username the bot should use.</dd> 
<dt><b>-i</b><i> IDENT</i><b>, --ident=</b><i>IDENT</i></dt> 
<dd>Ident the bot should use.</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>Determines whether the bot will daemonize. This is a no-op on non-POSIX systems.</dd> 
<dt><b>--allow-default-owner</b></dt> 
<dd>Determines whether the bot will allow its defaultCapabilities not to include &quot;-owner&quot;, thus giving all users the owner capability by default. This is dumb, hence we require a command-line option to enable it.</dd> 
<dt><b>--allow-root</b></dt> 
<dd>Determines whether the bot will be allowed to run as root. You do not want this. Do not do it. Even if you think you want it, you do not.</dd> 
<dt><b>--debug</b></dt> 
<dd>Determines whether some extra debugging stuff will be logged by this script.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-python/">python</a></i>(1), <i>limnoria-test</i>(1), <i>limnoria-botchk</i>(1), <i>limnoria-wizard</i>(1), <i>limnoria-adduser</i>(1), <i>limnoria-plugin-doc</i>(1), <i>limnoria-plugin-create</i>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by James McCoy &lt;vega dot james at gmail dot com&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the Limnoria license, a BSD-style license.</p>
