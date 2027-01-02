---
title: "Dancer::Object::Singleton(3)"
name: "dancer-object-singleton"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-object-singleton/"
description: "Dancer::Object::Singleton – Singleton base class for Dancer"
---

<p>Dancer::Object::Singleton – Singleton base class for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Dancer::Extension;
    use strict;
    use warnings;
    use base 'Dancer::Object::Singleton';
    __PACKAGE__-&gt;attributes( qw/name value this that/ );
    sub init {
        my ($class, $instance) = @_;
        # our initialization code, if we need one
    }
    # .. later on ..
    # returns the unique instance
    my $singleton_intance = My::Dancer::Extension-&gt;instance();</code></pre><h2>DESCRIPTION</h2>
<p>Dancer::Object::Singleton is meant to be used instead of Dancer::Object, if you want your object to be a singleton, that is, a class that has only one instance in the application.</p>
<p>It provides you with attributes and an initializer.</p> <h2>METHODS</h2> <h3>instance</h3>
<p>Returns the instance of the singleton. The instance is created only when needed. The creation will call the init() method, which you should implement.</p> <h3>init</h3>
<p>Exists but does nothing. This is so you won't have to write an initializer if you don't want to. init receives the instance as argument.</p> <h3>get_attributes</h3>
<p>Get the attributes of the specific class.</p> <h3>attributes</h3>
<p>Generates attributes for whatever object is extending Dancer::Object and saves them in an internal hashref so they can be later fetched using &quot;get_attributes&quot;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
