---
title: "RDF::vCard::Line(3)"
name: "rdf-vcard-line"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-vcard-line/"
description: "RDF::vCard::Line – represents a line within a vCard"
---

<p>RDF::vCard::Line – represents a line within a vCard</p> <h2>DESCRIPTION</h2>
<p>Instances of this class correspond to lines within vCards, though they could potentially be used as basis for other RFC 2425-based formats such as iCalendar.</p> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>new(%options) <p>Returns a new RDF::vCard::Line object.</p> <p>The only options worth worrying about are: <b>property</b> (case-insensitive property name), <b>value</b> (arrayref or single string value), <b>type_parameters</b> (hashref of property-related parameters).</p> <p>RDF::vCard::Entity overloads stringification, so you can do the following:</p>  <pre>  my $line = RDF::vCard::Line-&gt;new(
    property        =&gt; 'email',
    value           =&gt; 'joe@example.net',
    type_parameters =&gt; { type=&gt;['PREF','INTERNET'] },
    );
  print &quot;$line\n&quot; if $line =~ /internet/i;
    </pre> </dd>
</dl> <h3>Methods</h3>
<ul> <li>to_string() <p>Formats the line according to RFC 2425 and RFC 2426.</p> </li> <li>&quot;add_to_model($model, $node)&quot; <p>Given an RDF::Trine::Model and an RDF::Trine::Node representing the entity (i.e. vcard) that this line belongs to, adds triples to the model for this line.</p> </li> <li>property() <p>Returns the line's property - e.g. &quot;EMAIL&quot;.</p> </li> <li>property_node() <p>Returns the line's property as an RDF::Trine::Node that can be used as an RDF predicate. Returns undef if a sensible URI cannot be found.</p> </li> <li>property_order() <p>Returns a string which can be used to sort a list of lines into a sensible order.</p> </li> <li>value() <p>Returns an arrayref for the value. Each item in the arrayref could be a plain scalar, or an arrayref of scalars. For example the arrayref representing this name:</p>  <pre>  N:Smith;John;Edward,James
    </pre> <p>which is the vCard representation of somebody with surname Smith, given name John and additional names (middle names) Edward and James, might be represented with the following &quot;value&quot; arrayref:</p>  <pre>  [
    'Smith',
    'John',
    ['Edward', 'James'],
  ]
    </pre> <p>or maybe:</p>  <pre>  [
    ['Smith'],
    'John',
    ['Edward', 'James'],
  ]
    </pre> <p>That's why it's sometimes useful to have a normalised version of it...</p> </li> <li>nvalue() <p>Returns a normalised version of the arrayref for the value. It will always be an arrayref of arrayrefs. For example:</p>  <pre>  [
    ['Smith'],
    ['John'],
    ['Edward', 'James'],
  ]
    </pre> </li> <li>value_node() <p>Returns the line's value as an RDF::Trine::Node that can be used as an RDF object. For some complex properties (e.g. ADR, GEO, ORG, N, etc) the result is not especially useful.</p> </li> <li>value_to_string() <p>Formats the line value according to RFC 2425 and RFC 2426.</p> </li> <li>type_parameters() <p>Returns the type_parameters hashref. Here be monsters (kinda).</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>RDF::vCard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
