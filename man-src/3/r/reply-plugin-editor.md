---
title: "Reply::Plugin::Editor(3)"
name: "reply-plugin-editor"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-editor/"
description: "Reply::Plugin::Editor – command to edit the current line in a text editor"
---

<p>Reply::Plugin::Editor – command to edit the current line in a text editor</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [Editor]
  editor = emacs</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides the &quot;#e&quot; command. It will launch your editor, and allow you to edit bits of code in your editor, which will then be evaluated all at once. The text you entered will be saved, and restored the next time you enter the command. Alternatively, you can pass a filename to the &quot;#e&quot; command, and the contents of that file will be preloaded instead.</p>
<p>The &quot;editor&quot; option can be specified to provide a different editor to use, otherwise it will use the value of $ENV{VISUAL} or $ENV{EDITOR}.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
