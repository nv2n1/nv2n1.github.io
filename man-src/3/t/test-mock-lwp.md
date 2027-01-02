---
title: "Test::Mock::LWP(3)"
name: "test-mock-lwp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mock-lwp/"
description: "Test::Mock::LWP – Easy mocking of LWP packages"
---

<p>Test::Mock::LWP – Easy mocking of LWP packages</p> <h2>SYNOPSIS</h2>
<p>Make LWP packages to make testing easier.</p><pre><code>    use Test::Mock::LWP;
    # Setup fake response content and code
    $Mock_response-&gt;mock( content =&gt; sub { 'foo' } );
    $Mock_resp-&gt;mock( code =&gt; sub { 201 } );
    # Validate args passed to request constructor
    is_deeply $Mock_request-&gt;new_args, \@expected_args;
    
    # Validate request headers
    is_deeply [ $Mock_req-&gt;next_call ],
              [ 'header', [ 'Accept', 'text/plain' ] ];
    # Special User Agent Behaviour
    $Mock_ua-&gt;mock( request =&gt; sub { die 'foo' } );</code></pre><h2>DESCRIPTION</h2>
<p>This package arises from duplicating the same code to mock LWP et al in several different modules I've written. This version is very minimalist, but works for my needs so far. I'm very open to new suggestions and improvements.</p> <h2>EXPORTS</h2>
<p>The following variables are exported by default:</p>
<dl> 
<dt>$Mock_ua</dt> 
<dd>The mock LWP::UserAgent object - a Test::MockObject object</dd> 
<dt>$Mock_req, $Mock_request</dt> 
<dd>The mock HTTP::Request object - a Test::MockObject object</dd> 
<dt>$Mock_resp, $Mock_response</dt> 
<dd>The mock HTTP::Response object - a Test::MockObject object</dd>
</dl> <h2>AUTHOR</h2>
<p>Luke Closs, &quot;&lt;test-mock-lwp at 5thplane.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Mock-LWP&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Mock::LWP
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Mock-LWP&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Mock-LWP&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Mock-LWP&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Mock-LWP&gt;</p> </li>
</ul>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 Luke Closs, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
