---
title: "Publican::Translate(3)"
name: "publican-translate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-translate/"
description: "Publican::Translate – Module for manipulating POT and PO files."
---

<p>Publican::Translate – Module for manipulating POT and PO files.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Publican::Translate;
        my $po = Publican::Translate-&gt;new();
        $po-&gt;update_pot();
        $po-&gt;update_po({ langs =&gt; 'fr-FR,de-DE' });
        $po-&gt;update_po({ langs =&gt; 'all' });
        $po-&gt;merge_xml({ lang  =&gt; 'fr-FR' });</code></pre><h2>DESCRIPTION</h2>
<p>Creates, updates and merges POT and PO files for Publican projects.</p> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a new Publican::Translate object.</p> <h3>trans_drop</h3>
<p>Snapshot the source to give translation a stable base.</p> <h3>update_pot</h3>
<p>Update the pot files</p> <h3>po2xml</h3>
<p>Merge XML and PO into a translated XML file.</p> <h3>update_po</h3>
<p>Update the PO files using internal process or msgmerge</p> <h3>merge_po</h3>
<p>Merge updated POT files in to existing PO files.</p> <h3>match_strings</h3>
<p>Compare 2 strings and return how closely they match.</p>
<p>Returns a vlaue between 0 and 1, weighted for string length.</p> <h3>update_po_all</h3>
<p>Update the PO files for all languages</p> <h3>get_msgs</h3>
<p>Get the strings to translate from an XML::TreeBuilder object</p> <h3>merge_msgs</h3>
<p>Merge translations in to XML</p> <h3>translate</h3>
<p>Replace strings with translated strings.</p> <h3>print_msgs</h3>
<p>Print the translation strings in an XML::TreeBuilder object to a POT file</p> <h3>header</h3>
<p>Returns a valid PO header string.</p> <h3>detag</h3>
<p>Format a string for use in a PO file.</p> <h3>po_report</h3>
<p>Generate translation statistics for the supplied language.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp version Publican File::Path Term::ANSIColor DateTime Locale::PO XML::TreeBuilder String::Similarity</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
