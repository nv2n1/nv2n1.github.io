---
title: "netmdcli(1)"
name: "netmdcli"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netmdcli/"
description: "netmdcli – Command line interface for accessing NetMD Walkman"
---

<p>netmdcli – Command line interface for accessing NetMD Walkman</p> <h2>SYNOPSIS</h2>
<pre><code>netmdcli [options] &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>netmdcli</b> is a command line interface for accessing NetMD Walkman.</p> <h2>OPTIONS</h2>
<p>netmdcli accepts the following options (GNU style):</p>
<dl> 
<dt><b>-t</b></dt> 
<dd>Increase log level to NETMD_LOG_ALL.</dd>
</dl> <h2>COMMANDS</h2>
<p>netmdcli accepts the following commands:</p>
<dl> 
<dt><b>send</b></dt> 
<dd>Send track to a NetMD device.</dd> 
<dt><b>recv</b></dt> 
<dd>Receive tracks from a NetMD device.</dd> 
<dt><b>rename</b></dt> 
<dd>Rename tracks on a NetMD device.</dd> 
<dt><b>move</b></dt> 
<dd>Move tracks on a NetMD device.</dd> 
<dt><b>groupmove</b></dt> 
<dd>Move track groups on a NetMD device.</dd>
</dl>
<p>When invoked without any arguments, netmdcli outputs a short usage information.</p> <h2>SEE ALSO</h2>
<p><i>himdcli</i>(1), <i>qhimdtransfer</i>(1)</p> <h2>AUTHOR</h2>
<p>The linux-minidisc project - &lt;https://wiki.physik.fu-berlin.de/linux-minidisc&gt;.</p>
<p>This manual page was written by John Paul Adrian Glaubitz &lt;glaubitz@physik.fu-berlin.de&gt;.</p>
