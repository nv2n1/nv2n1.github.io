---
title: "MouseX::NativeTraits::HashRef(3)"
name: "mousex-nativetraits-hashref"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits-hashref/"
description: "MouseX::NativeTraits::HashRef – Helper trait for HashRef attributes"
---

<p>MouseX::NativeTraits::HashRef – Helper trait for HashRef attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  package Stuff;
  use Mouse;
  has 'options' =&gt; (
      traits    =&gt; ['Hash'],
      is        =&gt; 'ro',
      isa       =&gt; 'HashRef[Str]',
      default   =&gt; sub { {} },
      handles   =&gt; {
          set_option     =&gt; 'set',
          get_option     =&gt; 'get',
          has_no_options =&gt; 'is_empty',
          num_options    =&gt; 'count',
          delete_option  =&gt; 'delete',
          pairs          =&gt; 'kv',
      },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Hash attribute which provides a number of hash-like operations.</p> <h2>PROVIDED METHODS</h2>
<p>These methods are implemented in MouseX::NativeTraits::MethodProvider::HashRef.</p>
<dl> 
<dt><b>get($key, </b><b>$key2</b><b>, </b><b>$key3</b><b>...)</b></dt> 
<dd>Returns values from the hash. <p>In list context return a list of values in the hash for the given keys. In scalar context returns the value for the last key specified.</p> </dd> 
<dt><b>set($key =&gt; </b><b>$value</b><b>, </b><b>$key2</b><b> =&gt; </b><b>$value2</b><b>...)</b></dt> 
<dd>Sets the elements in the hash to the given values.</dd> 
<dt><b>delete($key, </b><b>$key2</b><b>, </b><b>$key3</b><b>...)</b></dt> 
<dd>Removes the elements with the given keys.</dd> 
<dt><b>exists($key)</b></dt> 
<dd>Returns true if the given key is present in the hash.</dd> 
<dt><b>defined($key)</b></dt> 
<dd>Returns true if the value of a given key is defined.</dd> 
<dt><b>keys</b></dt> 
<dd>Returns the list of keys in the hash.</dd> 
<dt><b>sorted_keys</b></dt> 
<dd>Returns the list of sorted keys in the hash.</dd> 
<dt><b>values</b></dt> 
<dd>Returns the list of values in the hash.</dd> 
<dt><b>kv</b></dt> 
<dd>Returns the key/value pairs in the hash as an array of array references.  <pre>  for my $pair ( $object-&gt;options-&gt;pairs ) {
      print &quot;$pair-&gt;[0] = $pair-&gt;[1]\n&quot;;
  }
    </pre> </dd> 
<dt><b>elements</b></dt> 
<dd>Returns the key/value pairs in the hash as a flattened list.</dd> 
<dt><b>clear</b></dt> 
<dd>Resets the hash to an empty value, like &quot;%hash = ()&quot;.</dd> 
<dt><b>count</b></dt> 
<dd>Returns the number of elements in the hash. Also useful for not empty: &quot;has_options =&gt; 'count'&quot;.</dd> 
<dt><b>is_empty</b></dt> 
<dd>If the hash is populated, returns false. Otherwise, returns true.</dd> 
<dt><b>accessor</b></dt> 
<dd>If passed one argument, returns the value of the specified key. If passed two arguments, sets the value of the specified key.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider_class</b></dt> 
 
<dt><b>helper_type</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>MouseX::NativeTraits</p>
