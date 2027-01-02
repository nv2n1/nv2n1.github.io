---
title: "MODS::Record(3)"
name: "mods-record"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mods-record/"
description: "MODS::Record – Perl extension for handling MODS records"
---

<p>MODS::Record – Perl extension for handling MODS records</p> <h2>SYNOPSIS</h2>
<pre><code> use MODS::Record qw(xml_string);
 use open qw(:utf8);
 my $mods = MODS::Record-&gt;new;
 my $collection = MODS::Collection-&gt;new;
 my $mods = $collection-&gt;add_mods(ID =&gt; '1234');
 $mods-&gt;add_abstract("Hello", lang =&gt; 'eng');
 $mods-&gt;add_abstract("Bonjour", lang =&gt; 'fra');
 # Set a deeply nested field...
 $mods-&gt;add_language()-&gt;add_languageTerm('eng');
 # Set a list of deeply nested fields...
 $mods-&gt;add_location(sub {
    $_[0]-&gt;add_physicalLocation('here');
    $_[0]-&gt;add_shelfLocator('here too');
    $_[0]-&gt;add_url('http://here.org/there');
 });
 # Set an inline XML extension...
 $mods-&gt;add_accessCondition(xml_string("&lt;x:foo&gt;&lt;x:bar&gt;21212&lt;/x:bar&gt;&lt;/x:foo&gt;"));
 # Retrieve a field by a filter...
 $mods-&gt;get_abstract(lang =&gt; 'fra')-&gt;body("Bonjour :)");
 $mods-&gt;get_abstract(lang =&gt; 'fra')-&gt;contentType('text/plain');
 for ($mods-&gt;get_abstract(lang =&gt; 'fra')) {
    printf "%s\n" , $_-&gt;body;
 }
 # Set a field to a new value
 my @newabstract;
 for ($mods-&gt;get_abstract) {
    push @newabstract, $_ unless $_-&gt;lang eq 'fra';
 }
 $mods-&gt;set_abstract(@newabstract);
 # Clear all abstracts;
 $mods-&gt;set_abstract(undef);
 # Serialize
 print $mods-&gt;as_json(pretty =&gt; 1);
 print $mods-&gt;as_xml;
 # Deserialize
 my $mods = MODS::Record-&gt;from_xml(IO::File-&gt;new('mods.xml'));
 my $mods = MODS::Record-&gt;from_json(IO::File-&gt;new('mods.js'));
 my $count = MODS::Record-&gt;from_xml(IO::File-&gt;new('mods.xml'), sub {
    my $mods = shift;
    ...
 });
 my $count = MODS::Record-&gt;from_json(IO::File-&gt;new('mods.js'), sub {
    my $mods = shift;
    ...
 });</code></pre><h2>DESCRIPTION</h2>
<p>This module provides MODS (http://www.loc.gov/standards/mods/) parsing and creation for MODS Schema 3.5.</p> <h2>METHODS</h2> <h3>MODS::Record-&gt;new(%attribs)</h3> <h3>MODS::Collection-&gt;new(%attribs)</h3>
<p>Create a new MODS record or collection. Optionally attributes can be provided as defined by the MODS specification. E.g.</p>

<pre> $mods = MODS::Record-&gt;new(ID='123');
</pre> <h3><b>add_xxx()</b></h3>
<p>Add a new element to the record where 'xxx' is the name of a MODS element (e.g. titleInfo, name, genre, etc). This method returns an instance of the added MODS element. E.g.</p>

<pre> $titleInfo = $mods-&gt;add_titleInfo; # $titleInfo is a 'MODS::Element::TitleInfo'
</pre> <h3>add_xxx($text,%attribs)</h3>
<p>Add a new element to the record where 'xxx' is the name of a MODS element. Set the text content of the element to $text and optionally provide further attributes. This method returns an instance of the added MODS element. E.g.</p>

<pre> $mods-&gt;add_abstract(&quot;My abstract&quot;, lang=&gt;'eng');
</pre> <h3>add_xxx(sub { })</h3>
<p>Add a new element to the record where 'xxx' is the name of a MODS element. The provided coderef gets as input an instance of the added MODS element. This method returns an instance of the added MODS element. E.g.</p>

<pre> $mods-&gt;add_abstract(sub {
    my $o = shift;
    $o-&gt;body(&quot;My abstract&quot;);
    $o-&gt;lang(&quot;eng&quot;);
 })
</pre> <h3>add_xxx($obj)</h3>
<p>Add a new element to the record where 'xxx' is the name of a MODS element. The $obj is an instance of a MODS::Element::Xxx class (where Xxx is the corresponding MODS element). This method returns an instance of the added MODS element. E.g.</p>

<pre> $mods-&gt;add_abstract(
     MODS::Element::Abstract-&gt;new(_body=&gt;'My abstract', lang=&gt;'eng')
 );
</pre> <h3><b>get_xxx()</b></h3> <h3>get_xxx(%filter)</h3> <h3>get_xxx(sub { })</h3>
<p>Retrieve an element from the record where 'xxx' is the name of a MODS element. This methods return in array context all the matching elements or the first match in scalar context. Optionally provide a %filter or a coderef filter function. E.g.</p>

<pre> @titles = $mods-&gt;get_titleInfo();
 $alt    = $mods-&gt;get_titleInfo(type=&gt;'alternate');
 $alt    = $mods-&gt;get_titleInfo(sub { shift-&gt;type eq 'alternate'});
</pre> <h3><b>set_xxxx()</b></h3> <h3>set_xxx(undef)</h3> <h3>set_xxx($array_ref)</h3> <h3>set_xxx($xxx1,$xxx2,...)</h3>
<p>Set an element of the record to a new value where 'xxx' is the name of a MODS element. When no arguments are provided, then this is a null operation. When undef als argument is provided, then the element is deleted. To overwrite the existing content of the element an ARRAY (ref) of MODS::Element::Xxx can be provided (where 'Xxx' is the corresponding MODS element). E.g.</p>

<pre> # Delete all abstracts
 $mods-&gt;set_abstract(undef);
 # Set all abstracts
 $mods-&gt;set_abstract(MODS::Element::Abstract-&gt;new(), MODS::Element::Abstract-&gt;new(), ...);
 $mods-&gt;set_abstract([ MODS::Element::Abstract-&gt;new(), MODS::Element::Abstract-&gt;new(), ... ]);
</pre> <h3><b>as_xml()</b></h3> <h3>as_xml(xml_prolog=&gt;1)</h3>
<p>Return the record as XML.</p> <h3>from_xml($string [, $callback])</h3> <h3>from_xml(IO::Handle [, $callback])</h3>
<p>Parse an XML string or IO::Handle into a MODS::Record. This method return the parsed JSON.</p>
<p>If a callback function is provided then for each MODS element in the XML stream the callback will be called. The method returns the number of parsed MODS elements.</p>

<pre> E.g.
    my $mods = MODS::Record-&gt;from_xml( IO::File-&gt;new(...) );
    my $count = MODS::Record-&gt;from_xml( IO::File-&gt;new(...) , sub {
        my $mods = shift;
    } );
</pre> <h3><b>as_json()</b></h3> <h3>as_json(pretty=&gt;1)</h3>
<p>Return the record as JSON string.</p> <h3>from_json($string [, $callback])</h3> <h3>from_json(IO::Handle [, $callback])</h3>
<p>Parse and JSON string or JSON::Handle into a MODS::Record. This method return the parsed JSON.</p>
<p>If a callback function is provided then we expect as input a stream of JSON strings (each line one JSON string). For each MODS object in the JSON stream the callback will be called. The method returns the number of parsed strings.</p>

<pre> E.g.
    my $mods = MODS::Record-&gt;from_json( IO::File-&gt;new(...) );
    my $count = MODS::Record-&gt;from_json( IO::File-&gt;new(...) , sub {
        my $mods = shift;
    } );
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Library Of Congress MODS pages (http://www.loc.gov/standards/mods/)</dd>
</dl> <h2>DESIGN NOTES</h2>
<ul> <li>I'm not a MODS expert</li> <li>I needed a MODS module to parse and create MODS records for our institutional repository</li> <li>This module is part of the LibreCat/Catmandu project http://librecat.org</li> <li>This module is not created for speed</li> <li>This module doesn't have any notion of ordering of MODS elements themselves (e.g. first 'titleInfo', then 'name'). But each sub-element keeps its original order (e.g. each 'title' in 'titleInfo').</li> <li>Heiko Jansen provides at GitHub a Moose-based MODS parser https://github.com/heikojansen/MODS--Record</li>
</ul> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach &lt;Patrick.Hochstenbach at UGent.be&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
