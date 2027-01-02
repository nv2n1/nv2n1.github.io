---
title: "Config::Model::ListId(3)"
name: "config-model-listid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-listid/"
description: "Config::Model::ListId – Handle list element for configuration model"
---

<p>Config::Model::ListId – Handle list element for configuration model</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code>See "SYNOPSIS" in Config::Model::AnyId</code></pre><h2>DESCRIPTION</h2>
<p>This class provides list elements for a Config::Model::Node.</p> <h2>CONSTRUCTOR</h2>
<p>ListId object should not be created directly.</p> <h2>List model declaration</h2>
<p>See model declaration section from Config::Model::AnyId.</p> <h2>Methods</h2> <h3>get_type</h3>
<p>Returns &quot;list&quot;.</p> <h3>fetch_size</h3>
<p>Returns the number of elements of the list.</p> <h3>load</h3>
<p>Parameters: &quot;(string, [ check =&gt; 'no' ] )&quot;</p>
<p>Store a set of values passed as a comma separated list of values. Values can be quoted strings. (i.e &quot;&quot;a,a&quot;,b&quot; yields &quot;('a,a', 'b')&quot; list).</p>
<p>&quot;check&quot; can be yes, no or skip</p> <h3>store_set</h3>
<p>Store a set of values (passed as list)</p>
<p>If tinkering with check is required, use the following way :</p>

<pre> store_set ( \@v , check =&gt; 'skip' );
</pre> <h3>move</h3>
<p>Parameters: &quot;( from_index, to_index, [ check =&gt; 'no' )&quot;</p>
<p>Move an element within the list. &quot;check&quot; can be 'yes' 'no' 'skip'</p> <h3>push</h3>
<p>Parameters: &quot;( value1, [ value2 ... ] )&quot;</p>
<p>push some values at the end of the list.</p> <h3>push_x</h3>
<p>Parameters: &quot;( values =&gt; [ v1','v2', ...] , ... )&quot;</p>
<p>Like push with extended options. Options are:</p>
<dl> 
<dt>check</dt> 
<dd>Check value validaty. Either &quot;yes&quot; (default), &quot;no&quot;, &quot;skip&quot;</dd> 
<dt>values</dt> 
<dd>Values to push (array_ref)</dd> 
<dt>value</dt> 
<dd>Single value to push</dd> 
<dt>annotation</dt> 

</dl> <h3>unshift</h3>
<p>Parameters: &quot;( value1, [ value2 ... ] )&quot;</p>
<p>unshift some values at the end of the list.</p> <h3>insert_at</h3>
<p>Parameters: &quot;( idx, value1, [ value2 ... ] )&quot;</p>
<p>unshift some values at index idx in the list.</p> <h3>insert_before</h3>
<p>Parameters: &quot;( ( val | qr/stuff/ ) , value1, [ value2 ... ] )&quot;</p>
<p>unshift some values before value equal to &quot;val&quot; or before value matching &quot;stuff&quot;.</p> <h3>insort</h3>
<p>Parameters: &quot;( value1, [ value2 ... ] )&quot;</p>
<p>Insert &quot;zz&quot; value on &quot;xxx&quot; list so that existing alphanumeric order is preserved. &quot;insort&quot; yields unpexpected results when called on an unsorted list.</p> <h3>store</h3>
<p>Equivalent to push_x. This method is provided to help write configuration parser, so the call is the same when dealing with leaf or list values. Prefer &quot;push_x&quot; when practical.</p>
<dl> 
<dt>check</dt> 
<dd>&quot;yes&quot;, &quot;no&quot; or &quot;skip&quot;</dd> 
<dt>annotation</dt> 
<dd>list ref of annotation to store with the list values</dd>
</dl>
<p>Example:</p>

<pre> $elt-&gt;push_x (
    values =&gt; [ 'v1','v2' ] ,
    annotation =&gt; [ 'v1 comment', 'v2 comment' ],
    check =&gt; 'skip'
 );
</pre> <h3>sort</h3>
<p>Sort the content of the list. Can only be called on list of leaf.</p> <h3>swap</h3>
<p>Parameters: &quot;( ida , idb )&quot;</p>
<p>Swap 2 elements within the array</p> <h3>remove</h3>
<p>Parameters: &quot;( idx )&quot;</p>
<p>Remove an element from the list. Equivalent to &quot;splice @list,$idx,1&quot;</p> <h3>load_data</h3>
<p>Parameters: &quot;( data =&gt; ( ref | scalar ) [, check =&gt; ... ] [ , split_reg =&gt; $re ] )&quot;</p>
<p>Clear and load list from data contained in the &quot;data&quot; array ref. If a scalar or a hash ref is passed, the list is cleared and the data is stored in the first element of the list. If split_reg is specified, the scalar is split to load the array.</p>
<p>For instance</p>

<pre>   $elt-&gt;load_data( data =&gt; 'foo,bar', split_reg =&gt; qr(,) ) ;
</pre>
<p>loads &quot; [ 'foo','bar']&quot; in $elt</p> <h3>sort_algorithm</h3>
<p>Returns a sub used to sort the list elements. See &quot;sort&quot; in perlfunc. Used only for list of leaves. This method can be overridden to alter sort order.</p> <h3>get_info</h3>
<p>Returns a list of information related to the list. See &quot;get_info&quot; in Config::Model::Value for more details.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model::Model, Config::Model::Instance, Config::Model::AnyId, Config::Model::HashId, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
