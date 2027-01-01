---
title: "Publican::Builder::DocBook5(3)"
name: "publican-builder-docbook5"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-builder-docbook5/"
description: "Publican::Builder::DocBook5 – A module to Convert XML to various output formats"
---

<p>Publican::Builder::DocBook5 – A module to Convert XML to various output formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican::Builder::DocBook5;
    my $builder = Publican::Builder::DocBook5-&gt;new();
    $builder-&gt;clean_ids();</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate DocBook 4 XML and convert to other formats.</p> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a new Publican::Builder::DocBook5 object.</p> <h3>setup_xml</h3>
<p>Create the proper directory structure for the XML, including copying in Brand files.</p> <h3>clean_ids</h3>
<p>Travers over the source XML and update the id's to match the standard format.</p>
<p>Updates all existing PO files with the new xref links.</p> <h3>validate_xml</h3>
<p>Ensure the XML validates against the DTD.</p>
<p>To debug the XML catalogs</p>
<p>export XML_DEBUG_CATALOG=1</p>
<p>test...</p>
<p>unset XML_DEBUG_CATALOG</p> <h3>get_author_list</h3>
<p>Return the author list for the supplied language.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp version Publican Publican::XmlClean Publican::Translate File::Path File::pushd File::Find XML::LibXML Cwd Archive::Tar DateTime DateTime::Format::DateParse Syntax::Highlight::Engine::Kate HTML::TreeBuilder HTML::FormatText Term::ANSIColor POSIX</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
