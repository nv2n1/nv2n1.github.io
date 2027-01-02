---
title: "SRU::Server(3)"
name: "sru-server"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-server/"
description: "SRU::Server – Respond to SRU requests via CGI::Application"
---

<p>SRU::Server – Respond to SRU requests via CGI::Application</p> <h2>SYNOPSIS</h2>
<pre><code>    package MySRU;
    use base qw( SRU::Server );
    sub explain {
        my $self = shift;
        # $self-&gt;request isa SRU::Request::Explain
        # $self-&gt;response isa SRU::Response::Explain
    }
    sub scan {
        my $self = shift;
        # $self-&gt;request isa SRU::Request::Scan
        # $self-&gt;response isa SRU::Response::Scan
        # $self-&gt;cql is the root node of a CQL::Parser-parsed query
    }
    sub searchRetrieve {
        my $self = shift;
        # $self-&gt;request isa SRU::Request::SearchRetrieve
        # $self-&gt;response isa SRU::Response::SearchRetrieve
        # $self-&gt;cql is the root node of a CQL::Parser-parsed query
    }
    package main;
    MySRU-&gt;new-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This module brings together all of the SRU verbs (explain, scan and searchRetrieve) under a sub-classable object based on CGI::Application.</p> <h2>METHODS</h2> <h3>explain</h3>
<p>This method is used to return an explain response. It is the default method.</p> <h3>scan</h3>
<p>This method returns a scan response.</p> <h3>searchRetrieve</h3>
<p>This method returns a searchRetrieve response.</p> <h2>CGI::APPLICATION METHODS</h2> <h3>setup</h3>
<p>Sets the &quot;run_modes&quot;, &quot;mode_param&quot; and the default runmode (explain).</p> <h3>cgiapp_prerun</h3>
<p>Parses the incoming SRU request and if needed, checks the CQL query.</p> <h3>cgiapp_postrun</h3>
<p>Sets the content type (text/xml) and serializes the response.</p> <h3>error_mode</h3>
<p>Stub error runmode.</p> <h2>AUTHORS</h2>
<ul> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li> <li>Ed Summers &lt;ehs@pobox.com&gt;</li> <li>Jakob Voss &lt;voss@gbv.de&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
