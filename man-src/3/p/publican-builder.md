---
title: "Publican::Builder(3)"
name: "publican-builder"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-builder/"
description: "Publican::Builder – A module to Convert XML to various output formats"
---

<p>Publican::Builder – A module to Convert XML to various output formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican::Builder;
    my $builder = Publican::Builder-&gt;new();
    $builder-&gt;clean_ids();</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate XML and convert to other formats.</p> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a new Publican::Builder object.</p> <h3>build</h3>
<p>Transform the source in to another format.</p>
<p>Valid formats: eclipse epub html html-single html-desktop man pdf txt</p> <h3>del_unwanted_dirs</h3>
<p>Callback that deletes all unwanted directories from the given directory tree. Used to delete CVS and SVN files from the working directories.</p> <h3>del_unwanted_xml</h3>
<p>Callback that deletes all unwanted xml from the given directory tree.</p> <h3>validate_xml</h3>
<p>Ensure the XML validates against the DTD.</p>
<p>To debug the XML catalogs</p>
<p>export XML_DEBUG_CATALOG=1</p>
<p>test...</p>
<p>unset XML_DEBUG_CATALOG</p> <h3>package_brand</h3>
<p>Create the structure for the distributed files and save it as a tar.gz file</p> <h3>package_home</h3>
<p>Package a book for use as a Publican Website home page.</p> <h3>build_rpm</h3>
<p>Build an srpm for books and brands.</p> <h3>package</h3>
<p>Create the structure for the distributed files and save it as a tar.gz file</p>
<p>Creates RPM Specfile and build SRPM.</p>
<p>TODO: Consider handling other package formats, deb etc.</p> <h3>web_labels</h3>
<p>Determine if the labels use in the web navigation are different from the names used for packaging.</p>
<p>This should be sub-classed.</p> <h3>setup_xml</h3>
<p>Create the proper directory structure for the XML, including copying in Brand files.</p>
<p>This should be sub-classed.</p> <h3>clean_ids</h3>
<p>Travers over the source XML and update the id's to match the standard format.</p>
<p>Updates all existing PO files with the new xref links.</p>
<p>This should be sub-classed.</p> <h3>change_log</h3>
<p>Generate an RPM style change log from $xml_lang/Revision_History.xml</p>
<p>This should be sub-classed.</p> <h3>get_books</h3>
<p>Fetch all the books for a set from a repo.</p>
<p>Supported Repos: SVN</p> <h3>build_set_books</h3>
<p>Prepare XML from sub books for Remote Sets</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp version Config::Simple Publican Publican::XmlClean Publican::Translate File::Path File::pushd File::Find Cwd Archive::Tar DateTime DateTime::Format::DateParse Syntax::Highlight::Engine::Kate HTML::TreeBuilder HTML::FormatText Term::ANSIColor POSIX</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
