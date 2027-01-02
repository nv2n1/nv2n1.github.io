---
title: "Reply::Plugin::ReadLine(3)"
name: "reply-plugin-readline"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-readline/"
description: "Reply::Plugin::ReadLine – use Term::ReadLine for user input"
---

<p>Reply::Plugin::ReadLine – use Term::ReadLine for user input</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [ReadLine]
  history_file = .hist
  history_length = 100</code></pre><h2>DESCRIPTION</h2>
<p>This plugin uses Term::ReadLine to read lines from the user. This enables useful features such as line editing and command history. The history will be persisted between runs, by default in &quot;.reply_history&quot; in your application data directory, although this is changeable with the &quot;history_file&quot; option. To limit the number of lines written to this file, you can use the &quot;history_length&quot; option. Setting a &quot;history_length&quot; of 0 will disable writing history to a file entirely.</p>
<p>NOTE: you probably want to install a reasonable Term::ReadLine backend in order for this plugin to be very useful. Term::ReadLine::Gnu is highly recommended if possible.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
