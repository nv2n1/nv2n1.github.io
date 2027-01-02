---
title: "custom::failures(3)"
name: "custom-failures"
section: "3"
letter: "c"
url: "/docs/linux/man/3-custom-failures/"
description: "custom::failures – Minimalist, customized exception hierarchy generator"
---

<p>custom::failures – Minimalist, customized exception hierarchy generator</p> <h2>VERSION</h2>
<p>version 0.004</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::failure;
    use custom::failures qw/io::file io::network/;
    # customize failure methods…</code></pre><h2>DESCRIPTION</h2>
<p>This module works like failures but lets you define a customized exception hierarchy if you need a custom namespace, additional attributes, or customized object behaviors.</p>
<p>Because failure classes have an @ISA chain and Perl by default uses depth-first-search to resolve method calls, you can override behavior anywhere in the custom hierarchy and it will take precedence over default &quot;failure&quot; behaviors.</p>
<p>There are two methods that might be useful to override:</p>
<ul> <li>message</li> <li>throw</li>
</ul>
<p>Both are described further, below.</p> <h2>USAGE</h2> <h3>Defining a custom failure hierarchy</h3>
<pre>    package MyApp::failure;
    use custom::failures qw/foo::bar/;
</pre>
<p>This will define a failure class hierarchy under the calling package's namespace. The following diagram show the classes that will be created (arrows denote 'is-a' relationships):</p>

<pre>    MyApp::failure::foo::bar --&gt; failure::foo::bar
           |                        |
           V                        V
    MyApp::failure::foo      --&gt; failure::foo
           |                        |
           V                        V
    MyApp::failure           --&gt; failure
</pre>
<p>Alternatively, if you want a different namespace for the hierarchy, do it this way:</p>

<pre>    use custom::failures 'MyApp::Error' =&gt; [ 'foo::bar' ];
</pre>
<p>That will create the following classes and relationships:</p>

<pre>    MyApp::Error::foo::bar --&gt; failure::foo::bar
           |                        |
           V                        V
    MyApp::Error::foo      --&gt; failure::foo
           |                        |
           V                        V
    MyApp::Error           --&gt; failure
</pre>
<p>By having custom classes also inherit from a standard namespace, you can throw a custom error class that will still be caught in the standard namespace:</p>

<pre>    use Safe::Isa; # for $_isa
    try {
        MyApp::failure::foo::bar-&gt;throw;
    }
    catch {
        if ( $_-&gt;$_isa( &quot;failure::foo&quot; ) ) {
            # handle it here
        }
    };
</pre> <h3>Adding custom attributes</h3>
<p>Failure classes are implemented with Class::Tiny, so adding attributes is trivially easy:</p>

<pre>    package MyApp::failure;
    use custom::failures qw/foo::bar/;
    use Class::Tiny qw/user/;
</pre>
<p>This adds a &quot;user&quot; attribute to &quot;MyApp::failure&quot; and all its subclasses so it can be set in the argument to &quot;throw&quot;:</p>

<pre>    MyApp::failure::foo-&gt;throw( { msg =&gt; &quot;Ouch!&quot;, user =&gt; &quot;me&quot; } );
</pre>
<p>Be sure to load &quot;Class::Tiny&quot; <b>after</b> you load &quot;custom::failures&quot; so that your @ISA is already set up.</p> <h3>Overriding the &quot;message&quot; method</h3>
<p>Overriding &quot;message&quot; lets you modify how the error string is produced. The &quot;message&quot; method takes a string (typically just the &quot;msg&quot; field) and returns a string. It should not produce or append stack trace information. That is done during object stringification.</p>
<p>Call &quot;SUPER::message&quot; if you want the standard error text prepended (&quot;Caught $class: ...&quot;).</p>
<p>For example, if you want to use String::Flogger to render messages:</p>

<pre>    package MyApp::failure;
    use custom::failures qw/foo::bar/;
    use String::Flogger qw/flog/;
    sub message {
        my ( $self, $msg ) = @_;
        return $self-&gt;SUPER::message( flog($msg) );
    }
</pre>
<p>Then you can pass strings or array references or code references as the &quot;msg&quot; for &quot;throw&quot;:</p>

<pre>    MyApp::failure-&gt;throw( &quot;just a string&quot;               );
    MyApp::failure-&gt;throw( [ &quot;show some data %s&quot;, $ref ] );
    MyApp::failure-&gt;throw( sub { call_expensive_sub() }  );
</pre>
<p>Because the &quot;message&quot; method is only called during stringification (unless you call it yourself), the failure class type can be checked before any expensive rendering is done.</p> <h3>Overriding the &quot;throw&quot; method</h3>
<p>Overriding &quot;throw&quot; lets you modify the arguments you can provide or ensure that a trace is included. It can take whatever arguments you want and should call &quot;SUPER::throw&quot; with a hash reference to actually throw the error.</p>
<p>For example, to capture the filename associated with file errors:</p>

<pre>    package MyApp::failure;
    use custom::failures qw/file/;
    use Class::Tiny qw/filename/;
    sub throw {
        my ( $class, $msg, $file ) = @_;
        my $args = {
            msg =&gt; $msg,
            filename =&gt; $file,
            trace =&gt; failures-&gt;croak_trace,
        };
        $self-&gt;SUPER::throw( $args );
    }
    sub message {
        # do something with 'msg' and 'filename'
    }
</pre>
<p>Later you could use it like this:</p>

<pre>    MyApp::failure::file-&gt;throw( opening =&gt; $some_file );
</pre> <h3>Using BUILD</h3>
<p>&quot;Class::Tiny&quot; supports &quot;BUILD&quot;, so you can also use that to do things with failure objects when thrown. This example logs exceptions as they are built:</p>

<pre>    use Log::Any qw/$log/;
    sub BUILD {
        my ($self) = @_;
        $log-&gt;error( $self-&gt;message );
    }
</pre>
<p>By using &quot;message&quot; instead of stringifying $self, we log the message but not the trace (if any).</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
