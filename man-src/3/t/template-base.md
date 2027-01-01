---
title: "Template::Base(3)"
name: "template-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-base/"
description: "Template::Base – Base class module implementing common functionality"
---

<p>Template::Base – Base class module implementing common functionality</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Module;
    use base qw( Template::Base );
    sub _init {
        my ($self, $config) = @_;
        $self-&gt;{ doodah } = $config-&gt;{ doodah }
            || return $self-&gt;error("No 'doodah' specified");
        return $self;
    }
    package main;
    my $object = My::Module-&gt;new({ doodah =&gt; 'foobar' })
        || die My::Module-&gt;error();</code></pre><h2>DESCRIPTION</h2>
<p>Base class module which implements a constructor and error reporting functionality for various Template Toolkit modules.</p> <h2>PUBLIC METHODS</h2> <h3>new(\%config)</h3>
<p>Constructor method which accepts a reference to a hash array or a list of &quot;name =&gt; value&quot; parameters which are folded into a hash. The _init() method is then called, passing the configuration hash and should return true/false to indicate success or failure. A new object reference is returned, or undef on error. Any error message raised can be examined via the <b>error()</b> class method or directly via the $ERROR package variable in the derived class.</p>

<pre>    my $module = My::Module-&gt;new({ ... })
        || die My::Module-&gt;error(), &quot;\n&quot;;
    my $module = My::Module-&gt;new({ ... })
        || die &quot;constructor error: $My::Module::ERROR\n&quot;;
</pre> <h3>error($msg, ...)</h3>
<p>May be called as an object method to get/set the internal &quot;_ERROR&quot; member or as a class method to get/set the $ERROR variable in the derived class's package.</p>

<pre>    my $module = My::Module-&gt;new({ ... })
        || die My::Module-&gt;error(), &quot;\n&quot;;
    $module-&gt;do_something()
        || die $module-&gt;error(), &quot;\n&quot;;
</pre>
<p>When called with parameters (multiple params are concatenated), this method will set the relevant variable and return undef. This is most often used within object methods to report errors to the caller.</p>

<pre>    package My::Module;
    sub foobar {
        my $self = shift;
        # some other code...
        return $self-&gt;error('some kind of error...')
            if $some_condition;
    }
</pre> <h3>debug($msg, ...)</h3>
<p>Generates a debugging message by concatenating all arguments passed into a string and printing it to &quot;STDERR&quot;. A prefix is added to indicate the module of the caller.</p>

<pre>    package My::Module;
    sub foobar {
        my $self = shift;
        $self-&gt;debug('called foobar()');
        # some other code...
    }
</pre>
<p>When the foobar() method is called, the following message is sent to &quot;STDERR&quot;:</p>

<pre>    [My::Module] called foobar()
</pre>
<p>Objects can set an internal &quot;DEBUG&quot; value which the debug() method will examine. If this value sets the relevant bits to indicate &quot;DEBUG_CALLER&quot; then the file and line number of the caller will be append to the message.</p>

<pre>    use Template::Constants qw( :debug );
    my $module = My::Module-&gt;new({
        DEBUG =&gt; DEBUG_SERVICE | DEBUG_CONTEXT | DEBUG_CALLER,
    });
    $module-&gt;foobar();
</pre>
<p>This generates an error message such as:</p>

<pre>    [My::Module] called foobar() at My/Module.pm line 6
</pre> <h3><b>module_version()</b></h3>
<p>Returns the version number for a module, as defined by the $VERSION package variable.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template</p>
