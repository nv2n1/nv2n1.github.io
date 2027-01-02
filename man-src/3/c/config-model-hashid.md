---
title: "Config::Model::HashId(3)"
name: "config-model-hashid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-hashid/"
description: "Config::Model::HashId – Handle hash element for configuration model"
---

<p>Config::Model::HashId – Handle hash element for configuration model</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code>See "SYNOPSIS" in Config::Model::AnyId</code></pre><h2>DESCRIPTION</h2>
<p>This class provides hash elements for a Config::Model::Node.</p>
<p>The hash index can either be en enumerated type, a boolean, an integer or a string.</p> <h2>CONSTRUCTOR</h2>
<p>HashId object should not be created directly.</p> <h2>Hash model declaration</h2>
<p>See model declaration section from Config::Model::AnyId.</p> <h2>Methods</h2> <h3>get_type</h3>
<p>Returns &quot;hash&quot;.</p> <h3>fetch_size</h3>
<p>Returns the number of elements of the hash.</p> <h3>sort</h3>
<p>Sort an ordered hash. Throws an error if called on a non ordered hash.</p> <h3>insort</h3>
<p>Parameters: key</p>
<p>Create a new element in the ordered hash while keeping alphabetical order of the keys</p>
<p>Returns the newly created element.</p>
<p>Throws an error if called on a non ordered hash.</p> <h3>firstkey</h3>
<p>Returns the first key of the hash. Behaves like &quot;each&quot; core perl function.</p> <h3>nextkey</h3>
<p>Returns the next key of the hash. Behaves like &quot;each&quot; core perl function.</p> <h3>swap</h3>
<p>Parameters: &quot;( key1 , key2 )&quot;</p>
<p>Swap the order of the 2 keys. Ignored for non ordered hash.</p> <h3>move</h3>
<p>Parameters: &quot;( key1 , key2 )&quot;</p>
<p>Rename key1 in key2.</p>
<p>Also also optional check parameter to disable warning:</p>

<pre> move ('foo','bar', check =&gt; 'no')
</pre> <h3>move_after</h3>
<p>Parameters: &quot;( key_to_move [ , after_this_key ] )&quot;</p>
<p>Move the first key after the second one. If the second parameter is omitted, the first key is placed in first position. Ignored for non ordered hash.</p> <h3>move_up</h3>
<p>Parameters: &quot;( key )&quot;</p>
<p>Move the key up in a ordered hash. Attempt to move up the first key of an ordered hash is ignored. Ignored for non ordered hash.</p> <h3>move_down</h3>
<p>Parameters: &quot;( key )&quot;</p>
<p>Move the key down in a ordered hash. Attempt to move up the last key of an ordered hash is ignored. Ignored for non ordered hash.</p> <h3>load_data</h3>
<p>Parameters: &quot;( data =&gt; ( hash_ref | array_ref ) [ , check =&gt; ... , ... ])&quot;</p>
<p>Load data as a hash ref for standard hash.</p>
<p>Ordered hash should be loaded with an array ref or with a hash containing a special &quot;__order&quot; element. E.g. loaded with either:</p>

<pre>  [ a =&gt; 'foo', b =&gt; 'bar' ]
</pre>
<p>or</p>

<pre>  { __order =&gt; ['a','b'], b =&gt; 'bar', a =&gt; 'foo' }
</pre>
<p>&quot;__skip_order&quot; parameter can be used if loading order is not important:</p>

<pre>  { __skip_order =&gt; 1, b =&gt; 'bar', a =&gt; 'foo'}
</pre>
<p>load_data can also be called with a single ref parameter.</p>
<p>Return 1 of some data was loaded.</p> <h3>get_info</h3>
<p>Returns a list of information related to the hash. See &quot;get_info&quot; in Config::Model::Value for more details.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::AnyId, Config::Model::ListId, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
