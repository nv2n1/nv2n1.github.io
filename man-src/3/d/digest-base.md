---
title: "Digest::base(3)"
name: "digest-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-base/"
description: "Digest::base – Digest base class"
---

<p>Digest::base – Digest base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Digest::Foo;
  use base 'Digest::base';</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Digest::base&quot; class provide implementations of the methods &quot;addfile&quot; and &quot;add_bits&quot; in terms of &quot;add&quot;, and of the methods &quot;hexdigest&quot; and &quot;b64digest&quot; in terms of &quot;digest&quot;.</p>
<p>Digest implementations might want to inherit from this class to get this implementations of the alternative <i>add</i> and <i>digest</i> methods. A minimal subclass needs to implement the following methods by itself:</p>

<pre>    new
    clone
    add
    digest
</pre>
<p>The arguments and expected behaviour of these methods are described in Digest.</p> <h2>SEE ALSO</h2>
<p>Digest</p>
