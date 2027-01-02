---
title: "s3d_set_callback(3)"
name: "s3d_set_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_set_callback/"
description: "s3d_set_callback – sets a callback"
---

<p>s3d_set_callback – sets a callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
void s3d_set_callback(uint8_t event, s3d_cb func);</code></pre><h2>DESCRIPTION</h2>
<p>Sets a callback for a certain event. this is very useful for event-oriented applications. event callbacks will not interrupt each other or the mainloop.</p>

<p><br/>
<b>Warning</b>
</p><p>Defining callbacks will only work after calling s3d_init()</p>
  <pre> #include &lt;inttypes.h&gt;
 void obj_click(struct s3d_evt event)
 {
         printf(&quot;object id %&quot;PRIu32&quot; got clicked&quot;, *((uint32_t *)event-&gt;buf));
 }
 ...
 s3d_set_callback(S3D_EVENT_NEW_OBJECT, obj_click);
 // this will tell you when a object got clicked</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
