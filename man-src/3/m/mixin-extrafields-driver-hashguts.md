---
title: "Mixin::ExtraFields::Driver::HashGuts(3)"
name: "mixin-extrafields-driver-hashguts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mixin-extrafields-driver-hashguts/"
description: "Mixin::ExtraFields::Driver::HashGuts – store extras in a hashy object's guts"
---

<p>Mixin::ExtraFields::Driver::HashGuts – store extras in a hashy object's guts</p> <h2>VERSION</h2>
<p>version 0.140003</p> <h2>SYNOPSIS</h2>
<pre><code>  package Your::HashBased::Class;
  use Mixin::ExtraFields -fields =&gt; { driver =&gt; 'HashGuts' };</code></pre><h2>DESCRIPTION</h2>
<p>This driver class implements an extremely simple storage mechanism: extras are stored on the object on which the mixed-in methods are called. By default, they are stored under the key returned by the &quot;default_has_key&quot; method, but this can be changed by providing a &quot;hash_key&quot; argument to the driver configuration, like so:</p>

<pre>  use Mixin::ExtraFields -fields =&gt; {
    driver =&gt; { class =&gt; 'HashGuts', hash_key =&gt; &quot;\0Something\0Wicked\0&quot; }
  };
</pre> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2>
<p>In addition to the methods required by Mixin::ExtraFields::Driver, the following methods are provided:</p> <h3>hash_key</h3>
<pre>  my $key = $driver-&gt;hash_key;
</pre>
<p>This method returns the key where the driver will store its extras.</p> <h3>default_hash_key</h3>
<p>If no &quot;hash_key&quot; argument is given for the driver, this method is called during driver initialization. It will return a unique string to be used as the hash key.</p> <h3>storage</h3>
<p>This method returns the hashref of storage used for extras. Individual objects get weak references to their id within this hashref.</p> <h3>storage_for</h3>
<pre>  my $stash = $driver-&gt;storage_for($object, $id);
</pre>
<p>This method returns the hashref to use to store extras for the given object and id. This hashref is stored on both the hash-based object (in its &quot;hash_key&quot; entry) and on the driver (in the entry for $id in its &quot;storage&quot; hash).</p>
<p>All objects with the same id should end up with the same hash in their &quot;hash_key&quot; field. <b>None</b> of these references are weakened, which means two things: first, even if all objects with a given id go out of scope, future objects with that id will retain the original extras; secondly, memory used to store extras is never reclaimed. If this is a problem, use a more sophisticated driver.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
