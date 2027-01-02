---
title: "MooseX::AttributeHelpers::MethodProvider::Hash(3)"
name: "moosex-attributehelpers-methodprovider-hash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-methodprovider-hash/"
description: "MooseX::AttributeHelpers::MethodProvider::Hash – method generator for MooseX::AttributeHelpers::Collection::Hash"
---

<p>MooseX::AttributeHelpers::MethodProvider::Hash – method generator for MooseX::AttributeHelpers::Collection::Hash</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>DESCRIPTION</h2>
<p>This is a role which provides the method generators for MooseX::AttributeHelpers::Collection::Hash.</p>
<p>This role is composed from the MooseX::AttributeHelpers::Collection::ImmutableHash role.</p> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 

</dl> <h2>PROVIDED METHODS</h2>
<dl> 
<dt><b>count</b></dt> 
<dd>Returns the number of elements in the hash.</dd> 
<dt><b>delete</b></dt> 
<dd>Removes the element with the given key</dd> 
<dt><b>defined</b></dt> 
<dd>Returns true if the value of a given key is defined</dd> 
<dt><b>empty</b></dt> 
<dd>If the list is populated, returns true. Otherwise, returns false.</dd> 
<dt><b>clear</b></dt> 
<dd>Unsets the hash entirely.</dd> 
<dt><b>exists</b></dt> 
<dd>Returns true if the given key is present in the hash</dd> 
<dt><b>get</b></dt> 
<dd>Returns an element of the hash by its key.</dd> 
<dt><b>keys</b></dt> 
<dd>Returns the list of keys in the hash.</dd> 
<dt><b>set</b></dt> 
<dd>Sets the element in the hash at the given key to the given value.</dd> 
<dt><b>values</b></dt> 
<dd>Returns the list of values in the hash.</dd> 
<dt><b>kv</b></dt> 
<dd>Returns the key, value pairs in the hash</dd> 
<dt><b>accessor</b></dt> 
<dd>If passed one argument, returns the value of the requested key. If passed two arguments, sets the value of the requested key.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
