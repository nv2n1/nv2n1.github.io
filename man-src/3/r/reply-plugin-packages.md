---
title: "Reply::Plugin::Packages(3)"
name: "reply-plugin-packages"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-packages/"
description: "Reply::Plugin::Packages – persist the current package between lines"
---

<p>Reply::Plugin::Packages – persist the current package between lines</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [Packages]
  default_package = My::Scratchpad</code></pre><h2>DESCRIPTION</h2>
<p>This plugin persists the state of the current package between lines. This allows lines such as &quot;package Foo;&quot; in the Reply shell to do what you'd expect. The &quot;default_package&quot; configuration option can also be used to set the initial package to use when Reply starts up.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
