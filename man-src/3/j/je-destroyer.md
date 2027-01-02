---
title: "JE::Destroyer(3)"
name: "je-destroyer"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-destroyer/"
description: "JE::Destroyer – Experimental destructor for JE"
---

<p>JE::Destroyer – Experimental destructor for JE</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE::Destroyer; # must come first
  use JE;
  $j = new JE;
  # ... do stuff ...
  JE::Destroyer::destroy($j); # break circular refs
  undef $j;</code></pre><h2>DESCRIPTION</h2>
<p>This is an <i>experimental</i> module that provides a way to destroy JE objects without leaking memory.</p>
<p>Details of its interface are subject to change drastically between releases.</p>
<p>See the &quot;SYNOPSIS&quot; above for usage.</p> <h2>SEE ALSO</h2>
<p>JE</p>
