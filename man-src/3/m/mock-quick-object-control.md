---
title: "Mock::Quick::Object::Control(3)"
name: "mock-quick-object-control"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mock-quick-object-control/"
description: "Mock::Quick::Object::Control – Control a mocked object after creation"
---

<p>Mock::Quick::Object::Control – Control a mocked object after creation</p> <h2>DESCRIPTION</h2>
<p>Control a mocked object after creation.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $obj = Mock::Quick::Object-&gt;new( ... );
    my $control = Mock::Quick::Object::Control-&gt;new( $obj );
    $control-&gt;set_methods( foo =&gt; sub { 'foo' });
    $control-&gt;set_attributes( bar =&gt; 'baz' );
    # Make an attribute exist so that it can be used for get/set operations.
    $control-&gt;set_attributes( empty =&gt; undef );</code></pre><h2>METHODS</h2>
<dl> 
<dt>$control = $CLASS-&gt;new( $obj )</dt> 
 
<dt>$control-&gt;set_methods( name =&gt; sub { ... }, ... )</dt> 
<dd>Set/Create methods</dd> 
<dt>$control-&gt;set_attributes( name =&gt; $val, ... )</dt> 
<dd>Set/Create attributes (simple get/set accessors)</dd> 
<dt>$control-&gt;clear( $name1, $name2, ... )</dt> 
<dd>Remove attributes/methods.</dd> 
<dt>$control-&gt;strict( $BOOL )</dt> 
<dd>Enable/Disable strict mode.</dd> 
<dt>$data = $control-&gt;<b>metrics()</b></dt> 
<dd>Returns a hash where keys are method names, and values are the number of times the method has been called. When a method is altered or removed the key is deleted.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Chad Granum</p>
<p>Mock-Quick is free software; Standard perl licence.</p>
<p>Mock-Quick is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
