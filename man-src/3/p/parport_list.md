---
title: "parport_list(3)"
name: "parport_list"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parport_list/"
description: "parport_list – a collection of parallel ports"
---

<p>parport_list – a collection of parallel ports</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A parport_list structure is just a vector of parport structures.</p> <h2>STRUCTURE MEMBERS</h2>
<p>The structure has the following members:</p>
 <pre>struct parport_list {
  /* Number of elements in the vector. */
  int portc;
  /* The ports. */
  struct parport **portv;
};</pre> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
