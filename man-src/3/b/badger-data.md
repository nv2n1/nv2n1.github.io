---
title: "Badger::Data(3)"
name: "badger-data"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data/"
description: "Badger::Data – base class for data object"
---

<h2>NOTE</h2>
<p>This is being merged in from Template::TT3::Type. The documentation still refers to the old name and relates to TT-specific use.</p> <h2>NAME</h2>
<p>Badger::Data - base class for data object</p> <h2>SYNOPSIS</h2>
<pre><code>    # defining a subclass data type
    package Badger::Data::Thing;
    use base 'Badger::Data';
    
    our $METHODS = {
        wibble =&gt; \&amp;wibble,
        wobble =&gt; \&amp;wobble,
    };
    
    sub wibble {
        my $self = shift;
        # some wibble code...
    }
    
    sub wobble {
        my $self = shift;
        # some wobble code...
    }</code></pre><h2>PLEASE NOTE</h2>
<p>This module is being merged in from the prototype &quot;Template-TT3&quot; code. The implementation is subject to change and the documentation may be incomplete or incorrect in places.</p> <h2>DESCRIPTION</h2>
<p>The &quot;Badger::Data&quot; module implements a base class for the Badger::Data::Text, Badger::Data::List and Badger::Data::Hash data objects.</p> <h2>METHODS</h2>
<p>The following methods are defined in addition to those inherited from Badger::Prototype and Badger::Base.</p> <h3>init(\%config)</h3>
<p>Initialialisation method to handle any per-object initialisation. This is called by the <b>new()</b> method inherited from Badger::Base . In this base class, the method simply copies all items in the $config hash array into the $self object.</p> <h3><b>clone()</b></h3>
<p>Create a copy of the current object.</p>

<pre>    my $clone = $object-&gt;clone();
</pre>
<p>Additional named parameters can be provided. These are merged with the items defined in the parent object and passed to the cloned object's <b>init()</b> method.</p>

<pre>    my $clone = $object-&gt;clone( g =&gt; 0.577 );
</pre> <h3><b>methods()</b></h3>
<p>Returns a reference to a hash array containing the content of the $METHODS package variable in the current class and any base classes.</p>

<pre>    my $methods = $object-&gt;methods;
</pre> <h3>method($name)</h3>
<p>Returns a reference to a particular method from the hash reference returned by the <b>methods()</b> method.</p>

<pre>    my $method = $object-&gt;method('ref');
</pre>
<p>When called without any arguments, it returns a reference to the entire hash reference, as per <b>methods()</b>.</p>

<pre>    my $method = $object-&gt;method-&gt;{ foo };
</pre> <h3>metadata($name,$value)</h3>
<p>This method provides access to an out-of-band (i.e. stored separately from the data itself) hash array of metadata for the data item. It returns a reference to a hash array when called without arguments.</p>

<pre>    # fetch metadata hash and add an entry
    my $metadata = $data-&gt;metadata;
    $metadata-&gt;{ author } = 'Arthur Dent';
    
    # later... print the metadata
    print $data-&gt;metadata-&gt;{ author };
</pre>
<p>It returns the value of an item in the metadata hash when called with a single argument.</p>

<pre>    print $data-&gt;metadata('author');
</pre>
<p>It sets the value of an item when called with two arguments.</p>

<pre>    $data-&gt;metadata( author =&gt; 'Ford Prefect' );
</pre> <h3><b>ref()</b></h3>
<p>Returns the name of the object type, e.g. &quot;Template::TT3::Type&quot;, &quot;Template::TT3::Type::Text&quot;, Template::TT3::Type::List, etc., exactly as Perl's ref() function does.</p> <h3><b>defined()</b></h3>
<p>Returns a true/false (1/0) value to indicate if the target data is defined.</p> <h3><b>undefined()</b></h3>
<p>Returns a true/false (1/0) value to indicate if the target data is undefined.</p> <h3><b>true()</b></h3>
<p>Returns a true/false (1/0) value to indicate if the target data has a true value (using by Perl's definition of what constitutes truth).</p> <h3><b>false()</b></h3>
<p>Returns a true/false (1/0) value to indicate if the target data has a false value (using by Perl's definition of what constitutes truth).</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2008 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO.</h2>
<p>Template::TT3::Type::Text, Template::TT3::Type::List and Template::TT3::Type::Hash.</p>
