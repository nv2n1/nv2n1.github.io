---
title: "Text::Bidi::Array(3)"
name: "text-bidi-array"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bidi-array/"
description: "Text::Bidi::Array – Base class for dual life arrays"
---

<p>Text::Bidi::Array – Base class for dual life arrays</p> <h2>VERSION</h2>
<p>version 2.18</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Bidi::Array::Byte;
    my $a = new Text::Bidi::Array::Byte "abc";
    say $a-&gt;[1]; # says 98
    say $$a; # says abc
    say "$a"; # also says abc</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for objects that function as ``dual-life'' arrays: When viewed as an array reference, it functions as a usual array of numbers. When used as a scalar reference, it returns the same array as a packed string. The packing specification depends on the sub-class. These classes are used in Text::Bidi to conveniently pass arrays to the underlying fribidi library, but could be of independent interest.</p> <h2>OVERLOADED OPERATORS</h2>
<p>An object of this type can be dereferenced either as a scalar or as an array. In the first case, it returns the packed (string) representation of the array. In the second, it returns the unpacked array of numbers.</p>
<p>The packed representation is also returned when the object is used as a string.</p> <h2>CONSTRUCTION</h2>
<pre>    $a = new Text::Bidi::Array::&lt;Type&gt; $data
</pre>
<p>Create a new array of the given <b>Type</b>, and initialise it with <i>$data</i><i></i>. <i></i><i>$data</i><i></i> can be either a string, which the new object then view as an array of the given type, or an array reference (more precisely, anything that can be dereferenced as an array), which is then packed according to the rules of <b>Type</b>. If no <i></i><i>$data</i><i></i> is given, it defaults to 0.</p> <h2>SEE ALSO</h2>
<p>Text::Bidi::Array::Byte, Text::Bidi::Array::Long</p> <h2>FOR IMPLEMENTORS</h2>
<p>The rest of this documentation is for writing specific derived classes. The object is represented internally as a hashref. To implement a particular instance, the following methods should be implemented. Each of these should manipulate the field &quot;data&quot;, which is the string that stores the actual value. Unimplemented methods will lead to croaking. See Text::Bidi::Array::Byte and Text::Bidi::Array::Long for examples.</p>
<dl> 
<dt>$self-&gt;pack(@data)</dt> 
<dd>Convert (pack) an array of numbers into a string according to the format of the current class (this will probably be a class method). Returns the string.</dd>
</dl>
<p>The following methods should behave as described in Tie::Array.</p>
<dl> 
<dt>$self-&gt;STORE($index, $value)</dt> 
<dd>Store the <i>$value</i><i></i> in the part of &quot;$self-&gt;{'data'}&quot; corresponding to <i></i><i>$index</i><i></i>.</dd> 
<dt>$self-&gt;FETCH($index)</dt> 
<dd>Fetch the value at <i>$index</i><i></i> from the correct part of &quot;$self-&gt;{'data'}&quot;.</dd> 
<dt>$self-&gt;STORESIZE($count)</dt> 
<dd>Modify &quot;$self-&gt;{'data'}&quot; to represent an array of size <i>$count</i><i></i>.</dd> 
<dt>$self-&gt;<b>FETCHSIZE()</b></dt> 
<dd>Return the size of the array represented by &quot;$self-&gt;{'data'}&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Moshe Kamensky &lt;kamensky@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Moshe Kamensky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
