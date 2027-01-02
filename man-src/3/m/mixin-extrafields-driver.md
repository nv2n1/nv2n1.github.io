---
title: "Mixin::ExtraFields::Driver(3)"
name: "mixin-extrafields-driver"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mixin-extrafields-driver/"
description: "Mixin::ExtraFields::Driver – a backend for extra field storage"
---

<p>Mixin::ExtraFields::Driver – a backend for extra field storage</p> <h2>VERSION</h2>
<p>version 0.140003</p> <h2>SYNOPSIS</h2>
<p>This is really not something you'd use on your own, it's just used by Mixin::ExtraFields, but if you insist...</p><pre><code>  my $driver = Mixin::ExtraFields::Driver::Phlogiston-&gt;from_args(\%arg);
  $driver-&gt;set($obj, $obj_id, flammable =&gt; "very!");</code></pre><h2>DESCRIPTION</h2>
<p>Mixin::ExtraFields::Driver is a base class for drivers used by Mixin::ExtraFields -- hence the name. A driver is expected to store and retrieve data keyed to an object and a name or key. It can store this in any way it likes, and does not need to guarantee persistence across processes.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SUBCLASSING</h2>
<p>All drivers must implement the four methods listed below. The base class has implementations of these methods which will die noisily (&quot;confess&quot;-ing) when called.</p>
<p>Almost all methods are passed the same data as their first two arguments: $object, the object for which the driver is to find or alter data, and $id, that object's unique id. While this may be slighly redundant, it keeps the id-finding call in one place.</p> <h3>from_args</h3>
<pre>  my $driver = Mixin::ExtraFields::Driver::Subclass-&gt;from_args(\%arg);
</pre>
<p>This method must return a driver object appropriate to the given args. It is not called &quot;new&quot; because it need not return a new object for each call to it. Returning identical objects for identical configurations may be safe for some driver implementations, and it is expressly allowed.</p>
<p>The arguments passed to this method are those given as the &quot;driver&quot; option to the &quot;fields&quot; import group in Mixin::ExtraFields, less the &quot;class&quot; option.</p> <h3>get_all_detailed_extra</h3>
<pre>  my %extra = $driver-&gt;get_all_detailed_extra($object, $id);
</pre>
<p>This method must return all available information about all existing extra fields for the given object. It must be returned as a list of name/value pairs. The values must be references to hashes. Each hash must have an entry for the key &quot;value&quot; giving the value for that name.</p> <h3>set_extra</h3>
<pre>  $driver-&gt;set_extra($object, $id, $name, $value);
</pre>
<p>This method must set the named extra to the given value.</p> <h3>delete_extra</h3>
<pre>  $driver-&gt;delete_extra($object, $id, $name);
</pre>
<p>This method must delete the named extra, causing it to cease to exist.</p> <h2>OPTIMIZING</h2>
<p>The methods below can all be implemented in terms of those above. If they are not provided by the subclass, basic implementations exist. These implementations may be less efficient than implementations crafted for the specifics of the storage engine behind the driver, so authors of driver subclasses should consider implementing these methods.</p> <h3>get_all_extra</h3>
<pre>  my %extra = $driver-&gt;get_all_extra($object, $id);
</pre>
<p>This method behaves like &quot;get_all_detailed_extra&quot;, above, but provides the entry's value, not a detailed hashref, as the value for each entry.</p> <h3>get_extra</h3> <h3>get_detailed_extra</h3>
<pre>  my $value = $driver-&gt;get_extra($object, $id, $name);
  my $hash = $driver-&gt;get_detailed_extra($object, $id, $name);
</pre>
<p>These methods return a single value requested by name, either as the value itself or a detailed hashref describing it.</p> <h3>get_all_extra_names</h3>
<pre>  my @names = $driver-&gt;get_all_extra_names($object, $id);
</pre>
<p>This method returns the names of all existing extras for the given object.</p> <h3>exists_extra</h3>
<pre>  if ($driver-&gt;exists_extra($object, $id, $name)) { ... }
</pre>
<p>This method returns true if an entry exists for the given name and false otherwise.</p> <h3>delete_all_extra</h3>
<pre>  $driver-&gt;delete_all_extra($object, $id);
</pre>
<p>This method deletes all extras for the object, as per the &quot;delete_extra&quot; method.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
