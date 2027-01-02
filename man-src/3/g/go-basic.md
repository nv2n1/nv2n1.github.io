---
title: "GO::Basic(3)"
name: "go-basic"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-basic/"
description: "GO::Basic"
---

<pre>  GO::Basic     - basic procedural interface to go-perl
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use GO::Basic;
  parse_obo(shift @ARGV);
  find_term(name=&gt;"cytosol");
  print $term-&gt;acc();                 # OO usage
  print acc();                        # procedural usage
  get_parent;
  print name();</code></pre>
