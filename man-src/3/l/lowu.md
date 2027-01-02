---
title: "Lowu(3)"
name: "lowu"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowu/"
description: "Lowu – Shortcut for importing all of List::Objects::WithUtils"
---

<p>Lowu – Shortcut for importing all of List::Objects::WithUtils</p> <h2>SYNOPSIS</h2>
<pre><code>  # Same as:
  #  use List::Objects::WithUtils ':all';
  use Lowu;</code></pre><h2>DESCRIPTION</h2>
<p>A short-to-type way to get all of List::Objects::WithUtils, including autoboxing.</p>
<p>If you like, you can specify params as if calling &quot;use List::Objects::WithUtils&quot;:</p>

<pre>  # Get array() and immarray() only:
  use Lowu 'array', 'immarray';
</pre> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
