---
title: "POE::Filter::IRCD(3)"
name: "poe-filter-ircd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-ircd/"
description: "POE::Filter::IRCD – A POE-based parser for the IRC protocol"
---

<p>POE::Filter::IRCD – A POE-based parser for the IRC protocol</p> <h2>VERSION</h2>
<p>version 2.44</p> <h2>SYNOPSIS</h2>
<pre><code>    use POE::Filter::IRCD;
    my $filter = POE::Filter::IRCD-&gt;new( debug =&gt; 1, colonify =&gt; 0 );
    my $arrayref = $filter-&gt;get( [ $hashref ] );
    my $arrayref2 = $filter-&gt;put( $arrayref );
    use POE qw(Filter::Stackable Filter::Line Filter::IRCD);
    my ($filter) = POE::Filter::Stackable-&gt;new();
    $filter-&gt;push( POE::Filter::Line-&gt;new( InputRegexp =&gt; '\015?\012', OutputLiteral =&gt; "\015\012" ),
                   POE::Filter::IRCD-&gt;new(), );</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::IRCD provides a convenient way of parsing and creating IRC protocol lines. It provides the parsing engine for POE::Component::Server::IRC and POE::Component::IRC. A standalone version exists as Parse::IRC.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new POE::Filter::IRCD object. Takes two optional arguments:  <pre>  'debug', which will print all lines received to STDERR;
  'colonify', set to 1 to force the filter to always colonify the last param passed in a put(),
              default is 0. See below for more detail.
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;get_one_start&quot;</dt> 
 
<dt>&quot;get_one&quot;</dt> 
 
<dt>&quot;get_pending&quot;</dt> 
 
<dt>&quot;get&quot;</dt> 
<dd>Takes an arrayref which is contains lines of IRC formatted input. Returns an arrayref of hashrefs which represents the lines. The hashref contains the following fields:  <pre>  prefix
  command
  params ( this is an arrayref )
  raw_line
    </pre> <p>For example, if the filter receives the following line, the following hashref is produced:</p>  <pre>  LINE: ':moo.server.net 001 lamebot :Welcome to the IRC network lamebot'
  HASHREF: {
                prefix   =&gt; ':moo.server.net',
                command  =&gt; '001',
                params   =&gt; [ 'lamebot', 'Welcome to the IRC network lamebot' ],
                raw_line =&gt; ':moo.server.net 001 lamebot :Welcome to the IRC network lamebot',
           }
    </pre> </dd> 
<dt>&quot;put&quot;</dt> 
<dd>Takes an arrayref containing hashrefs of IRC data and returns an arrayref containing IRC formatted lines. Optionally, one can specify 'colonify' to override the global colonification option. eg.  <pre>  $hashref = {
                command =&gt; 'PRIVMSG',
                prefix =&gt; 'FooBar!foobar@foobar.com',
                params =&gt; [ '#foobar', 'boo!' ],
                colonify =&gt; 1, # Override the global colonify option for this record only.
              };
  $filter-&gt;put( [ $hashref ] );
    </pre> </dd> 
<dt>&quot;clone&quot;</dt> 
<dd>Makes a copy of the filter, and clears the copy's buffer.</dd> 
<dt>&quot;debug&quot;</dt> 
<dd>With a true or false argument, enables or disables debug output respectively. Without an argument the behaviour is to toggle the debug status.</dd>
</dl> <h2>SEE ALSO</h2>
<p>POE</p>
<p>POE::Filter</p>
<p>POE::Filter::Stackable</p>
<p>POE::Component::Server::IRC</p>
<p>POE::Component::IRC</p>
<p>Parse::IRC</p> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Chris Williams and Jonathan Steinert.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
