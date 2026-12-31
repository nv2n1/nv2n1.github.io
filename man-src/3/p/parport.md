---
title: "parport(3)"
name: "parport"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parport/"
description: "parport – representation of a parallel port"
---

<p>parport – representation of a parallel port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A parport structure represents a parallel port.</p> <h2>STRUCTURE MEMBERS</h2>
<p>The structure has the following members:</p>
 <pre>struct parport {
  /* An artibrary name for the port. */
  const char *name;
  /* The base address of the port, if that has any meaning, or zero. */
  unsigned long base_addr;
  /* The ECR address of the port, if that has any meaning, or zero. */
  unsigned long hibase_addr;
  /* The filename associated with this port,
   * if that has any meaning, or NULL. */
  const char *filename;
};</pre> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
