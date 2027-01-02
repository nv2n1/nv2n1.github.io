---
title: "bup-daemon(1)"
name: "bup-daemon"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-daemon/"
description: "bup-daemon – listens for connections and runs bup server"
---

<p>bup-daemon – listens for connections and runs bup server</p> <h2>SYNOPSIS</h2>
<pre><code>bup daemon [-l address] [-p port]</code></pre><h2>DESCRIPTION</h2>
<p>bup daemon is a simple bup server which listens on a socket and forks connections to bup mux server children.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l, --listen=<i>address</i></dt> 
<dd>the address or hostname to listen on</dd> 
<dt>-p, --port=<i>port</i></dt> 
<dd>the port to listen on</dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Brandon Low <a href="mailto:lostlogic@lostlogicx.com">lostlogic@lostlogicx.com</a>.</p>
