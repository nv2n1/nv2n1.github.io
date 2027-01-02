---
title: "s3d_link(3)"
name: "s3d_link"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_link/"
description: "s3d_link – link object to another one"
---

<p>s3d_link – link object to another one</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_link(int oid_from, int oid_to);</code></pre><h2>DESCRIPTION</h2>
<p>A linked object will move along with it's link parent. For example if you have a book on a table, you can link the book to the table so the book will &quot;keep on the table&quot; if you move the table around in space. It will also rotate with the table etc.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
