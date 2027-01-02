---
title: "Reply::Plugin::Hints(3)"
name: "reply-plugin-hints"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-hints/"
description: "Reply::Plugin::Hints – persists lexical hints across input lines"
---

<p>Reply::Plugin::Hints – persists lexical hints across input lines</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [Hints]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin persists the values of various compile time lexical hints between evaluated lines. This means, for instance, that entering a line like &quot;use strict&quot; at the Reply prompt will cause &quot;strict&quot; to be enabled for all future lines (at least until &quot;no strict&quot; is given).</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
