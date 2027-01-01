---
title: "Class::Accessor::Lite(3)"
name: "class-accessor-lite"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-lite/"
description: "Class::Accessor::Lite – a minimalistic variant of Class::Accessor"
---

<p>Class::Accessor::Lite – a minimalistic variant of Class::Accessor</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyPackage;
    use Class::Accessor::Lite (
        new =&gt; 1,
        rw  =&gt; [ qw(foo bar) ],
        ro  =&gt; [ qw(baz) ],
        wo  =&gt; [ qw(hoge) ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>The module is a variant of &quot;Class::Accessor&quot;. It is fast and requires less typing, has no dependencies to other modules, and does not mess up the @ISA.</p> <h2>THE USE STATEMENT</h2>
<p>The use statement (i.e. the &quot;import&quot; function) of the module takes a single hash as an argument that specifies the types and the names of the properties. Recognises the following keys.</p>
<dl> 
<dt>new =&gt; $true_or_false</dt> 
<dd>the default constructor is created if the value evaluates to true, otherwise nothing is done (the default behaviour)</dd> 
<dt>rw =&gt; \@name_of_the_properties</dt> 
<dd>creates a read / write accessor for the name of the properties passed through as an arrayref</dd> 
<dt>ro =&gt; \@name_of_the_properties</dt> 
<dd>creates a read-only accessor for the name of the properties passed through as an arrayref</dd> 
<dt>wo =&gt; \@name_of_the_properties</dt> 
<dd>creates a write-only accessor for the name of the properties passed through as an arrayref</dd>
</dl>
<p>For more detailed explanation read the following section describing the behaviour of each function that actually creates the accessors.</p> <h2>FUNCTIONS</h2>
<p>As of version 0.04 the properties can be specified as the arguments to the &quot;use&quot; statement (as can be seen in the SYNOPSIS) which is now the recommended way of using the module, but for compatibility the following functions are provided as well.</p> <h3>Class::Accessor::Lite-&gt;mk_accessors(@name_of_the_properties)</h3>
<p>Creates an accessor in current package under the name specified by the arguments that access the properties (of a hashref) with the same name.</p> <h3>Class::Accessor::Lite-&gt;mk_ro_accessors(@name_of_the_properties)</h3>
<p>Same as <b>mk_accessors()</b> except it will generate read-only accessors (i.e. true accessors). If you attempt to set a value with these accessors it will throw an exception.</p> <h3>Class::Accessor::Lite-&gt;mk_wo_accessors(@name_of_the_properties)</h3>
<p>Same as <b>mk_accessors()</b> except it will generate write-only accessors (i.e. mutators). If you attempt to read a value with these accessors it will throw an exception.</p> <h3>Class::Accessor::Lite-&gt;<b>mk_new()</b></h3>
<p>Creates the &quot;new&quot; function that accepts a hash or a hashref as the initial properties of the object.</p> <h3>Class::Accessor::Lite-&gt;mk_new_and_accessors(@name_of_the_properties)</h3>
<p>DEPRECATED. Use the new &quot;use Class::Accessor::Lite (...)&quot; style.</p> <h2>FAQ</h2> <h3>Can I use &quot;Class::Accessor::Lite&quot; in an inherited module?</h3>
<p>Yes in most cases, when the class object in the super class is implemented using a hashref. However you _should_ _not_ create the constructor for the inherited class by calling &quot;&lt;Class::Accessor::Lite-&quot;<b>new()</b>&gt;&gt; or by &quot;&lt;use Class::Accessor::Lite (new =&quot; 1)&gt;&gt;. The only other thing that &quot;Class::Accessor::Lite&quot; does is to set up the accessor functions for given property names through a blessed hashref.</p> <h3>What happens when passing more than one arguments to the accessor?</h3>
<p>When the accessor built by Class::Accessor::Lite is given more than one arguments, a reference to the arguments will be saved as an arrayref. This behaviour might not be necessary but is implemented as is to maintain compatibility with Class::Accessor::Fast.</p>

<pre>    my @data = (1, 2, 3);
    $obj-&gt;someproperty(@data);
    $obj-&gt;someproperty-&gt;[2]++; # $data[3] is incremented
</pre>
<p>In general, you should pass an arrayref to set an arrayref to a property.</p>

<pre>    my @data = (1, 2, 3);
    $obj-&gt;someproperty([ @data ]); # save a copy using arrayref
    $obj-&gt;someproper-&gt;[2]++; # @data is not modified
</pre> <h2>SEE ALSO</h2>
<p>Class::Accessor</p>
<p>Class::Accessor::Lite</p> <h2>AUTHORS</h2>
<p>Copyright (C) 2008 - 2010 Kazuho Oku</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
