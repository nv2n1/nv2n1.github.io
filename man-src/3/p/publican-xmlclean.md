---
title: "Publican::XmlClean(3)"
name: "publican-xmlclean"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-xmlclean/"
description: "Publican::XmlClean – A module to reformat XML to Publican standards"
---

<p>Publican::XmlClean – A module to reformat XML to Publican standards</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican::XmlClean;
    my $cleaner = Publican::XmlClean-&gt;new( { clean_id =&gt; 1 } );
    foreach my $xml_file ( sort(@xml_files) ) {
        $cleaner-&gt;process_file( { file =&gt; $xml_file, out_file =&gt; $xml_file } );
    }</code></pre><h2>DESCRIPTION</h2>
<p>Publican::XmlClean tidies XML formatting and filters structure based on input rules.</p> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a new Publican::XmlClean object.</p> <h3>print_known_tags</h3>
<p>Print a list of tags that have had their output QA'd.</p> <h3>prune_xml($node)</h3>
<p>Remove unwanted nodes. i.e. 'profile' in DocBook speak.</p> <h3>Clean_ID</h3>
<p>Rename ID's and update xrefs.</p>
<p>If this node has a title as a child set it's ID else remove the ID</p> <h3>print_xml</h3>
<p>Print out utf8 XML files</p>
<p>Have to output xml/DTD header</p> <h3>my_as_XML</h3>
<p>Traverse tree and output xml as text. Overrides traverse ... evil stuff.</p> <h3>validate_tables</h3>
<p>Ensure Tables comply to requirements not enforceable in XML validation.</p>
<p>1. tgroup attribute cols must match the number of entries in every row.</p> <h3>process_file</h3>
<p>Create XML::TreeBuilder object and perform operations.</p> <h3>set_unique_ids</h3>
<p>Set unique ids for every nodes which have id</p> <h3>create_db</h3>
<p>Create a database to track the max unique id</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd> 
<dt>&quot;Could not open %s for output!&quot;</dt> 
<dd>The named file could not be opened.</dd> 
<dt>&quot;Can't calculate image size of %s&quot;</dt> 
<dd>Images are automatically scaled if thy are to wide, this check could not be performed due to either access permissions or file weirdness.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican::XmlClean requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp version XML::TreeBuilder Text::Wrap Config::Simple Publican File::Path Term::ANSIColor Cwd</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
