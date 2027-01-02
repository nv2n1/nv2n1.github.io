---
title: "XML::SAX::EventMethodMaker(3)"
name: "xml-sax-eventmethodmaker"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-eventmethodmaker/"
description: "XML::SAX::EventMethodMaker – SAX event names, creation of methods from templates"
---

<p>XML::SAX::EventMethodMaker – SAX event names, creation of methods from templates</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::SAX::EventMethodMaker qw(
        sax_event_names missing_methods compile_methods
    );
  ## Getting event names by handler type and SAX version
    my @events          = sax_event_names;
    my @dtd_events      = sax_event_names "DTDHandler";
    my @sax1_events     = sax_event_names 1;
    my @sax1_dtd_events = sax_event_names 1, "DTDHandler";
  ## Figuring out what events a class or object does not provide
    my @missing = missing_methods $class, @events ;
  ## Creating all SAX event methods
    compile_methods $class, &lt;&lt;'TEMPLATE_END', sax_event_names;
    sub &lt;EVENT&gt; {
        my $self = shift;
        ... do something ...
        ## Pass the event up to the base class
        $self-&gt;SUPER::&lt;EVENT&gt;( @_ );
    }
    TEMPLATE_END
  ## Creating some methods
    compile_methods $class, &lt;&lt;'TEMPLATE_END', @method_names;
    ...
    TEMPLATE_END
  ## Creating only missing event handlers
    compile_missing_methods $class, &lt;&lt;'TEMPLATE_END';
    ...
    TEMPLATE_END</code></pre><h2>DESCRIPTION</h2>
<p>In building SAX machines, it is often handle to build a set of event handlers from a common template. This helper library (or class) provides the database of handler names, queryable by type, and</p> <h2>NAME</h2>
<p>XML::SAX::EventMethodMaker - SAX event names, creation of methods from templates</p> <h2>Functions</h2>
<dl> 
<dt>sax_event_names</dt> 
<dd> <pre>    my @names = sax_event_names @query_terms;
    </pre> <p>Takes a list of query terms and returns all matching events.</p> <p>Query terms may be: <br/> - a SAX version number: 1 or 2 (no floating point or ranges) <br/> - Handler <br/> - DTDHandler <br/> - ContentHandler <br/> - DocumentHandler <br/> - DeclHandler <br/> - ErrorHandler <br/> - EntityResolver <br/> - LexicalHandler</p> <p>In addition to normal SAX events, there are also &quot;parse&quot; events: <br/> - ParseMethods</p> <p>Unrecognized query terms cause exceptions.</p> <p>If no query terms are provided, then all event names from all versions are returned except for parse methods (parse, parse_uri, ...).</p> <p>If any version numbers are supplied, then only events from those version numbers are returned. No support for noninteger version numbers is provided, nor for ranges. So far, only two SAX versions exist in Perl, 1 and 2.</p> <p>If any handler types are provided, then only events of those types are returned. Handler types are case insensitive.</p> <p>In other words, all returned events must match both a version number and a handler type.</p> <p>No support for boolean logic is provided.</p> </dd> 
<dt>missing_methods</dt> 
<dd> <pre>    my @missing = missing_methods __PACKAGE__, @event_names;
    my @missing = missing_methods $object, @event_names;
    </pre> <p>This subroutine looks to see if the object or class has declared event handler methods for the named events. Any events that haven't been declared are returned.</p> <p>It is sufficient to use subroutine prototypes to prevent shimming AUTOLOADed (or otherwise lazily compiled) methods:</p>  <pre>    sub start_document ;
    </pre> </dd> 
<dt>compile_methods</dt> 
<dd> <pre>    compile_methods __PACKAGE__, $template, @method_names;
    compile_methods $object,     $template, @method_names;
    </pre> <p>Compiles the given template for each given event name, substituting the event name for the string &lt;EVENT&gt; or &lt;METHOD&gt; in the template. There is no difference between these two tags, they are provided to only to let you make your templates more readable to you.</p> </dd> 
<dt>compile_missing_methods</dt> 
<dd> <pre>    compile_missing_methods __PACKAGE__, $template, @method_names;
    compile_missing_methods $objects,    $template, @method_names;
    </pre> <p>Shorthand for calls like</p>  <pre>    compile_methods __PACKAGE__, $template,
        missing_methods __PACKAGE__, @method_names;
    </pre> </dd>
</dl> <h2>Due Credit</h2>
<p>The database of handlers by type was developed by Kip Hampton, modified by Robin Berjon, and pilfered and corrupted by me.</p> <h2>LICENSE</h2>
<pre>    Database Copyright 2002, Barrie Slaymaker, Kip Hampton, Robin Berjon
    Code Copyright 2002, Barrie Slaymaker &lt;barries@slaysys.com&gt;
</pre>
<p>You may use this under the terms of the Artistic, GNU Public, or BSD licences, as you see fit.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
