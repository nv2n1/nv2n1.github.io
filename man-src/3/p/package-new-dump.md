---
title: "Package::New::Dump(3)"
name: "package-new-dump"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-new-dump/"
description: "Package::New::Dump – Simple base package from which to inherit"
---

<p>Package::New::Dump – Simple base package from which to inherit</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Package;
  use base qw{Package::New::Dump}; #provides new, initialize and dump</code></pre><h2>DESCRIPTION</h2>
<p>The Package::New::Dump object provides a consistent object constructor for objects.</p> <h2>RECOMMENDATIONS</h2>
<p>I recommend using this package only during development and reverting back to Package::New when in full production</p>  <h2>CONSTRUCTOR</h2>
<p>See Package::New</p> <h2>METHODS</h2> <h3>dump</h3>
<p>Returns the object serialized by Data::Dumper</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
