---
title: "Test::Reporter::Transport(3)"
name: "test-reporter-transport"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-reporter-transport/"
description: "Test::Reporter::Transport – base class for Test::Reporter transports"
---

<p>Test::Reporter::Transport – base class for Test::Reporter transports</p> <h2>VERSION</h2>
<p>version 1.62</p> <h2>SYNOPSIS</h2>
<pre><code>    # Defines API that must be implemented by subclasses
    my $sender = Test::Reporter::Transport::Subclass-&gt;new( @args );
    $sender-&gt;send( $report )</code></pre><h2>DESCRIPTION</h2>
<p>Transport subclasses provide the means by which CPAN Testers reports are transmitted to the CPAN Testers mailing list.</p>
<p>This module is an abstract base class that define an API for Test::Reporter::Transport subclasses. Individual subclasses MUST implement the methods described below.</p> <h2>USAGE</h2>
<p>A transport method is specified to Test::Reporter using the &quot;transport&quot; option. The &quot;transport&quot; option expects just the module &quot;suffix&quot; that follows &quot;Test::Reporter::Transport&quot;. For example:</p>

<pre>    # use Test::Reporter::Transport::Null for transport
    my $report = Test::Reporter-&gt;new(
        transport =&gt; 'Null'
    );
</pre>
<p>Configuration of the transport is specified with the &quot;transport_args&quot; option:</p>

<pre>    my $report = Test::Reporter-&gt;new(
        transport =&gt; 'File',
        transport_args =&gt; [ dir =&gt; '/tmp' ],
    );
</pre>
<p>These may also be specified with the &quot;transport&quot; or &quot;transport_args&quot; methods:</p>

<pre>    $report-&gt;transport_args( dir =&gt; '/tmp' );
</pre>
<p>These may also be combined in the &quot;transport&quot; method itself:</p>

<pre>    $report-&gt;transport( 'File', dir =&gt; '/tmp' );
</pre> <h2>METHODS</h2>
<p>The terms 'may', 'must', 'should', etc. used below have their usual RFC meanings.</p> <h3>new</h3>
<pre>    my $sender = $subclass-&gt;new( @args );
</pre>
<p>The &quot;new&quot; method is the object constructor. It MAY take a list of any necessary configuration options. It MUST return a transport object if one is successfully created or undef if the object can not be created.</p> <h3>send</h3>
<pre>    $sender-&gt;send( $report );
</pre>
<p>The &quot;send&quot; method MUST take a Test::Reporter object as its only argument. It MUST return true if the report is successfully sent. It SHOULD die with a message describing the failure if a report cannot be sent. It MUST NOT return a true value if the report cannot be sent.</p> <h2>AUTHORS</h2>
<ul> <li>Adam J. Foxson &lt;afoxson@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Kirrily &quot;Skud&quot; Robert &lt;skud@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Richard Soderberg &lt;rsod@cpan.org&gt;</li> <li>Kurt Starsinic &lt;Kurt.Starsinic@isinet.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Authors and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
