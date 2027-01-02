---
title: "MouseX::NativeTraits::Bool(3)"
name: "mousex-nativetraits-bool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits-bool/"
description: "MouseX::NativeTraits::Bool – Helper trait for Bool attributes"
---

<p>MouseX::NativeTraits::Bool – Helper trait for Bool attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  package Room;
  use Mouse;
  has 'is_lit' =&gt; (
      traits    =&gt; ['Bool'],
      is        =&gt; 'rw',
      isa       =&gt; 'Bool',
      default   =&gt; 0,
      handles   =&gt; {
          illuminate  =&gt; 'set',
          darken      =&gt; 'unset',
          flip_switch =&gt; 'toggle',
          is_dark     =&gt; 'not',
      },
  );
  my $room = Room-&gt;new();
  $room-&gt;illuminate;     # same as $room-&gt;is_lit(1);
  $room-&gt;darken;         # same as $room-&gt;is_lit(0);
  $room-&gt;flip_switch;    # same as $room-&gt;is_lit(not $room-&gt;is_lit);
  return $room-&gt;is_dark; # same as !$room-&gt;is_lit</code></pre><h2>DESCRIPTION</h2>
<p>This provides a simple boolean attribute, which supports most of the basic math operations.</p> <h2>PROVIDED METHODS</h2>
<p>These methods are implemented in MouseX::NativeTraits::MethodProvider::Bool. It is important to note that all those methods do in place modification of the value stored in the attribute.</p>
<dl> 
<dt><b>set</b></dt> 
<dd>Sets the value to true.</dd> 
<dt><b>unset</b></dt> 
<dd>Set the value to false.</dd> 
<dt><b>toggle</b></dt> 
<dd>Toggles the value. If it's true, set to false, and vice versa.</dd> 
<dt><b>not</b></dt> 
<dd>Equivalent of 'not $value'.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider_class</b></dt> 
 
<dt><b>helper_type</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>MouseX::NativeTraits.</p>
