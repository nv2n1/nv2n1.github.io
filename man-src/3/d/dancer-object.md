---
title: "Dancer::Object(3)"
name: "dancer-object"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-object/"
description: "Dancer::Object – Objects base class for Dancer"
---

<p>Dancer::Object – Objects base class for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Dancer::Extension;
    use strict;
    use warnings;
    use base 'Dancer::Object';
    __PACKAGE__-&gt;attributes( qw/name value this that/ );
    sub init {
        # our initialization code, if we need one
    }</code></pre><h2>DESCRIPTION</h2>
<p>While we <b>love</b> Moose, we can't use it for Dancer and still keep Dancer minimal, so we wrote Dancer::Object instead.</p>
<p>It provides you with attributes and an initializer.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new object of whatever is based off Dancer::Object. This is a generic &quot;new&quot; method so you don't have to write one yourself when extending &quot;Dancer::Object&quot;.</p>
<p>It accepts arguments in a hash and runs an additional &quot;init&quot; method (described below) which you should implement.</p> <h3>init</h3>
<p>Exists but does nothing. This is so you won't have to write an initializer if you don't want to.</p> <h3>clone</h3>
<p>Creates and returns a clone of the object using Clone, which is loaded dynamically. If we cannot load Clone, we throw an exception.</p> <h3>get_attributes</h3>
<p>Get the attributes of the specific class.</p> <h3>attributes</h3>
<p>Generates attributes for whatever object is extending Dancer::Object and saves them in an internal hashref so they can be later fetched using &quot;get_attributes&quot;.</p>
<p>For each defined attribute you can access its value using:</p>

<pre>  $self-&gt;your_attribute_name;
</pre>
<p>To set a value use</p>

<pre>  $self-&gt;your_attribute_name($value);
</pre>
<p>Nevertheless, you can continue to use these attributes as hash keys, as usual with blessed hash references:</p>

<pre>  $self-&gt;{your_attribute_name} = $value;
</pre>
<p>Although this is possible we defend you should use the method approach, as it maintains compatibility in case &quot;Dancer::Object&quot; structure changes in the future.</p> <h3>attributes_defaults</h3>
<pre>  $self-&gt;attributes_defaults(length =&gt; 2);
</pre>
<p>given a hash (not a hashref), makes sure an object has the given attributes default values. Usually called from within an &quot;init&quot; function.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
