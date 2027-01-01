---
title: "IM::Pop(3)"
name: "im-pop"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-pop/"
description: "IM::Pop – POP handler"
---

<p>IM::Pop – POP handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Pop;
 $msgs = pop_get_msg($src, $dst, $mode, $noscan);
 ($auth, $user, $host) = pop_spec($src)</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Pop</i> module handles Pop.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
