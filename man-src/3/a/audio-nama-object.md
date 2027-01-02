---
title: "Audio::Nama::Object(3)"
name: "audio-nama-object"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-nama-object/"
description: "Audio::Nama::Object – Class builder"
---

<p>Audio::Nama::Object – Class builder</p> <h2>SYNOPSIS</h2>
<pre><code>  # Define a class
  package Foo;
  
  use Audio::Nama::Object qw{ bux baz };
  
  1;
  
  
  # Use the class
  my $object = Foo-&gt;new( bux =&gt; 1 );
  $object-&gt;set( bux =&gt; 2);
  
  print "bux is " . $object-&gt;bux . "\n";
  # Define a subclass (automatically inherits parent attributes)
  package Bar;
  our @ISA = 'Foo';
  my $lonely_bar = Bar-&gt;new();
  
  $lonely_bar-&gt;set(bux =&gt; 3);</code></pre>
