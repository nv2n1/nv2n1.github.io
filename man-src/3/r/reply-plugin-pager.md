---
title: "Reply::Plugin::Pager(3)"
name: "reply-plugin-pager"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-pager/"
description: "Reply::Plugin::Pager – command to automatically open long results in a pager"
---

<p>Reply::Plugin::Pager – command to automatically open long results in a pager</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [Pager]
  pager = less</code></pre><h2>DESCRIPTION</h2>
<p>This plugin notices when too much output is going to be displayed as the result of an expression, and automatically loads the result into a pager instead.</p>
<p>The &quot;pager&quot; option can be specified to provide a different pager to use, otherwise it will use the value of $ENV{PAGER}.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
