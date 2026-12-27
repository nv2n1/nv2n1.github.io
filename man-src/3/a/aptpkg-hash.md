---
title: "AptPkg::hash(3)"
name: "aptpkg-hash"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-hash/"
description: "AptPkg::hash – a helper class for implementing tied hashes"
---

<p>AptPkg::hash – a helper class for implementing tied hashes</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::hash;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::hash class provides hash-like access for objects which have an underlying XS implementation.</p>
<p>Such objects need to add AptPkg::hash to @ISA, provide get, set and exists methods, and an iterator class.</p> <h3>AptPkg::hash</h3>
<dl> 
<dt>new([<i>XS_OBJECT</i>])</dt> 
<dd>Create a object as a tied hash. The object is implemented as a hash reference blessed into the class, which in turn is tied to AptPkg::hash. <p>This means that both $obj-&gt;<b>method()</b> and $obj-&gt;{key} valid, the latter invoking get/set (through FETCH/STORE).</p> <p>The tie associates an array reference with the hash, which initially contains a reference to the hash, the XS object and an anon hash which may be used by subclasses to store state information.</p> <p>If no XS object is passed, one is created via new in the XS class. The name of that class is constructed from the class name, by lower-casing the last component and prefixing it with an underscore (eg. AptPkg::Config becomes AptPkg::_config).</p> <p>If the module contains a @KEYS array, then the private hash will be populated with those entries as keys (see the description below of the AptPkg::hash::method class).</p> </dd> 
<dt>_self, _xs, _priv</dt> 
<dd>Accessors which may be used in subclass methods to fetch the three array elements associated with the hash reference.</dd> 
<dt>keys(<i>ARGS</i>)</dt> 
<dd>In a scalar context, creates and returns a new iterator object (the class name with the suffix ::Iter appended). <p>The XS object, the private hash and any arguments are passed to the constructor.</p> <p>In an array context, the iterator is used to generate a list of keys which are then returned.</p> <p>The iterator class must implement a next method, which returns the current key and advances to the next.</p> </dd>
</dl> <h3>AptPkg::hash::method</h3>
<p>The AptPkg::hash::method class extends AptPkg::hash, providing a simple way to map a fixed set of keys (defined by the @KEYS array) into method calls on either the object, or the internal XS object.</p>
<p>Classes inheriting from AptPkg::hash::method should provide an iterator class which inherits from AptPkg::hash::method::iter.</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
