---
title: "MouseX::Getopt::Meta::Attribute::Trait::NoGetopt(3)"
name: "mousex-getopt-meta-attribute-trait-nogetopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-getopt-meta-attribute-trait-nogetopt/"
description: "MouseX::Getopt::Meta::Attribute::Trait::NoGetopt – This is a custom attribute metaclass trait which can be used to specify that a specific attribute should not be processed by \"MouseX::Getopt\"."
---

<h2>NAME MouseX::Getopt::Meta::Attribute::Trait::NoGetopt - Optional meta attribute trait for ignoring params</h2> <h2>SYNOPSIS</h2>
<pre><code>  package App;
  use Mouse;
  with 'MouseX::Getopt';
  has 'data' =&gt; (
      traits  =&gt; [ 'NoGetopt' ],  # do not attempt to capture this param
      is      =&gt; 'ro',
      isa     =&gt; 'Str',
      default =&gt; 'file.dat',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a custom attribute metaclass trait which can be used to specify that a specific attribute should <b>not</b> be processed by &quot;MouseX::Getopt&quot;. All you need to do is specify the &quot;NoGetopt&quot; metaclass trait.</p>

<pre>  has 'foo' =&gt; (traits =&gt; [ 'NoGetopt', ... ], ... );
</pre>
