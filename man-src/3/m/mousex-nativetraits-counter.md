---
title: "MouseX::NativeTraits::Counter(3)"
name: "mousex-nativetraits-counter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits-counter/"
description: "MouseX::NativeTraits::Counter – Helper trait for counter attributes"
---

<p>MouseX::NativeTraits::Counter – Helper trait for counter attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyHomePage;
  use Mouse;
  has 'counter' =&gt; (
      traits    =&gt; ['Counter'],
      is        =&gt; 'ro',
      isa       =&gt; 'Num',
      default   =&gt; 0,
      handles   =&gt; {
          inc_counter   =&gt; 'inc',
          dec_counter   =&gt; 'dec',
          reset_counter =&gt; 'reset',
      },
  );
  my $page = MyHomePage-&gt;new();
  $page-&gt;inc_counter; # same as $page-&gt;counter( $page-&gt;counter + 1 );
  $page-&gt;dec_counter; # same as $page-&gt;counter( $page-&gt;counter - 1 );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple counter attribute, which can be incremented and decremented.</p>
<p>If your attribute definition does not include any of <i>is</i>, <i>isa</i>, <i>default</i> or <i>handles</i> but does use the &quot;Counter&quot; trait, then this module applies defaults as in the &quot;SYNOPSIS&quot; above. This allows for a very basic counter definition:</p>

<pre>  has 'foo' =&gt; (traits =&gt; ['Counter']);
  $obj-&gt;inc_foo;
</pre> <h2>PROVIDED METHODS</h2>
<p>These methods are implemented in MouseX::NativeTraits::MethodProvider::Counter. It is important to note that all those methods do in place modification of the value stored in the attribute.</p>
<dl> 
<dt><b>set($value)</b></dt> 
<dd>Set the counter to the specified value.</dd> 
<dt><b>inc</b></dt> 
<dd>Increments the value stored in this slot by 1. Providing an argument will cause the counter to be increased by specified amount.</dd> 
<dt><b>dec</b></dt> 
<dd>Decrements the value stored in this slot by 1. Providing an argument will cause the counter to be increased by specified amount.</dd> 
<dt><b>reset</b></dt> 
<dd>Resets the value stored in this slot to it's default value.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider_class</b></dt> 
 
<dt><b>helper_type</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>MouseX::NativeTraits</p>
