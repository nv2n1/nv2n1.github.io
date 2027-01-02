---
title: "OpenGuides::JSON(3)"
name: "openguides-json"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-json/"
description: "OpenGuides::JSON – An OpenGuides plugin to output JSON."
---

<dl> 
<dt><b>emit_json</b></dt> 
<dd>Renders the given node as JSON</dd> 
<dt><b>output_as_json</b></dt> 
<dd>Renders the given arbitary data as JSON</dd>
</dl> <h2>NAME</h2>
<p>OpenGuides::JSON - An OpenGuides plugin to output JSON.</p> <h2>DESCRIPTION</h2>
<p>Does all the JSON stuff for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wiki::Toolkit;
    use OpenGuides::Config;
    use OpenGuides::JSON;
    my $wiki = Wiki::Toolkit-&gt;new( ... );
    my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
    my $json_writer = OpenGuides::JSON-&gt;new( wiki   =&gt; $wiki,
                                         config =&gt; $config );
    # JSON version of a node.
    print "Content-Type: application/javascript\n\n";
    print $json_writer-&gt;emit_json( node =&gt; "Masala Zone, N1 0NU" );
    # Ten most recent changes.
    print "Content-Type: application/javascript\n";
    print "Last-Modified: " . $self-&gt;json_timestamp( items =&gt; 10 ) . "\n\n";
    print $json_writer-&gt;make_recentchanges_json( items =&gt; 10 );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    my $json_writer = OpenGuides::JSON-&gt;new( wiki   =&gt; $wiki,
                                           config =&gt; $config );
    </pre> <p>&quot;wiki&quot; must be a Wiki::Toolkit object and &quot;config&quot; must be an OpenGuides::Config object. Both arguments mandatory.</p> </dd> 
<dt><b>emit_json</b></dt> 
<dd> <pre>    $wiki-&gt;write_node( &quot;Masala Zone, N1 0NU&quot;,
                     &quot;Quick and tasty Indian food&quot;,
                     $checksum,
                     { comment  =&gt; &quot;New page&quot;,
                       username =&gt; &quot;Kake&quot;,
                       locale   =&gt; &quot;Islington&quot; }
    );
    print &quot;Content-Type: application/javascript\n\n&quot;;
    print $json_writer-&gt;emit_json( node =&gt; &quot;Masala Zone, N1 0NU&quot; );
    </pre> <p><b>Note:</b> Some of the fields emitted by the JSON generator are taken from the node metadata. The form of this metadata is <i>not</i> mandated by Wiki::Toolkit. Your wiki application should make sure to store some or all of the following metadata when calling &quot;write_node&quot;:</p> </dd>
</dl> <dl> 
<dt><b>postcode</b> - The postcode or zip code of the place discussed by the node. Defaults to the empty string.</dt> 
 
<dt><b>city</b> - The name of the city that the node is in. If not supplied, then the value of &quot;default_city&quot; in the config object supplied to &quot;new&quot;, if available, otherwise the empty string.</dt> 
 
<dt><b>country</b> - The name of the country that the node is in. If not supplied, then the value of &quot;default_country&quot; in the config object supplied to &quot;new&quot; will be used, if available, otherwise the empty string.</dt> 
 
<dt><b>username</b> - An identifier for the person who made the latest edit to the node. This person will be listed as a contributor (Dublin Core). Defaults to empty string.</dt> 
 
<dt><b>locale</b> - The value of this can be a scalar or an arrayref, since some places have a plausible claim to being in more than one locale. Each of these is put in as a &quot;Neighbourhood&quot; attribute.</dt> 
 
<dt><b>phone</b> - Only one number supported at the moment. No validation.</dt> 
 
<dt><b>website</b> - No validation.</dt> 
 
<dt><b>opening_hours_text</b> - A freeform text field.</dt> 

</dl> 
<dl> 
<dt><b>json_maker</b></dt> 
<dd>Returns a raw Wiki::Toolkit::Plugin::JSON object created with the values you invoked this module with.</dd> 
<dt><b>make_prefs_json</b></dt> 
<dd> <pre>    my $json_writer = OpenGuides::JSON-&gt;new( wiki   =&gt; $wiki,
                                             config =&gt; $config );
    print $json_writer-&gt;make_prefs_json();
    </pre> <p>Retrieves the preferences from any stored preferences cookie, supplies defaults for any preferences not set, returns the result as JSON.</p> </dd> 
<dt><b>make_recentchanges_json</b></dt> 
<dd> <pre>    # Ten most recent changes.
    print &quot;Content-Type: application/javascript\n&quot;;
    print &quot;Last-Modified: &quot; . $json_writer-&gt;json_timestamp( items =&gt; 10 ) . &quot;\n\n&quot;;
    print $json_writer-&gt;make_recentchanges_json( items =&gt; 10 );
    # All the changes made by bob in the past week, ignoring minor edits.
    my %args = (
                 days               =&gt; 7,
                 ignore_minor_edits =&gt; 1,
                 filter_on_metadata =&gt; { username =&gt; &quot;bob&quot; },
               );
    print &quot;Content-Type: application/javascript\n&quot;;
    print &quot;Last-Modified: &quot; . $json_writer-&gt;json_timestamp( %args ) . &quot;\n\n&quot;;
    print $json_writer-&gt;make_recentchanges_json( %args );
    </pre> </dd> 
<dt><b>json_timestamp</b></dt> 
<dd> <pre>    print &quot;Last-Modified: &quot; . $json_writer-&gt;json_timestamp( %args ) . &quot;\n\n&quot;;
    </pre> <p>Returns the timestamp of the RSS feed in POSIX::strftime style (&quot;Tue, 29 Feb 2000 12:34:56 GMT&quot;), which is equivalent to the timestamp of the most recent item in the feed. Takes the same arguments as <b>make_recentchanges_json()</b>. You will most likely need this to print a Last-Modified HTTP header so user-agents can determine whether they need to reload the feed or not.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Wiki::Toolkit</li> <li>&lt;http://openguides.org/&gt;</li> <li>&lt;http://chefmoz.org/&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@openguides.org)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2013 The OpenGuides Project. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>Code in this module is mostly pirated from OpenGuides::RDF, those authors deserve all the credit. Chris Prather did the pirating.</p>
