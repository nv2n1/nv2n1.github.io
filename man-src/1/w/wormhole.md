---
title: "wormhole(1)"
name: "wormhole"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wormhole/"
description: "wormhole – Securely and simply transfer data between computers"
---

<p>wormhole – Securely and simply transfer data between computers</p> <h2>SYNOPSIS</h2>
<pre><code>wormhole [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Create a Magic Wormhole and communicate through it.</dd> 
 
<dd>Wormholes are created by speaking the same magic CODE in two different places at the same time. Wormholes are secure against anyone who doesn't use the same code.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--relay-url</b> URL</dt> 
<dd>rendezvous relay to use</dd> 
<dt><b>--transit-helper</b> tcp:HOST:PORT</dt> 
<dd>transit relay to use</dd> 
<dt><b>--dump-timing</b> FILE.json</dt> 
<dd>(debug) write timing data to file</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt>receive</dt> 
<dd>Receive a text message, file, or directory...</dd> 
<dt>send</dt> 
<dd>Send a text message, file, or directory</dd>
</dl>
