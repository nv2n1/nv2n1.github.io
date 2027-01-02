---
title: "s3d_init(3)"
name: "s3d_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_init/"
description: "s3d_init – initialize s3d library"
---

<p>s3d_init – initialize s3d library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_init(int *argc, char ***argv, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This will initialize the s3d-library and the connection to the Server. It will return 0 on success in server initialization. name specifies the your programs name.</p>
 <pre> int main(char argc, char **argv)
 {
         if (!s3d_init(&amp;argc, &amp;argv, &quot;Hello world&quot;))
         {
                 ...
                 s3d_quit();
         }
         return 0;
 }</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
