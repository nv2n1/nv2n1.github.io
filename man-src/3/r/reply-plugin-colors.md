---
title: "Reply::Plugin::Colors(3)"
name: "reply-plugin-colors"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin-colors/"
description: "Reply::Plugin::Colors – colorize output"
---

<p>Reply::Plugin::Colors – colorize output</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  ; .replyrc
  [Colors]
  error   = bright red
  warning = bright yellow
  result  = bright green</code></pre><h2>DESCRIPTION</h2>
<p>This plugin adds coloring to the results when they are printed to the screen. By default, errors are &quot;red&quot;, warnings are &quot;yellow&quot;, and normal results are &quot;green&quot;, although this can be overridden through configuration as shown in the synopsis. Term::ANSIColor is used to generate the colors, so any value that is accepted by that module is a valid value for the &quot;error&quot;, &quot;warning&quot;, and &quot;result&quot; options.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
