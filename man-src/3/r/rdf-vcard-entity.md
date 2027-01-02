---
title: "RDF::vCard::Entity(3)"
name: "rdf-vcard-entity"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-vcard-entity/"
description: "RDF::vCard::Entity – represents a single vCard"
---

<p>RDF::vCard::Entity – represents a single vCard</p> <h2>DESCRIPTION</h2>
<p>Instances of this class correspond to individual vCard objects, though it could potentially be used as basis for other RFC 2425-based formats such as iCalendar.</p> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>new(%options) <p>Returns a new RDF::vCard::Entity object.</p> <p>The only option worth worrying about is <b>profile</b> which sets the profile for the entity. This defaults to &quot;VCARD&quot;.</p> <p>RDF::vCard::Entity overloads stringification, so you can do the following:</p>  <pre>  my $vcard = RDF::vCard::Entity-&gt;new;
  print $vcard if $vcard =~ /VCARD/i;
    </pre> </dd>
</dl> <h3>Methods</h3>
<ul> <li>to_string() <p>Formats the object according to RFC 2425 and RFC 2426.</p> </li> <li>to_jcard() <p>Formats the object according to &lt;http://microformats.org/wiki/jcard&gt;.</p> <p>to_jcard(1) will return the same data but without the JSON stringification.</p> </li> <li>add_to_model($model) <p>Given an RDF::Trine::Model, adds triples to the model for this entity.</p> </li> <li>node() <p>Returns an RDF::Trine::Node::Blank identifying this entity.</p> </li> <li>entity_order() <p>Returns a string along the lines of &quot;Surname;Forename&quot; useful for sorting a list of entities.</p> </li> <li>profile() <p>Returns the entity type - e.g. &quot;VCARD&quot;.</p> </li> <li>lines() <p>Returns an arrayref of RDF::vCard::Line objects in the order they were originally added.</p> <p>This excludes the &quot;BEGIN:VCARD&quot; and &quot;END:VCARD&quot; lines.</p> </li> <li>add($line) <p>Add a RDF::vCard::Line.</p> </li> <li>get($property) <p>Returns a list of RDF::vCard::Line objects for the given property.</p> <p>e.g.</p>  <pre>  print &quot;It has an address!\n&quot; if ($vcard-&gt;get('ADR'));
    </pre> </li> <li>&quot;matches($property, $regexp)&quot; <p>Checks to see if a property's value matches a regular expression.</p>  <pre>  print &quot;In London\n&quot; if $vcard-&gt;matches(ADR =&gt; /London/);
    </pre> </li> <li>add_component($thing) <p>Adds a nested entity within this one. This method is unused for vCard, but is a hook for the benefit of RDF::iCalendar.</p> </li> <li>&quot;components&quot; <p>Lists nested entities within this one.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>RDF::vCard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
