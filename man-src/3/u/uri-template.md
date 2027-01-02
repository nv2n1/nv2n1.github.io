---
title: "URI::Template(3)"
name: "uri-template"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-template/"
description: "URI::Template – Object for handling URI templates (RFC 6570)"
---

<p>URI::Template – Object for handling URI templates (RFC 6570)</p> <h2>SYNOPSIS</h2>
<pre><code>    use URI::Template;
   
    my $template = URI::Template-&gt;new( 'http://example.com/{x}' );
    my $uri      = $template-&gt;process( x =&gt; 'y' );
    
    # or
    
    my $template = URI::Template-&gt;new();
    $template-&gt;template( 'http://example.com/{x}' );
    my $uri      = $template-&gt;process( x =&gt; 'y' );
    
    # uri is a URI object with value 'http://example.com/y'</code></pre><p>or</p><pre><code>    use URI::Template ':template_process'
    
    my $uri = template_process ( 'http://example.com/{x}', x =&gt; 'y' );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a wrapper around URI templates as described in RFC 6570: &lt;http://tools.ietf.org/html/rfc6570&gt;.</p> <h2>INSTALLATION</h2>
<pre>    perl Makefile.PL
    make
    make test
    make install
</pre> <h2>METHODS</h2> <h3>new( $template )</h3>
<p>Creates a new URI::Template instance with the template passed in as the first parameter (optional).</p> <h3>template( $template )</h3>
<p>This method returns the original template string. If provided, it will also set and parse a new template string.</p> <h3>variables</h3>
<p>Returns an array of unique variable names found in the template (in the order of appearance).</p> <h3>expansions</h3>
<p>This method returns an list of expansions found in the template. Currently, these are just coderefs. In the future, they will be more interesting.</p> <h3>process( \%vars )</h3>
<p>Given a list of key-value pairs or an array ref of values (for positional substitution), it will URI escape the values and substitute them in to the template. Returns a URI object.</p> <h3>process_to_string( \%vars )</h3>
<p>Processes input like the &quot;process&quot; method, but doesn't inflate the result to a URI object.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>template_process( $template =&gt; \%vars )</h3>
<p>This is the same as &quot;URI::Template-&gt;new($template)-&gt;process(\%vars)&quot; But shorter, and usefull for quick and easy genrating a nice URI form parameters.</p>
<p>Returns an URI object</p> <h3>template_process_as_string( $template =&gt; \%vars )</h3>
<p>Same as above, but obviously, returns a string.</p> <h2>AUTHORS</h2>
<ul> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li> <li>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTERS</h2>
<dl> 
<dt>•</dt> 
<dd>Theo van Hoesel &lt;Th.J.v.Hoesel@THEMA-MEDIA.nl&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2018 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
