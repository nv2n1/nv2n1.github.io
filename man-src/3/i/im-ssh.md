---
title: "IM::Ssh(3)"
name: "im-ssh"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-ssh/"
description: "IM::Ssh – SSH handler"
---

<p>IM::Ssh – SSH handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Ssh;
 if ($remote = ssh_proxy($server, $remote, $local, $host)) {
     # connection succeeded
 } else {
     # connection failed
 }</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Ssh</i> module handles SSH.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
