---
title: "Reply::Plugin::DataDump(3)"
name: "reply-plugin-datadump"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-datadump/"
description: "Reply::Plugin::DataDump – format results using Data::Dump"
---

<p>Reply::Plugin::DataDump – format results using Data::Dump</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [DataDump]
  respect_stringification = 1</code></pre><h2>DESCRIPTION</h2>
<p>This plugin uses Data::Dump to format results. By default, if it reaches an object which has a stringification overload, it will dump that directly. To disable this behavior, set the &quot;respect_stringification&quot; option to a false value.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
