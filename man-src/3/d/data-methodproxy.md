---
title: "Data::MethodProxy(3)"
name: "data-methodproxy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-methodproxy/"
description: "Data::MethodProxy – Inject dynamic data into static data."
---

<p>Data::MethodProxy – Inject dynamic data into static data.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::MethodProxy;
    
    my $mproxy = Data::MethodProxy-&gt;new();
    
    my $output = $mproxy-&gt;render({
        half_six =&gt; ['$proxy', 'main', 'half', 6],
    });
    # { half_six =&gt; 3 }
    
    sub half {
        my ($class, $number) = @_;
        return $number / 2;
    }</code></pre><h2>DESCRIPTION</h2>
<p>A method proxy is an array ref describing a class method to call and the arguments to pass to it. The first value of the array ref is the scalar $proxy, followed by a package name, then a subroutine name which must callable in the package, and a list of any subroutine arguments.</p>

<pre>    [ '$proxy', 'Foo::Bar', 'baz', 123, 4 ]
</pre>
<p>The above is saying, do this:</p>

<pre>    Foo::Bar-&gt;baz( 123, 4 );
</pre>
<p>The &quot;render&quot; method is the main entry point for replacing all found method proxies in an arbitrary data structure with the return value of calling the methods.</p> <h3>Example</h3>
<p>Consider this static YAML configuration:</p>

<pre>    ---
    db:
        dsn: DBI:mysql:database=foo
        username: bar
        password: abc123
</pre>
<p>Putting your database password inside of a configuration file is usually considered a bad practice. You can use a method proxy to get around this without jumping through a bunch of hoops:</p>

<pre>    ---
    db:
        dsn: DBI:mysql:database=foo
        username: bar
        password:
            - $proxy
            - MyApp::Config
            - get_db_password
            - foo-bar
</pre>
<p>When &quot;render&quot; is called on the above data structure it will see the method proxy and will replace the array ref with the return value of calling the method.</p>
<p>A method proxy, in Perl syntax, looks like this:</p>

<pre>    ['$proxy', $package, $method, @args]
</pre>
<p>The $proxy string can also be written as &amp;proxy. The above is then converted to a method call and replaced by the return value of the method call:</p>

<pre>    $package-&gt;$method( @args );
</pre>
<p>In the above database password example the method call would be this:</p>

<pre>    MyApp::Config-&gt;get_db_password( 'foo-bar' );
</pre>
<p>You'd still need to create a &quot;MyApp::Config&quot; package, and add a &quot;get_db_password&quot; method to it.</p> <h2>METHODS</h2> <h3>render</h3>
<pre>    my $output = $mproxy-&gt;render( $input );
</pre>
<p>Traverses the supplied data looking for method proxies, calling them, and replacing them with the return value of the method call. Any value may be passed, such as a hash ref, an array ref, a method proxy, an object, a scalar, etc. Array and hash refs will be recursively searched for method proxies.</p>
<p>If a circular reference is detected an error will be thrown.</p> <h3>call</h3>
<pre>    my $return = $mproxy-&gt;call( ['$proxy', $package, $method, @args] );
</pre>
<p>Calls the method proxy and returns its return.</p> <h3>is_valid</h3>
<pre>    die unless $mproxy-&gt;is_valid( ... );
</pre>
<p>Returns true if the passed value looks like a method proxy.</p> <h3>is_callable</h3>
<pre>    die unless $mproxy-&gt;is_callable( ... );
</pre>
<p>Returns true if the passed value looks like a method proxy, and has a package and method which exist.</p> <h2>SUPPORT</h2>
<p>Please submit bugs and feature requests to the Data-MethodProxy GitHub issue tracker:</p>
<p>&lt;https://github.com/bluefeet/Data-MethodProxy/issues&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to ZipRecruiter &lt;https://www.ziprecruiter.com/&gt; for encouraging their employees to contribute back to the open source ecosystem. Without their dedication to quality software development this distribution would not exist.</p> <h2>AUTHORS</h2>
<pre>    Aran Clary Deltac &lt;bluefeet@gmail.com&gt;
</pre> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
