---
title: "MouseX::Getopt::Meta::Attribute::NoGetopt(3)"
name: "mousex-getopt-meta-attribute-nogetopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-getopt-meta-attribute-nogetopt/"
description: "MouseX::Getopt::Meta::Attribute::NoGetopt – This is a custom attribute metaclass which can be used to specify that a specific attribute should not be processed by \"MouseX::Getopt\"."
---

<h2>NAME MouseX::Getopt::Meta::Attribute::NoGetopt - Optional meta attribute for ignoring params</h2> <h2>SYNOPSIS</h2>
<pre><code>  package App;
  use Mouse;
  with 'MouseX::Getopt';
  has 'data' =&gt; (
      metaclass =&gt; 'NoGetopt',  # do not attempt to capture this param
      is        =&gt; 'ro',
      isa       =&gt; 'Str',
      default   =&gt; 'file.dat',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a custom attribute metaclass which can be used to specify that a specific attribute should <b>not</b> be processed by &quot;MouseX::Getopt&quot;. All you need to do is specify the &quot;NoGetopt&quot; metaclass.</p>

<pre>  has 'foo' =&gt; (metaclass =&gt; 'NoGetopt', ... );
</pre>
