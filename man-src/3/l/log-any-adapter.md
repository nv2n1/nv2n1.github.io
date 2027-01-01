---
title: "Log::Any::Adapter(3)"
name: "log-any-adapter"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter/"
description: "Log::Any::Adapter – Tell Log::Any where to send its logs"
---

<p>Log::Any::Adapter – Tell Log::Any where to send its logs</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>    # Log to a file, or stdout, or stderr for all categories
    #
    use Log::Any::Adapter ('File', '/path/to/file.log');
    use Log::Any::Adapter ('Stdout');
    use Log::Any::Adapter ('Stderr');
    # Use Log::Log4perl for all categories
    #
    Log::Log4perl::init('/etc/log4perl.conf');
    Log::Any::Adapter-&gt;set('Log4perl');
    # Use Log::Dispatch for Foo::Baz
    #
    use Log::Dispatch;
    my $log = Log::Dispatch-&gt;new(outputs =&gt; [[ ... ]]);
    Log::Any::Adapter-&gt;set( { category =&gt; 'Foo::Baz' },
        'Dispatch', dispatcher =&gt; $log );
    # Use Log::Dispatch::Config for Foo::Baz and its subcategories
    #
    use Log::Dispatch::Config;
    Log::Dispatch::Config-&gt;configure('/path/to/log.conf');
    Log::Any::Adapter-&gt;set(
        { category =&gt; qr/^Foo::Baz/ },
        'Dispatch', dispatcher =&gt; Log::Dispatch::Config-&gt;instance() );
    # Use your own adapter for all categories
    #
    Log::Any::Adapter-&gt;set('+My::Log::Any::Adapter', ...);</code></pre><h2>DESCRIPTION</h2>
<p>Log::Any::Adapter connects log producers and log consumers. Its methods instantiate a logging adapter (a subclass of Log::Any::Adapter::Base) and route log messages from one or more categories to it.</p> <h2>ADAPTERS</h2>
<p>In order to use a logging mechanism with &quot;Log::Any&quot;, there needs to be an adapter class for it. Typically this is named Log::Any::Adapter::<i>something</i>.</p> <h3>Adapters in this distribution</h3>
<p>Three basic adapters come with this distribution -- Log::Any::Adapter::File, Log::Any::Adapter::Stdout and Log::Any::Adapter::Stderr:</p>

<pre>    use Log::Any::Adapter ('File', '/path/to/file.log');
    use Log::Any::Adapter ('Stdout');
    use Log::Any::Adapter ('Stderr');
    # or
    use Log::Any::Adapter;
    Log::Any::Adapter-&gt;set('File', '/path/to/file.log');
    Log::Any::Adapter-&gt;set('Stdout');
    Log::Any::Adapter-&gt;set('Stderr');
</pre>
<p>All of them simply output the message and newline to the specified destination; a datestamp prefix is added in the &quot;File&quot; case. For anything more complex you'll want to use a more robust adapter from CPAN.</p> <h3>Adapters on CPAN</h3>
<p>A sampling of adapters available on CPAN as of this writing:</p>
<ul> <li>Log::Any::Adapter::Log4perl</li> <li>Log::Any::Adapter::Dispatch</li> <li>Log::Any::Adapter::FileHandle</li> <li>Log::Any::Adapter::Syslog</li>
</ul>
<p>You may find other adapters on CPAN by searching for &quot;Log::Any::Adapter&quot;, or create your own adapter. See Log::Any::Adapter::Development for more information on the latter.</p> <h2>SETTING AND REMOVING ADAPTERS</h2>
<dl> 
<dt>Log::Any::Adapter-&gt;set ([options, ]adapter_name, adapter_params...)</dt> 
<dd>This method sets the adapter to use for all log categories, or for a particular set of categories. <p><i>adapter_name</i> is the name of an adapter. It is automatically prepended with &quot;Log::Any::Adapter::&quot;. If instead you want to pass the full name of an adapter, prefix it with a &quot;+&quot;. e.g.</p>  <pre>    # Use My::Adapter class
    Log::Any::Adapter-&gt;set('+My::Adapter', arg =&gt; $value);
    </pre> <p><i>adapter_params</i> are passed along to the adapter constructor. See the documentation for the individual adapter classes for more information.</p> <p>An optional hash of <i>options</i> may be passed as the first argument. Options are:</p> </dd>
</dl> <dl> 
<dt>category</dt> 
<dd>A string containing a category name, or a regex (created with &quot;qr//&quot;) matching multiple categories. If not specified, all categories will be routed to the adapter.</dd> 
<dt>lexically</dt> 
<dd>A reference to a lexical variable. When the variable goes out of scope, the adapter setting will be removed. e.g.  <pre>    {
        Log::Any::Adapter-&gt;set({lexically =&gt; \my $lex}, ...);
        # in effect here
        ...
    }
    # no longer in effect here
    </pre> </dd>
</dl> <p>&quot;set&quot; returns an entry object, which can be passed to &quot;remove&quot;. If you call &quot;set&quot; repeatedly without calling &quot;remove&quot; you will leak memory. For most programs that set an adapter once until the end of the program, this shouldn't matter.</p> <dl> 
<dt>use Log::Any::Adapter (...)</dt> 
<dd>If you pass arguments to &quot;use Log::Any::Adapter&quot;, it calls &quot;Log::Any::Adapter-&gt;set&quot; with those arguments.</dd> 
<dt>Log::Any::Adapter-&gt;remove (entry)</dt> 
<dd>Remove an <i>entry</i> previously returned by &quot;set&quot;.</dd>
</dl> <h2>USING MORE THAN ONE ADAPTER</h2>
<p>&quot;Log::Any&quot; maintains a stack of entries created via &quot;set&quot;. If you call &quot;set&quot; repeatedly, you will leak memory unless you do one of the following:</p>
<p>When getting a logger for a particular category, &quot;Log::Any&quot; will work its way down the stack and use the first matching entry.</p>
<p>Whenever the stack changes, any &quot;Log::Any&quot; loggers that have previously been created will automatically adjust to the new stack. For example:</p>

<pre>    my $log = Log::Any-&gt;get_logger();
    $log-&gt;error(&quot;aiggh!&quot;);   # this goes nowhere
    ...
    {
        Log::Any::Adapter-&gt;set({ lexically =&gt; \my $lex }, 'Log4perl');
        $log-&gt;error(&quot;aiggh!&quot;);   # this goes to log4perl
        ...
    }
    $log-&gt;error(&quot;aiggh!&quot;);   # this goes nowhere again
</pre> <h2>BUILDING ON THE Log::Any BACKEND</h2>
<dl> 
<dt>get</dt> 
<dd> <pre>  my $adapter= Log::Any::Adapter-&gt;get($category);
    </pre> <p>The primary intended way to extend the producing-side of Log::Any is with a custom Log::Any::Proxy class. However, for special logging scenarios you might also just want access to the adapter for a given category. The API of an adapter object is described in Log::Any::Adapter::Development. Beware that adapter objects can be &quot;rewritten&quot; on the fly, so any conditional behavior you write depending on the capabilities of an adapter must be re-checked every time you access the adapter.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Log::Any</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
