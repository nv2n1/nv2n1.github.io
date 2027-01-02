---
title: "XML::SAX::Machine(3)"
name: "xml-sax-machine"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-machine/"
description: "XML::SAX::Machine – Manage a collection of SAX processors"
---

<p>XML::SAX::Machine – Manage a collection of SAX processors</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    ## Note: See XML::SAX::Pipeline and XML::SAX::Machines first,
    ## this is the gory, detailed interface.
    use My::SAX::Machines qw( Machine );
    use My::SAX::Filter2;
    use My::SAX::Filter3;
    my $filter3 = My::SAX::Filter3-&gt;new;
    ## A simple pipeline.  My::SAX::Filter1 will be autoloaded.
    my $m = Machine(
        #
        # Name   =&gt; Class/object            =&gt; handler(s)
        #
        [ Intake =&gt; "My::SAX::Filter1"      =&gt; "B"        ],
        [ B      =&gt; My::SAX::Filter2-&gt;new() =&gt; "C"        ],
        [ C      =&gt; $filter3                =&gt; "D"        ],
        [ D      =&gt; \*STDOUT                              ],
    );
    ## A parser will be created unless My::SAX::Filter1 can parse_file
    $m-&gt;parse_file( "foo.revml" );
    my $m = Machine(
        [ Intake   =&gt; "My::SAX::Filter1"  =&gt; qw( Tee     ) ],
        [ Tee      =&gt; "XML::Filter::SAXT" =&gt; qw( Foo Bar ) ],
        [ Foo      =&gt; "My::SAX::Filter2"  =&gt; qw( Out1    ) ],
        [ Out1     =&gt; \$log                                ],
        [ Bar      =&gt; "My::SAX::Filter3"  =&gt; qw( Exhaust ) ],
    );</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: This API is alpha!!! It <i>will</i> be changing.</p>
<p>A generic SAX machine (an instance of XML::SAX::Machine) is a container of SAX processors (referred to as &quot;parts&quot;) connected in arbitrary ways.</p>
<p>Each parameter to &quot;Machine()&quot; (or &quot;XML::SAX::Machine-&quot;<b>new()</b>&gt;) represents one top level part of the machine. Each part has a name, a processor, and one or more handlers (usually specified by name, as shown in the SYNOPSIS).</p>
<p>Since SAX machines may be passed in as single top level parts, you can also create nested, complex machines ($filter3 in the SYNOPSIS could be a Pipeline, for example).</p>
<p>A SAX machines can act as a normal SAX processors by connecting them to other SAX processors:</p>

<pre>    my $w = My::Writer-&gt;new();
    my $m = Machine( ...., { Handler =&gt; $w } );
    my $g = My::Parser-&gt;new( Handler =&gt; $w );
</pre> <h3>Part Names</h3>
<p>Although it's not required, each part in a machine can be named. This is useful for retrieving and manipulating the parts (see &quot;part&quot;, for instance), and for debugging, since debugging output (see &quot;trace_parts&quot; and &quot;trace_all_parts&quot;) includes the names.</p>
<p>Part names must be valid Perl subroutine names, beginning with an uppercase character. This is to allow convenience part accessors methods like</p>

<pre>    $c = $m-&gt;NameOfAFilter;
</pre>
<p>to work without ever colliding with the name of a method (all method names are completely lower case). Only filters named like this can be accessed using the magical accessor functions.</p> <h3>Reserved Names: Intake and Exhaust</h3>
<p>The names c&lt;Intake&gt; and &quot;Exhaust&quot; are reserved. &quot;Intake&quot; refers to the first part in the processing chain. This is not necessarily the first part in the constructor list, just the first part to receive external events.</p>
<p>&quot;Exhaust&quot; refers to the output of the machine; no part may be named &quot;Exhaust&quot;, and any parts with a handler named &quot;Exhaust&quot; will deliver their output to the machine's handler. Normally, only one part should deliver it's output to the Exhaust port.</p>
<p>Calling $m-&gt;<b>set_handler()</b> alters the Exhaust port, assuming any processors pointing to the &quot;Exhaust&quot; provide a &quot;set_handler()&quot; method like XML::SAX::Base's.</p>
<p>&quot;Intake&quot; and &quot;Exhaust&quot; are usually assigned automatically by single-purpose machines like XML::SAX::Pipeline and XML::SAX::Manifold.</p> <h3>SAX Processor Support</h3>
<p>The XML::SAX::Machine class is very agnostic about what SAX processors it supports; about the only constraint is that it must be a blessed reference (of any type) that does not happen to be a Perl IO::Handle (which are assumed to be input or output filehandles).</p>
<p>The major constraint placed on SAX processors is that they must provide either a &quot;set_handler&quot; or &quot;set_handlers&quot; method (depending on how many handlers a processor can feed) to allow the SAX::Machine to disconnect and reconnect them. Luckily, this is true of almost any processor derived from XML::SAX::Base. Unfortunately, many SAX older (SAX1) processors do not meet this requirement; they assume that SAX processors will only ever be connected together using their constructors.</p> <h3>Connections</h3>
<p>SAX machines allow you to connect the parts however you like; each part is given a name and a list of named handlers to feed. The number of handlers a part is allowed depends on the part; most filters only allow once downstream handler, but filters like XML::Filter::SAXT and XML::Filter::Distributor are meant to feed multiple handlers.</p>
<p>Parts may not be connected in loops (&quot;cycles&quot; in graph theory terms). The machines specified by:</p>

<pre>    [ A =&gt; &quot;Foo&quot; =&gt; &quot;A&quot; ],  ## Illegal!
</pre>
<p>and</p>

<pre>    [ A =&gt; &quot;Foo&quot; =&gt; &quot;B&quot; ],  ## Illegal!
    [ B =&gt; &quot;Foo&quot; =&gt; &quot;A&quot; ],
</pre>
<p>. Configuring a machine this way would cause events to flow in an infinite loop, and/or cause the first processor in the cycle to start receiving events from the end of the cycle before the input document was complete. Besides, it's not a very useful topology :).</p>
<p>SAX machines detect loops at construction time.</p> <h2>NAME</h2>
<pre>    XML::SAX::Machine - Manage a collection of SAX processors
</pre> <h2>API</h2> <h3>Public Methods</h3>
<p>These methods are meant to be used by users of SAX machines.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>    my $m = $self-&gt;new( @machine_spec, \%options );
    </pre> <p>Creates $self using %options, and compiles the machine spec. This is the longhand form of &quot;Machines( ... )&quot;.</p> </dd> 
<dt>find_part</dt> 
<dd>Gets a part contained by this machine by name, number or object reference:  <pre>    $c = $m-&gt;find_part( $name );
    $c = $m-&gt;find_part( $number );
    $c = $m-&gt;find_part( $obj );    ## useful only to see if $obj is in $m
    </pre> <p>If a machine contains other machines, parts of the contained machines may be accessed by name using unix directory syntax:</p>  <pre>    $c = $m-&gt;find_part( &quot;/Intake/Foo/Bar&quot; );
    </pre> <p>(all paths must be absolute).</p> <p>Parts may also be accessed by number using array indexing:</p>  <pre>    $c = $m-&gt;find_part(0);  ## Returns first part or undef if none
    $c = $m-&gt;find_part(-1); ## Returns last part or undef if none
    $c = $m-&gt;find_part( &quot;Foo/0/1/-1&quot; );
    </pre> <p>There is no way to guarantee that a part's position number means anything, since parts can be reconnected after their position numbers are assigned, so using a part name is recommended.</p> <p>Throws an exception if the part is not found, so doing things like</p>  <pre>   $m-&gt;find_part( &quot;Foo&quot; )-&gt;bar()
    </pre> <p>garner informative messages when &quot;Foo&quot; is not found. If you want to test a result code, do something like</p>  <pre>    my $p = eval { $m-&gt;find_part };
    unless ( $p ) {
        ...handle lookup failure...
    }
    </pre> </dd> 
<dt>parts</dt> 
<dd> <pre>    for ( $m-&gt;parts ) { ... }
    </pre> <p>Gets an arbitrarily ordered list of top level parts in this machine. This is all of the parts directly contained by this machine and none of the parts that may be inside them. So if a machine contains an XML::SAX::Pipeline as one of it's parts, the pipeline will be returned but not the parts inside the pipeline.</p> </dd> 
<dt>all_parts</dt> 
<dd> <pre>    for ( $m-&gt;all_parts ) { ... }
    </pre> <p>Gets all parts in this machine, not just top level ones. This includes any machines contained by this machine and their parts.</p> </dd> 
<dt>set_handler</dt> 
<dd> <pre>    $m-&gt;set_handler( $handler );
    $m-&gt;set_handler( DTDHandler =&gt; $handler );
    </pre> <p>Sets the machine's handler and sets the handlers for all parts that have &quot;Exhaust&quot; specified as their handlers. Requires that any such parts provide a &quot;set_handler&quot; or (if the part has multiple handlers) a &quot;set_handlers&quot; method.</p> <p>NOTE: handler types other than &quot;Handler&quot; are only supported if they are supported by whatever parts point at the &quot;Exhaust&quot;. If the handler type is &quot;Handler&quot;, then the appropriate method is called as:</p>  <pre>    $part-&gt;set_handler( $handler );
    $part-&gt;set_handlers( $handler0, $handler1, ... );
    </pre> <p>If the type is some other handler type, these are called as:</p>  <pre>    $part-&gt;set_handler( $type =&gt; $handler );
    $part-&gt;set_handlers( { $type0 =&gt; $handler0 }, ... );
    </pre> </dd> 
<dt>trace_parts</dt> 
<dd> <pre>    $m-&gt;trace_parts;          ## trace all top-level parts
    $m-&gt;trace_parts( @ids );  ## trace the indicated parts
    </pre> <p>Uses Devel::TraceSAX to enable tracing of all events received by the parts of this machine. Does not enable tracing of parts contained in machines in this machine; for that, see trace_all_parts.</p> </dd> 
<dt>trace_all_parts</dt> 
<dd> <pre>    $m-&gt;trace_all_parts;      ## trace all parts
    </pre> <p>Uses Devel::TraceSAX to trace all events received by the parts of this machine.</p> </dd> 
<dt>untracify_parts</dt> 
<dd> <pre>    $m-&gt;untracify_parts( @ids );
    </pre> <p>Converts the indicated parts to SAX processors with tracing enabled. This may not work with processors that use AUTOLOAD.</p> </dd>
</dl> <h2>Events and parse routines</h2>
<p>XML::SAX::Machine provides all SAX1 and SAX2 events and delgates them to the processor indicated by $m-&gt;find_part( &quot;Intake&quot; ). This adds some overhead, so if you are concerned about overhead, you might want to direct SAX events directly to the Intake instead of to the machine.</p>
<p>It also provides parse...() routines so it can whip up a parser if need be. This means: <b>parse()</b>, <b>parse_uri()</b>, <b>parse_string()</b>, and <b>parse_file()</b> (see XML::SAX::EventMethodMaker for details). There is no way to pass methods directly to the parser unless you know that the Intake is a parser and call it directly. This is not so important for parsing, because the overhead it takes to delegate is minor compared to the effort needed to parse an XML document.</p> <h3>Internal and Helper Methods</h3>
<p>These methods are meant to be used/overridden by subclasses.</p>
<dl> 
<dt>_compile_specs</dt> 
<dd> <pre>    my @comp = $self-&gt;_compile_specs( @_ );
    </pre> <p>Runs through a list of module names, output specifiers, etc., and builds the machine.</p>  <pre>    $scalar     --&gt; &quot;$scalar&quot;-&gt;new
    $ARRAY_ref  --&gt; pipeline @$ARRAY_ref
    $SCALAR_ref --&gt; XML::SAX::Writer-&gt;new( Output =&gt; $SCALAR_ref )
    $GLOB_ref   --&gt; XML::SAX::Writer-&gt;new( Output =&gt; $GLOB_ref )
    </pre> </dd> 
<dt>generate_description</dt> 
<dd> <pre>    $m-&gt;generate_description( $h );
    $m-&gt;generate_description( Handler =&gt; $h );
    $m-&gt;generate_description( Pipeline ... );
    </pre> <p>Generates a series of SAX events to the handler of your choice.</p> <p>See XML::Handler::Machine2GraphViz on CPAN for a way of visualizing machine innards.</p> </dd>
</dl> <h2>TODO</h2>
<ul> <li>Separate initialization from construction time; there should be somthing like a $m-&gt;connect( ....machine_spec... ) that <b>new()</b> calls to allow you to delay parts speficication and reconfigure existing machines.</li> <li>Allow an XML doc to be passed in as a machine spec.</li>
</ul>  <h2>AUTHOR</h2>
<pre>    Barrie Slaymaker &lt;barries@slaysys.com&gt;
</pre> <h2>LICENSE</h2>
<p>Artistic or GPL, any version.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
