---
title: "HTML::Microformats::Format(3)"
name: "html-microformats-format"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format/"
description: "HTML::Microformats::Format – base microformat class"
---

<p>HTML::Microformats::Format – base microformat class</p> <h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format cannot be instantiated directly but many other classes inherit from it.</p> <h3>Constructors</h3>
<p>The constructors cannot actually be called on this package. Call them on descendent classes instead.</p>
<dl> 
<dt>&quot;$object = HTML::Microformats::Format-&gt;new($element, $context, %options)&quot;</dt> 
<dd>Parse a microformat with root element $element.</dd> 
<dt>&quot;$object = HTML::Microformats::Format-&gt;extract_all($element, $context, %options)&quot;</dt> 
<dd>Find and parse all such microformats within element $element.</dd>
</dl> <h3>Public Methods - Accessors</h3>
<p>There are a number of property accessor methods defined via Perl's AUTOLOAD mechanism.</p>
<p>For any microformat property (e.g. 'fn' in hCard) there are get_X, set_X, add_X and clear_X methods defined.</p>
<p>&quot;get_X&quot;: for singular properties, returns the value of property X. For plural properties, returns a list of values if called in list context, or the first value otherwise.</p>
<p>&quot;set_X&quot;: for singular properties, sets the value of property X to the first given parameter. For plural properties, sets the values of property X to the list of parameters. <b>This feature is deprecated and will be removed in a future release.</b></p>
<p>&quot;add_X&quot;: for singular properties, sets the value of property X to the first given parameter, but croaks if X is already set. For concatenated singular properties, concatenates to the end of any existing value of X. For plural properties, adds any given parameters to the list of values of property X. <b>This feature is deprecated and will be removed in a future release.</b></p>
<p>&quot;clear_X&quot;: removes any values of property X, but croaks if the property is a required property. <b>This feature is deprecated and will be removed in a future release.</b></p>
<p>For example, an HTML::Microformats::hCard object will have a method called get_fn which gets the value of the hCard's &quot;fn&quot; property, a method called set_fn which sets it, a method called add_fn which also sets it (but croaks if it's already set), and a method called clear_fn which croaks if called (because &quot;fn&quot; is a required property).</p>
<p><b>Deprecated features:</b> the &quot;set_X&quot;, &quot;add_X&quot; and &quot;clear_X&quot; methods are deprecated and will be removed soon. In general you should treat objects which are instances of HTML::Microformats::Format as read-only.</p> <h3>Public Methods - Other</h3>
<dl> 
<dt>&quot;$object-&gt;format_signature&quot; or &quot;$class-&gt;format_signature&quot;</dt> 
<dd>This method may be called as a class or object method. It returns various information about the definition of this microformat (e.g. what is the root class, which properties exist, etc). You may need to do some digging to figure out what everything means.</dd> 
<dt>&quot;$object-&gt;profiles&quot; or &quot;$class-&gt;profiles&quot;</dt> 
<dd>This method may be called as a class or object method. It returns HTML profile URIs which indicate the presence of this microformat.</dd> 
<dt>&quot;$object-&gt;context&quot;</dt> 
<dd>Returns the parsing context (as supplied to &quot;new&quot;).</dd> 
<dt>&quot;$object-&gt;data&quot;</dt> 
<dd>Returns a hashref of object data. This is a reference to the live data inside the object. Any changes to the returned hashref will change the values inside the object.</dd> 
<dt>&quot;$object-&gt;element&quot;</dt> 
<dd>Returns the root element.</dd> 
<dt>&quot;$object-&gt;cache&quot;</dt> 
<dd>Shortcut for &quot;$object-&gt;context-&gt;cache&quot;.</dd> 
<dt>&quot;$object-&gt;id([$trine_obj], [$role])&quot;</dt> 
<dd>Returns a blank node identifier or identifying URI for the object. <p>If $trine_obj is true, the return value is an RDF::Trine::Node object. Otherwise, it's a string (using the '_:' convention to identify blank nodes).</p> <p>If $role is undefined, then returns the identifier for the object itself. If it's defined then it returns an identifier for a resource with a fixed relationship to the object.</p>  <pre>  $identifier_for_business_card  = $hcard-&gt;id;
  $identifier_for_person         = $hcard-&gt;id(undef, 'holder');
    </pre> </dd> 
<dt>&quot;$object-&gt;add_to_model($model)&quot;</dt> 
<dd>Given an RDF::Trine::Model object, adds relevant data to the model.</dd> 
<dt>&quot;$object-&gt;model&quot;</dt> 
<dd>Creates a fresh, new RDF::Trine::Model object, containing relevant data.</dd> 
<dt>&quot;$object-&gt;serialise_model(as =&gt; $format)&quot;</dt> 
<dd>As &quot;model&quot; but returns a string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
