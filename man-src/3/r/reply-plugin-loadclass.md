---
title: "Reply::Plugin::LoadClass(3)"
name: "reply-plugin-loadclass"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-loadclass/"
description: "Reply::Plugin::LoadClass – attempts to load classes implicitly if possible"
---

<p>Reply::Plugin::LoadClass – attempts to load classes implicitly if possible</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [LoadClass]</code></pre><h2>DESCRIPTION</h2>
<p>If executing a line of code fails due to a method not being defined on a package, this plugin will load the corresponding module and then try executing the line again. This simplifies common cases like running &quot;DateTime-&gt;now&quot; at the prompt before loading DateTime - this plugin will cause DateTime to be loaded implicitly.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
