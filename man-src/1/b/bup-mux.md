---
title: "bup-mux(1)"
name: "bup-mux"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-mux/"
description: "bup-mux – multiplexes data and error streams over a connection"
---

<p>bup-mux – multiplexes data and error streams over a connection</p> <h2>SYNOPSIS</h2>
<pre><code>bup mux &lt;command&gt; [options...]</code></pre><h2>DESCRIPTION</h2>
<p>bup mux is used in the bup client-server protocol to send both data and debugging/error output over the single connection stream.</p>
<p>bup mux bup server might be used in an inetd server setup.</p> <h2>OPTIONS</h2>
<dl> 
<dt>command</dt> 
<dd>the command to run</dd> 
<dt>options</dt> 
<dd>options for the command</dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Brandon Low <a href="mailto:lostlogic@lostlogicx.com">lostlogic@lostlogicx.com</a>.</p>
