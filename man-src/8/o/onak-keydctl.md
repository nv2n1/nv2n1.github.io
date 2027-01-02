---
title: "onak-keydctl(8)"
name: "onak-keydctl"
section: "8"
letter: "o"
url: "/docs/linux/man/8-onak-keydctl/"
description: "onak-keydctl – control an onak keyd instance"
---

<p>onak-keydctl – control an onak keyd instance</p> <h2>SYNOPSIS</h2>
<pre><code>onak-keydctl [ options ] command</code></pre><h2>DESCRIPTION</h2>
<p>keydctl is a command line client for interacting with a backend onak-keyd daemon. It's intended to perform functions that are specifically related to onak-keyd rather than being generic keyserver functions. See <b>onak(1)</b> for details about how to perform key related operations.</p> <h3>Options</h3>
<dl> 
<dt><b>-c </b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> as the config file instead of the default.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help text.</dd>
</dl> <h3>Commands</h3>
<dl> 
<dt><b>check</b></dt> 
<dd>Query if onak-keyd is running and accepting commands. Returns 0 if it is, 1 otherwise. Outputs nothing to stdout/stderr.</dd> 
<dt><b>quit</b></dt> 
<dd>Request that onak-keyd exits cleanly</dd> 
<dt><b>status</b></dt> 
<dd>Display the status of a running onak-keyd. Currently the protocol version in use, when onak-keyd was started, the number of client connections seen and a breakdown of the commands seen.</dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/onak.ini</i>	default configuration file</pre> <h2>NOTES</h2>
<p>This man page could probably do with some more details.</p> <h2>SEE ALSO</h2>
<p><b>onak</b>(1) <b>onak-keyd</b>(8)</p> <h2>AUTHOR</h2>
<p>onak was written by Jonathan McDowell &lt;noodles@earth.li&gt;. It can be found at https://www.earth.li/projectpurple/progs/onak.html</p>
