---
title: "mumble-server-user-wrapper(1)"
name: "mumble-server-user-wrapper"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mumble-server-user-wrapper/"
description: "mumble-server-user-wrapper – User wrapper for mumble-server."
---

<p>mumble-server-user-wrapper – User wrapper for mumble-server.</p> <h2>SYNOPSIS</h2>
<pre><code>mumble-server-user-wrapper [options]</code></pre><h2>DESCRIPTION</h2>
<p>mumble-server is the server component of Mumble, a low-latency, high quality VoIP application. mumble-server-wrapper is a wrapper script to make it easier for normal users to set up their own, private Mumble server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> &quot;directory&quot;</i></dt> 
<dd>Set directory to use. By default, the wrapper script uses $HOME/murmur</dd> 
<dt><b>-s</b></dt> 
<dd>Check if mumble-server process is running.</dd> 
<dt><b>-k</b></dt> 
<dd>Terminate running mumble-server process.</dd> 
<dt><b>-i</b></dt> 
<dd>Initialize only, do not start the server.</dd> 
<dt><b>-p</b><i> &quot;password&quot;</i></dt> 
<dd>Specify password for the SuperUser account and exit. SuperUser is the mumble equivalent of root, a special user which bypasses all access restrictions.</dd>
</dl> <h2>NOTES</h2>
<p>To create your own private server, you first want to run</p>
<dl> 
 
<dd>mumble-server-user-wrapper -i</dd>
</dl>
<p>Then edit ~/murmur/murmur.ini to set the various configuration settings. The most important is probably the port; unless you're the only mumble-server process running on this server, you'll need to change it.</p>
<p>When you're happy with your settings, you need to set the password for SuperUser, which is your administrator account.</p>
<dl> 
 
<dd>mumble-server-user-wrapper -p <i>&lt;password&gt;</i></dd>
</dl>
<p>Once this is done, simply run</p>
<dl> 
 
<dd>mumble-server-user-wrapper</dd>
</dl>
<p>to start the server.</p> <h2>SEE ALSO</h2>
<p><b>mumble-server</b>(1).</p> <h2>AUTHORS</h2>
<p>mumble and mumble-server were written by The Mumble Developers.</p>
