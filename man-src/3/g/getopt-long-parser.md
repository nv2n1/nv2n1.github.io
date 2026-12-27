---
title: "Getopt::Long::Parser(3)"
name: "getopt-long-parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-long-parser/"
description: "Getopt::Long::Parser – Getopt::Long object-oriented interface"
---

<p>Getopt::Long::Parser – Getopt::Long object-oriented interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Long::Parser;
    my $p = Getopt::Long::Parser-&gt;new;
    $p-&gt;configure( %options );
    if ( $p-&gt;getoptions( @options ) ) { ... }
    if ( $p-&gt;getoptionsfromarray( \@array, @options ) ) { ... }</code></pre><p>Configuration options can be passed to the constructor:</p><pre><code>    my $p = Getopt::Long::Parser-&gt;new( config =&gt; [ %options ] );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Getopt::Long::Parser&quot; is an object-oriented interface to Getopt::Long. See its documentation for configuration and use.</p>
<p>Note that &quot;Getopt::Long&quot; and &quot;Getopt::Long::Parser&quot; are not object-oriented. &quot;Getopt::Long::Parser&quot; emulates an object-oriented interface, which should be okay for most purposes.</p> <h2>CONSTRUCTOR</h2>
<pre>    my $p = Getopt::Long::Parser-&gt;new( %options );
</pre>
<p>The constructor takes an optional hash with parameters.</p>
<dl> 
<dt>config</dt> 
<dd>An array reference with configuration settings. See &quot;Configuring Getopt::Long&quot; in Getopt::Long for all possible settings.</dd>
</dl> <h2>METHODS</h2>
<p>In the examples, $p is assumed to be the result of a call to the constructor.</p> <h3>configure</h3>
<pre>    $p-&gt;configure( %settings );
</pre>
<p>Update the current config settings. See &quot;Configuring Getopt::Long&quot; in Getopt::Long for all possible settings.</p> <h3>getoptionsfromarray</h3>
<pre>    my $res = $p-&gt;getoptionsfromarray( $aref, @opts );
</pre> <h3>getoptions</h3>
<pre>    my $res = $p-&gt;getoptions( @opts );
</pre>
<p>The same as &quot;getoptionsfromarray( \@ARGV, @opts )&quot;.</p> <h2>SEE ALSO</h2>
<p>Getopt::Long</p> <h2>AUTHOR</h2>
<p>Johan Vromans &lt;jvromans@squirrel.nl&gt;</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>This program is Copyright 1990,2015,2023 by Johan Vromans. This program is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
