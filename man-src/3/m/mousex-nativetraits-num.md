---
title: "MouseX::NativeTraits::Num(3)"
name: "mousex-nativetraits-num"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits-num/"
description: "MouseX::NativeTraits::Num – Helper trait for Num attributes"
---

<p>MouseX::NativeTraits::Num – Helper trait for Num attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  package Real;
  use Mouse;
  has 'integer' =&gt; (
      traits    =&gt; ['Number'],
      is        =&gt; 'ro',
      isa       =&gt; 'Num',
      default   =&gt; 5,
      handles   =&gt; {
          set =&gt; 'set',
          add =&gt; 'add',
          sub =&gt; 'sub',
          mul =&gt; 'mul',
          div =&gt; 'div',
          mod =&gt; 'mod',
          abs =&gt; 'abs',
      },
  );
  my $real = Real-&gt;new();
  $real-&gt;add(5); # same as $real-&gt;integer($real-&gt;integer + 5);
  $real-&gt;sub(2); # same as $real-&gt;integer($real-&gt;integer - 2);</code></pre><h2>DESCRIPTION</h2>
<p>This provides a simple numeric attribute, which supports most of the basic math operations.</p> <h2>PROVIDED METHODS</h2>
<p>It is important to note that all those methods do in place modification of the value stored in the attribute. These methods are implemented within this package.</p>
<dl> 
<dt><b>add($value)</b></dt> 
<dd>Adds the current value of the attribute to $value.</dd> 
<dt><b>sub($value)</b></dt> 
<dd>Subtracts $value from the current value of the attribute.</dd> 
<dt><b>mul($value)</b></dt> 
<dd>Multiplies the current value of the attribute by $value.</dd> 
<dt><b>div($value)</b></dt> 
<dd>Divides the current value of the attribute by $value.</dd> 
<dt><b>mod($value)</b></dt> 
<dd>Returns the current value of the attribute modulo $value.</dd> 
<dt><b>abs</b></dt> 
<dd>Sets the current value of the attribute to its absolute value.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider_class</b></dt> 
 
<dt><b>helper_type</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>MouseX::NativeTraits</p>
