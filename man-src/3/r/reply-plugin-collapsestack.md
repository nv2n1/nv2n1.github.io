---
title: "Reply::Plugin::CollapseStack(3)"
name: "reply-plugin-collapsestack"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-collapsestack/"
description: "Reply::Plugin::CollapseStack – display error stack traces only on demand"
---

<p>Reply::Plugin::CollapseStack – display error stack traces only on demand</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [CollapseStack]
  num_lines = 1</code></pre><h2>DESCRIPTION</h2>
<p>This plugin hides stack traces until you specifically request them with the &quot;#stack&quot; command.</p>
<p>The number of lines of stack to always show is configurable; specify the &quot;num_lines&quot; option.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
