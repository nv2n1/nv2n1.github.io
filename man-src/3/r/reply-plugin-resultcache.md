---
title: "Reply::Plugin::ResultCache(3)"
name: "reply-plugin-resultcache"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-resultcache/"
description: "Reply::Plugin::ResultCache – retain previous results to be able to refer to them later"
---

<p>Reply::Plugin::ResultCache – retain previous results to be able to refer to them later</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [ResultCache]
  variable = r</code></pre><h2>DESCRIPTION</h2>
<p>This plugin caches the results of successful evaluations, and provides them in a lexical array (by default @res, although this can be changed via the &quot;variable&quot; option). This means that you can, for instance, access the value returned by the previous line with $res[-1]. It also modifies the output to include an indication of where the value is stored, for later reference.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
