---
title: "Reply::Plugin::Nopaste(3)"
name: "reply-plugin-nopaste"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-nopaste/"
description: "Reply::Plugin::Nopaste – command to nopaste a transcript of the current session"
---

<p>Reply::Plugin::Nopaste – command to nopaste a transcript of the current session</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [Nopaste]
  service = Gist</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a &quot;#nopaste&quot; command, which will use App::Nopaste to nopaste a transcript of the current Reply session. The &quot;service&quot; option can be used to choose an alternate service to use, rather than using the one that App::Nopaste chooses on its own. If arguments are passed to the &quot;#nopaste&quot; command, they will be used as the title of the paste.</p>
<p>Note that this plugin should be loaded early in your configuration file, in order to ensure that it sees all modifications to the result (due to plugins like [DataDump], etc).</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
