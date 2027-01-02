---
title: "MouseX::NativeTraits::CodeRef(3)"
name: "mousex-nativetraits-coderef"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits-coderef/"
description: "MouseX::NativeTraits::CodeRef – Helper trait for CodeRef attributes"
---

<p>MouseX::NativeTraits::CodeRef – Helper trait for CodeRef attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Mouse;
  has 'callback' =&gt; (
      traits    =&gt; ['Code'],
      is        =&gt; 'ro',
      isa       =&gt; 'CodeRef',
      default   =&gt; sub { sub { print "called" } },
      handles   =&gt; {
          call =&gt; 'execute',
      },
  );
  my $foo = Foo-&gt;new;
  $foo-&gt;call; # prints "called"</code></pre><h2>DESCRIPTION</h2>
<p>This provides operations on coderef attributes.</p> <h2>PROVIDED METHODS</h2>
<dl> 
<dt><b>execute(@args)</b></dt> 
<dd>Calls the coderef with the given args.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider_class</b></dt> 
 
<dt><b>helper_type</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>MouseX::NativeTraits</p>
