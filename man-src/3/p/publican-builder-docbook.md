---
title: "Publican::Builder::DocBook(3)"
name: "publican-builder-docbook"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-builder-docbook/"
description: "Publican::Builder::DocBook – A module to Convert XML to various output formats"
---

<p>Publican::Builder::DocBook – A module to Convert XML to various output formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican::Builder::DocBook;
    my $builder = Publican::Builder::DocBook-&gt;new();
    $builder-&gt;clean_ids();</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate DocBook XML and convert to other formats.</p> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a new Publican::Builder::DocBook object.</p> <h3>build</h3>
<p>Transform the source in to another format.</p> <h2>#BUGBUG fix templates print( $OUT &lt;&lt;EOL \t\t\t\t\t\t&lt;div class=&quot;group&quot; id=&quot;[% prod %]-[% ver.replace('\\.', '-')%]-$sort&quot;&gt; \t\t\t\t\t\t\t&lt;span&gt;$term&lt;/span&gt; EOL );</h2>
<pre>                                    print( $OUT &lt;&lt;EOL
\t\t\t\t\t\t\t&lt;span&gt;$text&lt;/span&gt;
EOL
                                    ) if ( $text &amp;&amp; $text ne &quot;&quot; );
                                    print( $OUT &lt;&lt;EOL
\t\t\t\t\t\t&lt;/div&gt;
EOL
                                    );
</pre> <h3>transform</h3>
<p>Run XSLT over XML</p> <h3>drupal_transform</h3>
<p>Write csv file for drupal node import</p> <h3>escape_xml</h3>
<p>Escapes an input string so that it can be used in an XML Element.</p> <h3>get_nodes_order</h3>
<p>Get all nodes with id from xml files in order</p> <h3>get_chunk_filename</h3>
<p>Gets the chunked filename for an LibXML::Node in a tree.</p> <h3>convert_num_to_alpha</h3>
<p>Converts a numeric number to an alpha list item. ie 1 -&gt; a, 27 -&gt; aa</p> <h3>build_drupal_book</h3>
<p>Convert each html file into csv a row for drupal.</p> <h3>adjustColumnWidths</h3>
<p>Adjust column widths for XML Tables. Converts hard coded to px and relative withs to %.</p>
<p>FO input:</p>
<p>&quot;&lt;?xml version=\&quot;1.0\&quot;?&gt;\n&lt;fo:table-column xmlns:fo=\&quot;http://www.w3.org/1999/XSL/Format\&quot; column-number=\&quot;1\&quot; column-width=\&quot;1*\&quot;/&gt;\n&lt;fo:table-column xmlns:fo=\&quot;http://www.w3.org/1999/XSL/Format\&quot; column-number=\&quot;2\&quot; column-width=\&quot;2*\&quot;/&gt;\n&lt;fo:table-column xmlns:fo=\&quot;http://www.w3.org/1999/XSL/Format\&quot; column-number=\&quot;3\&quot; column-width=\&quot;1*\&quot;/&gt;\n&lt;fo:table-column xmlns:fo=\&quot;http://www.w3.org/1999/XSL/Format\&quot; column-number=\&quot;4\&quot; column-width=\&quot;3*\&quot;/&gt;\n&quot;</p>
<p>HTML input:</p>
<p>&quot;&lt;?xml version=\&quot;1.0\&quot;?&gt;\n&lt;colgroup xmlns=\&quot;http://www.w3.org/1999/xhtml\&quot;&gt;&lt;col width=\&quot;1*\&quot;/&gt;&lt;col width=\&quot;2*\&quot;/&gt;&lt;col width=\&quot;1*\&quot;/&gt;&lt;col width=\&quot;3*\&quot;/&gt;&lt;/colgroup&gt;\n&quot;</p>
<p>Returns: modified input tree which is XHTML or XML:FO</p> <h3>highlight</h3>
<p>perl_highlight syntax highlighting</p>
<p>Edit highlight_color template in pdf.xsl and .perl_XXX in CSS to change highlight colours</p>
<p>Returns: Modified input tree, which is DocBook XML.</p> <h3>insertCallouts</h3>
<p>XSLT callout function for inserting Callout markup in to verbatim text.</p>
<p>Parameters: 	areaspec: the DocBook areaspec node set 	verbatim: the XHTML/XML:FO tree to place gfx in</p>
<p>Returns: modified $verbatim</p>
<p>BUGBUG: BZ #561618 BUGBUG: The approach taken here does not work for tagged content in the verbatim. BUGBUG: Need to walk the node tree in childnode instead of using it as a string. BUGBUG: make sure class is being set</p> <h3>numberLines</h3>
<p>perl_numberLines XSL function for numbering lines.</p>
<p>Returns: Modified input tree, which is DocBook XML.</p> <h3>web_labels</h3>
<p>Determine if the labels use in the web navigation are different from the names used for packaging.</p> <h3>change_log</h3>
<p>Generate an RPM style change log from $xml_lang/Revision_History.xml</p> <h3>get_abstract</h3>
<p>Return the abstract for the supplied language with all white space truncated.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>get_subtitle</h3>
<p>Return the subtitle for the supplied language with white space truncated.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>get_author_list</h3>
<p>Return the author list for the supplied language.</p> <h3>get_contributors</h3>
<p>Return the contributor hash for the supplied language.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>get_keywords</h3>
<p>Return the contributor hash for the supplied language.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>get_legalnotice</h3>
<p>Return the legal notice for the supplied language.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>get_draft</h3>
<p>Is the book in draft mode?.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>to_html</h3>
<p>Convert an XML::Element node containing DocBook XML directly to HTML text.</p> <h3>headings</h3>
<p>Create an array of all headings in DocBook XML.</p> <h3>links</h3>
<p>Convert DocBook links in to HTML5 anchors.</p> <h3>footnotes</h3>
<p>Convert DocBook footnotes in to HTML5 footnotes.</p> <h3>highlight2</h3>
<p>Highlight code blocks in HTML5.</p>
<p>TODO replace with highlight.js??</p> <h3>number_lines</h3>
<p>Number lines in HTML5 code blocks.</p> <h3>toc</h3>
<p>Create an HTML5 TOC.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp version Publican Publican::XmlClean Publican::Translate File::Path File::pushd File::Find XML::LibXSLT XML::LibXML Cwd Archive::Tar DateTime DateTime::Format::DateParse Syntax::Highlight::Engine::Kate HTML::TreeBuilder HTML::FormatText Term::ANSIColor POSIX</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
