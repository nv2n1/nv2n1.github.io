---
title: "bup-server(1)"
name: "bup-server"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-server/"
description: "bup-server – the server side of the bup client-server relationship"
---

<p>bup-server – the server side of the bup client-server relationship</p> <h2>SYNOPSIS</h2>
<pre><code>bup server</code></pre><h2>DESCRIPTION</h2>
<p>bup server is the server side of a remote bup session. If you use bup-split(1) or bup-save(1) with the -r option, they will ssh to the remote server and run bup server to receive the transmitted objects.</p>
<p>There is normally no reason to run bup server yourself.</p> <h2>MODES</h2>
<dl> 
<dt>smart</dt> 
<dd>In this mode, the server checks each incoming object against the idx files in its repository. If any object already exists, it tells the client about the idx file it was found in, allowing the client to download that idx and avoid sending duplicate data. This is bup-server’s default mode.</dd> 
<dt>dumb</dt> 
<dd>In this mode, the server will not check its local index before writing an object. To avoid writing duplicate objects, the server will tell the client to download all of its .idx files at the start of the session. This mode is useful on low powered server hardware (ie router/slow NAS).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$BUP_DIR/bup-dumb-server</dt> 
<dd>Activate dumb server mode, as discussed above. This file is not created by default in new repositories.</dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-save(1), bup-split(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
