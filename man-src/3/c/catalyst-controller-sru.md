---
title: "Catalyst::Controller::SRU(3)"
name: "catalyst-controller-sru"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-controller-sru/"
description: "Catalyst::Controller::SRU – Dispatch SRU methods with Catalyst"
---

<p>Catalyst::Controller::SRU – Dispatch SRU methods with Catalyst</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Controller::SRU;
    # use it as a base controller
    use base qw( Catalyst::Controller::SRU );
        
    # explain, scan and searchretrieve methods
    sub explain {
        my ( $self, $c,
            $sru_request,  # ISA SRU::Request::Explain
            $sru_response, # ISA SRU::Response::Explain 
        ) = @_;
    }
    
    sub scan {
        my ( $self, $c,
            $sru_request,  # ISA SRU::Request::Scan
            $sru_response, # ISA SRU::Response::Scan
            $cql,          # ISA CQL::Parser root node
        ) = @_;
    }
    
    sub searchRetrieve {
        my ( $self, $c,
            $sru_request,  # ISA SRU::Request::SearchRetrieve
            $sru_response, # ISA SRU::Response::SearchRetrieve
            $cql,          # ISA CQL::Parser root node
        ) = @_;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module allows your controller class to dispatch SRU actions (&quot;explain&quot;, &quot;scan&quot;, and &quot;searchRetrieve&quot;) from its own class.</p> <h2>METHODS</h2> <h3>index : Private</h3>
<p>This method will create an SRU request, response and possibly a CQL object based on the type of SRU request it finds. It will then pass the data over to your customized method.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>SRU</li>
</ul> <h2>AUTHORS</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
