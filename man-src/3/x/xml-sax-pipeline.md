---
title: "XML::SAX::Pipeline(3)"
name: "xml-sax-pipeline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-pipeline/"
description: "XML::SAX::Pipeline – Manage a linear pipeline of SAX processors"
---

<p>XML::SAX::Pipeline – Manage a linear pipeline of SAX processors</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::SAX::Machines qw( Pipeline );   ## Most common way
    use XML::Fitler::Foo;
    my $m = Pipeline(
        XML::Filter::Foo-&gt;new,  ## Create it manually
        "XML::Filter::Bar",     ## Or let Pipeline load &amp; create it
        "XML::Filter::Baz",
        {
            ## Normal options
            Handler =&gt; $h,
        }
    );
    ## To choose the default parser automatically if XML::Filter::Foo
    ## does not implement a parse_file method, just pretend the Pipeline
    ## is a parser:
    $m-&gt;parse_file( "blah" );
    ## To feed the pipeline from an upstream processor, treat it like
    ## any other SAX filter:
    my $p = Some::SAX::Generator-&gt;new( Handler =&gt; $m );
    ## To read a file or the output from a subprocess:
    my $m = Pipeline( "&lt;infile.txt" );
    my $m = Pipeline( "spew_xml |" );
    ## To send output to a file handle, file, or process:
    my $m = Pipeline( ...,  \*STDOUT );
    my $m = Pipeline( ..., "&gt;outfile.txt" );
    my $m = Pipeline( ..., "| xmllint --format -" );</code></pre><h2>DESCRIPTION</h2>
<p>An XML::SAX::Pipeline is a linear sequence SAX processors. Events passed to the pipeline are received by the &quot;Intake&quot; end of the pipeline and the last filter to process events in the pipeline passes the events out the &quot;Exhaust&quot; to the filter set as the pipeline's handler:</p>

<pre>   +-----------------------------------------------------------+
   |                 An XML:SAX::Pipeline                      |
   |    Intake                                                 |
   |   +---------+    +---------+         +---------+  Exhaust |
 --+--&gt;| Stage_0 |---&gt;| Stage_1 |--&gt;...--&gt;| Stage_N |----------+-----&gt;
   |   +---------+    +---------+         +---------+          |
   +-----------------------------------------------------------+
</pre>
<p>As with all SAX machines, a pipeline can also create an ad hoc parser (using XML::SAX::ParserFactory) if you ask it to parse something and the first SAX processer in the pipeline can't handle a parse request:</p>

<pre>   +-------------------------------------------------------+
   |                 An XML:SAX::Pipeline                  |
   |                 Intake                                |
   | +--------+   +---------+         +---------+  Exhaust |
   | | Parser |--&gt;| Stage_0 |--&gt;...--&gt;| Stage_N |----------+-----&gt;
   | +--------+   +---------+         +---------+          |
   +-------------------------------------------------------+
</pre>
<p>or if you specify an input file like so:</p>

<pre>   my $m = Pipeline(qw(
       &lt;input_file.xml
       XML::Filter::Bar
       XML::Filter::Baz
   ));
</pre>
<p>Pipelines (and machines) can also create ad hoc XML::SAX::Writer instances when you specify an output file handle (as shown in the SYNOPSIS) or an output file:</p>

<pre>   my $m = Pipeline(qw(
       XML::Filter::Bar
       XML::Filter::Baz
       &gt;output_file.xml
   ));
</pre>
<p>And, thanks to Perl's magic open (see perlopentut), you can read and write from processes:</p>

<pre>   my $m = Pipeline(
       &quot;gen_xml.pl |&quot;,
       &quot;XML::Filter::Bar&quot;,
       &quot;XML::Filter::Baz&quot;,
       &quot;| consume_xml.pl&quot;,
   );
</pre>
<p>This can be used with an XML::SAX::Tap to place a handy debugging tap in a pipeline (or other machine):</p>

<pre>   my $m = Pipeline(
       &quot;&lt;input_file.xml&quot;
       &quot;XML::Filter::Bar&quot;,
       Tap( &quot;| xmllint --format -&quot; ),
       &quot;XML::Filter::Baz&quot;,
       &quot;&gt;output_file.xml&quot;,
   );
</pre> <h2>NAME</h2>
<p>XML::SAX::Pipeline - Manage a linear pipeline of SAX processors</p> <h2>METHODS</h2>
<p>See XML::SAX::Machine for most of the methods.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $pipeline = XML::SAX::Pipeline-&gt;new( @processors, \%options );
    </pre> <p>Creates a pipeline and links all of the given processors together. Longhand for <b>Pipeline()</b>.</p> </dd>
</dl> <h2>AUTHOR</h2>
<pre>    Barrie Slaymaker &lt;barries@slaysys.com&gt;
</pre> <h2>COPYRIGHT</h2>
<pre>    Copyright 2002, Barrie Slaymaker, All Rights Reserved.
</pre>
<p>You may use this module under the terms of the Artistic, GNU Public, or BSD licenses, your choice.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
