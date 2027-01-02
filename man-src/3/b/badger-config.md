---
title: "Badger::Config(3)"
name: "badger-config"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-config/"
description: "Badger::Config – configuration module"
---

<p>Badger::Config – configuration module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Config;
    my $config = Badger::Config-&gt;new(
        user =&gt; {
            name =&gt; {
                given  =&gt; 'Arthur',
                family =&gt; 'Dent',
            },
            email =&gt; [
                'arthur@dent.org',
                'dent@heart-of-gold.com',
            ],
        },
        planet =&gt; {
            name        =&gt; 'Earth',
            description =&gt; 'Mostly Harmless',
        },
    );
    # fetch top-level data item - these both do the same thing
    my $user = $config-&gt;user;                       # shortcut method
    my $user = $config-&gt;get('user');                # generic get() method
    # fetch nested data item - these all do the same thing
    print $config-&gt;get('user', 'name', 'given');    # Arthur
    print $config-&gt;get('user.name.family');         # Dent
    print $config-&gt;get('user/email/0');             # arthur@dent.org
    print $config-&gt;get('user email 1');             # dent@heart-of-gold.com</code></pre><h2>DESCRIPTION</h2>
<p>This is a quick hack to implement a placeholder for the Badger::Config module. A config object is currently little more than a blessed hash with an AUTOLOAD method which allows you to get/set items via methods.</p>
<p>Update: this has been improved a little since the above was written. It's still incomplete, but it's being worked on.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor method to create a new Badger::Config object. Configuration data can be specified as the &quot;data&quot; named parameter:</p>

<pre>    my $config = Badger::Config-&gt;new(
        data =&gt; {
            name  =&gt; 'Arthur Dent',
            email =&gt; 'arthur@dent.org',
        },
    );
</pre>
<p>The &quot;items&quot; parameter can be used to specify the names of other valid configuration values that this object supports.</p>

<pre>    my $config = Badger::Config-&gt;new(
        data =&gt; {
            name  =&gt; 'Arthur Dent',
            email =&gt; 'arthur@dent.org',
        },
        items =&gt; 'planet friends',
    );
</pre>
<p>Any data items defined in either &quot;data&quot; or &quot;items&quot; can be accessed via methods.</p>

<pre>    print $config-&gt;name;                # Arthur Dent
    print $config-&gt;email;               # arthur@dent.org
    print $config-&gt;planet || 'Earth';   # Earth
</pre>
<p>As a shortcut you can also specify configuration data direct to the method.</p>

<pre>    my $config = Badger::Config-&gt;new(
        name  =&gt; 'Arthur Dent',
        email =&gt; 'arthur@dent.org',
    );
</pre>
<p>You should avoid this usage if there is any possibility that your configuration data might contain the &quot;data&quot; or &quot;items&quot; items.</p> <h3>get($name)</h3>
<p>Method to retrieve a value from the configuration.</p>

<pre>    my $name = $config-&gt;get('name');
</pre>
<p>This can also be used to fetch nested data. You can specify each element as a separate argument, or as a string delimited with any non-word characters. For example, given the following configuration data:</p>

<pre>    my $config = Badger::Config-&gt;new(
        user =&gt; {
            name =&gt; {
                given  =&gt; 'Arthur',
                family =&gt; 'Dent',
            },
            email =&gt; [
                'arthur@dent.org',
                'dent@heart-of-gold.com',
            ],
        },
    );
</pre>
<p>You can then access data items using any of the following syntax:</p>

<pre>    print $config-&gt;get('user', 'name', 'given');    # Arthur
    print $config-&gt;get('user.name.family');         # Dent
    print $config-&gt;get('user/email/0');             # arthur@dent.org
    print $config-&gt;get('user email 1');             # dent@heart-of-gold.com
</pre>
<p>In addition to accessing list and hash array items, the get() will call subroutine references and object methods, as shown in this somewhat contrived example:</p>

<pre>    # a trivial object class
    package Example;
    use base 'Badger::Base';
    sub wibble {
        return 'wobble';
    }
    package main;
    # a config with a function that returns a hash containing an object
    my $config = Badger::Config-&gt;new(
        function =&gt; sub {
            return {
                object =&gt; Example-&gt;new(),
            }
        }
    );
    print $config-&gt;get('function.object.wibble');   # wobble
</pre> <h3>set($name,$value)</h3>
<p>Method to store a value in the configuration.</p>

<pre>    $config-&gt;set( friend  =&gt; 'Ford Prefect' );
    $config-&gt;set( friends =&gt; ['Ford Prefect','Trillian','Marvin'] );
</pre>
<p>At present this does <i>not</i> allow you to set nested data items in the way that the <b>get()</b> method does.</p> <h2>INTERNAL METHODS</h2> <h3>can_configure($name)</h3>
<p>Internal method used to generate accessor methods on demand. This is installed using the auto_can hook in Badger::Class.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
