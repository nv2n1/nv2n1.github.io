---
title: "TAP::Object(3)"
name: "tap-object"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-object/"
description: "TAP::Object – Base class that provides common functionality to all \"TAP::*\" modules"
---

<p>TAP::Object – Base class that provides common functionality to all &quot;TAP::*&quot; modules</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    package TAP::Whatever;
    use strict;
    use base 'TAP::Object';
    # new() implementation by TAP::Object
    sub _initialize {
        my ( $self, @args) = @_;
        # initialize your object
        return $self;
    }
    # ... later ...
    my $obj = TAP::Whatever-&gt;new(@args);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TAP::Object&quot; provides a default constructor and exception model for all &quot;TAP::*&quot; classes. Exceptions are raised using Carp.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Create a new object. Any arguments passed to &quot;new&quot; will be passed on to the &quot;_initialize&quot; method. Returns a new object.</p> <h3>Instance Methods</h3>
<p><i>&quot;_initialize&quot;</i><i></i></p>
<p>Initializes a new object. This method is a stub by default, you should override it as appropriate.</p>
<p><i>Note:</i> &quot;new&quot; expects you to return $self or raise an exception. See &quot;_croak&quot;, and Carp.</p>
<p><i>&quot;_croak&quot;</i><i></i></p>
<p>Raise an exception using &quot;croak&quot; from Carp, eg:</p>

<pre>    $self-&gt;_croak( 'why me?', 'aaarrgh!' );
</pre>
<p>May also be called as a <i>class</i> method.</p>

<pre>    $class-&gt;_croak( 'this works too' );
</pre>
<p><i>&quot;_confess&quot;</i><i></i></p>
<p>Raise an exception using &quot;confess&quot; from Carp, eg:</p>

<pre>    $self-&gt;_confess( 'why me?', 'aaarrgh!' );
</pre>
<p>May also be called as a <i>class</i> method.</p>

<pre>    $class-&gt;_confess( 'this works too' );
</pre>
<p><i>&quot;_construct&quot;</i><i></i></p>
<p>Create a new instance of the specified class.</p>
<p><i>&quot;mk_methods&quot;</i><i></i></p>
<p>Create simple getter/setters.</p>

<pre> __PACKAGE__-&gt;mk_methods(@method_names);
</pre>
