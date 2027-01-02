---
title: "nsctl(8)"
name: "nsctl"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nsctl/"
description: "nsctl – manage running l2tpns instance"
---

<p>nsctl – manage running l2tpns instance</p> <h2>SYNOPSIS</h2>
<pre><code>nsctl [-d] [-h host[:port]] [-t timeout] command [arg ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>nsctl</b> sends commands to a running <b>l2tpns</b> process. It provides both for the loading or unloading of plugins and also the management of sessions via functions provided by those plugins.</p> <h2>OPTIONS</h2>
<p><b>-d</b> Enable debugging output</p>
<p><b>-h </b><b><i>host</i></b><b>[:</b><b><i>port</i></b><b>]</b> The host running <b>l2tpns</b> that should receive the message. By default the message is sent to UDP port 1702 on <b>localhost</b></p>
<p><b>-t </b><b><i>timeout</i></b><b></b> Timeout in seconds to wait for a response from the server</p> <h2>COMMANDS</h2>
<p>The first argument specifies the command to send to <b>l2tpns.</b> The following commands are as defined:</p>
<dl> 
<dt><b>load_plugin </b><i>plugin</i></dt> 
<dd>Load the named <i>plugin</i></dd> 
<dt><b>unload_plugin </b><i>plugin</i></dt> 
<dd>Unload the named <i>plugin</i></dd> 
<dt><b>help</b></dt> 
<dd>Each loaded plugin is queried for what commands it supports and the synopsis for each is output</dd>
</dl>
<p>Any other value of <i>command</i> (and <i>args</i> if any) are sent to <b>l2tpns</b> as-is, to be passed to each plugin which registers a <b>plugin_control</b> function in turn (in which it may be acted upon).</p> <h2>SEE ALSO</h2>
<p><b>l2tpns</b>(8)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Jonathan McDowell <a href="mailto:noodles@the.earth.li">noodles@the.earth.li</a>, for the Debian GNU/Linux system (but may be used by others).</p>
