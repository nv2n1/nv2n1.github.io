---
title: "OpenGuides::RDF(3)"
name: "openguides-rdf"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-rdf/"
description: "OpenGuides::RDF – An OpenGuides plugin to output RDF/XML."
---

<p>OpenGuides::RDF – An OpenGuides plugin to output RDF/XML.</p> <h2>DESCRIPTION</h2>
<p>Does all the RDF stuff for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wiki::Toolkit;
    use OpenGuides::Config;
    use OpenGuides::RDF;
    my $wiki = Wiki::Toolkit-&gt;new( ... );
    my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
    my $rdf_writer = OpenGuides::RDF-&gt;new( wiki   =&gt; $wiki,
                                         config =&gt; $config );
    # RDF version of a node.
    print "Content-Type: application/rdf+xml\n\n";
    print $rdf_writer-&gt;emit_rdfxml( node =&gt; "Masala Zone, N1 0NU" );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    my $rdf_writer = OpenGuides::RDF-&gt;new( wiki   =&gt; $wiki,
                                           config =&gt; $config );
    </pre> <p>&quot;wiki&quot; must be a Wiki::Toolkit object and &quot;config&quot; must be an OpenGuides::Config object. Both arguments mandatory.</p> </dd> 
<dt><b>emit_rdfxml</b></dt> 
<dd> <pre>    $wiki-&gt;write_node( &quot;Masala Zone, N1 0NU&quot;,
                     &quot;Quick and tasty Indian food&quot;,
                     $checksum,
                     { comment  =&gt; &quot;New page&quot;,
                       username =&gt; &quot;Kake&quot;,
                       locale   =&gt; &quot;Islington&quot; }
    );
    print &quot;Content-Type: application/rdf+xml\n\n&quot;;
    print $rdf_writer-&gt;emit_rdfxml( node =&gt; &quot;Masala Zone, N1 0NU&quot; );
    </pre> <p><b>Note:</b> Some of the fields emitted by the RDF/XML generator are taken from the node metadata. The form of this metadata is <i>not</i> mandated by Wiki::Toolkit. Your wiki application should make sure to store some or all of the following metadata when calling &quot;write_node&quot;:</p> </dd>
</dl> <dl> 
<dt><b>postcode</b> - The postcode or zip code of the place discussed by the node. Defaults to the empty string.</dt> 
 
<dt><b>city</b> - The name of the city that the node is in. If not supplied, then the value of &quot;default_city&quot; in the config object supplied to &quot;new&quot;, if available, otherwise the empty string.</dt> 
 
<dt><b>country</b> - The name of the country that the node is in. If not supplied, then the value of &quot;default_country&quot; in the config object supplied to &quot;new&quot; will be used, if available, otherwise the empty string.</dt> 
 
<dt><b>username</b> - An identifier for the person who made the latest edit to the node. This person will be listed as a contributor (Dublin Core). Defaults to empty string.</dt> 
 
<dt><b>locale</b> - The value of this can be a scalar or an arrayref, since some places have a plausible claim to being in more than one locale. Each of these is put in as a &quot;Neighbourhood&quot; attribute.</dt> 
 
<dt><b>phone</b> - Only one number supported at the moment. No validation.</dt> 
 
<dt><b>website</b> - No validation.</dt> 
 
<dt><b>opening_hours_text</b> - A freeform text field.</dt> 

</dl>  <h2>SEE ALSO</h2>
<ul> <li>Wiki::Toolkit</li> <li>&lt;http://openguides.org/&gt;</li> <li>&lt;http://chefmoz.org/&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2013 The OpenGuides Project. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>Code in this module written by Kake Pugh and Earle Martin. Dan Brickley, Matt Biddulph and other inhabitants of #swig on irc.freenode.net gave useful feedback and advice.</p>
