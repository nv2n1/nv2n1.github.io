---
title: "Reply::Plugin::AutoRefresh(3)"
name: "reply-plugin-autorefresh"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-autorefresh/"
description: "Reply::Plugin::AutoRefresh – automatically refreshes the external code you use"
---

<p>Reply::Plugin::AutoRefresh – automatically refreshes the external code you use</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [AutoRefresh]
  track_require = 1</code></pre><h2>DESCRIPTION</h2>
<p>This plugin automatically refreshes all loaded modules before every statement execution. It's useful if you are working on a module in a file and you want the changes to automatically be loaded in Reply.</p>
<p>It takes a single argument, &quot;track_require&quot;, which defaults to true. If this option is set, the &quot;track_require&quot; functionality from Class::Refresh will be enabled.</p>
<p>Note that to use the &quot;track_require&quot; functionality, this module must be loaded as early as possible (preferably first), so that other modules correctly see the global override.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
