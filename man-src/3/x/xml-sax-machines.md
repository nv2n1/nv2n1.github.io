---
title: "XML::SAX::Machines(3)"
name: "xml-sax-machines"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-machines/"
description: "XML::SAX::Machines – manage collections of SAX processors"
---

<p>XML::SAX::Machines – manage collections of SAX processors</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::SAX::Machines qw( :all );
    my $m = Pipeline(
        "My::Filter1",   ## My::Filter1 autoloaded in Pipeline()
        "My::Filter2",   ## My::Filter2     "       "      "
        \*STDOUT,        ## XML::SAX::Writer also loaded
    );
    $m-&gt;parse_uri( $uri ); ## A parser is autoloaded via
                           ## XML::SAX::ParserFactory if
                           ## My::Filter1 isn't a parser.
    ## To import only individual machines:
    use XML::SAX::Machines qw( Manifold );
    ## Here's a multi-pass machine that reads one document, runs
    ## it through 5 filtering channels (one channel at a time) and
    ## reassembles it in to a single document.
    my $m = Manifold(
        "My::TableOfContentsExtractor",
        "My::AbstractExtractor",
        "My::BodyFitler",
        "My::EndNotesFilter",
        "My::IndexFilter",
    );
    $m-&gt;parse_string( $doc );</code></pre><h2>DESCRIPTION</h2>
<p>SAX machines are a way to gather and manage SAX processors without going nuts. Or at least without going completely nuts. Individual machines can also be like SAX processors; they don't need to parse or write anything:</p>

<pre>   my $w = XML::SAX::Writer-&gt;new( Output =&gt; \*STDOUT );
   my $m = Pipeline( &quot;My::Filter1&quot;, &quot;My::Filter2&quot;, { Handler =&gt; $w } );
   my $p = XML::SAX::ParserFactory-&gt;new( handler =&gt; $p );
</pre>
<p>More documentation to come; see XML::SAX::Pipeline, XML::SAX::Manifold, and XML::SAX::Machine for now.</p>
<p>Here are the machines this module knows about:</p>

<pre>    ByRecord  Record oriented processing of documents.
              L&lt;XML::SAX::ByRecord&gt;
    Machine   Generic &quot;directed graph of SAX processors&quot; machines.
              L&lt;XML::SAX::Machine&gt;
    Manifold  Multipass document processing
              L&lt;XML::SAX::Manifold&gt;
    Pipeline  A linear sequence of SAX processors
              L&lt;XML::SAX::Pipeline&gt;
    Tap       An insertable pass through that examines the
              events without altering them using SAX processors.
              L&lt;XML::SAX::Tap&gt;
</pre> <h3>Config file</h3>
<p>As mentioned in &quot;LIMITATIONS&quot;, you might occasionally need to edit the config file to tell XML::SAX::Machine how to handle a particular SAX processor (SAX processors use a wide variety of API conventions).</p>
<p>The config file is a the Perl module XML::SAX::Machines::SiteConfig, which contains a Perl data structure like:</p>

<pre>    package XML::SAX::Machines::SiteConfig;
    $ProcessorClassOptions = {
        &quot;XML::Filter::Tee&quot; =&gt; {
            ConstructWithHashedOptions =&gt; 1,
        },
    };
</pre>
<p>So far $Processors is the only available configuration structure. It contains a list of SAX processors with known special needs.</p>
<p>Also, so far the only special need is the ConstructWithHashes option which tells XML::SAX::Machine to construct such classes like:</p>

<pre>    XML::Filter::Tee-&gt;new(
        { Handler =&gt; $h }
    );
</pre>
<p>instead of</p>

<pre>    XML::Filter::Tee-&gt;new( Handler =&gt; $h );
</pre>
<p><b>WARNING</b> If you modify anything, apply your changes in a new file created from XML::SAX::Machines::SiteConfig.pm. On Debian systems, this should be placed in /etc/perl so that it is not overwritten during upgrade. Do not alter XML::SAX::Machines::ConfigDefaults.pm or you will lose your changes when you upgrade.</p>
<p>TODO: Allow per-app and per-machine overrides of options. When needed.</p> <h2>NAME</h2>
<pre>    XML::SAX::Machines - manage collections of SAX processors
</pre> <h2>AUTHORS</h2>
<p>Barrie Slaymaker</p> <h2>LICENCE</h2>
<p>Copyright 2002-2009 by Barrie Slaymaker.</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
