---
title: "bup-init(1)"
name: "bup-init"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-init/"
description: "bup-init – initialize a bup repository"
---

<p>bup-init – initialize a bup repository</p> <h2>SYNOPSIS</h2>
<pre><code>[BUP_DIR=localpath] bup init [-r host:path]</code></pre><h2>DESCRIPTION</h2>
<p>bup init initializes your local bup repository. By default, BUP_DIR is ~/.bup.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-r, --remote=<i>host</i>:<i>path</i></dt> 
<dd>Initialize not only the local repository, but also the remote repository given by the <i>host</i> and <i>path</i>. This is not necessary if you intend to back up to the default location on the server (ie. a blank <i>path</i>). The connection to the remote server is made with SSH. If you’d like to specify which port, user or private key to use for the SSH connection, we recommend you use the ~/.ssh/config file.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>bup init
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-fsck(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
