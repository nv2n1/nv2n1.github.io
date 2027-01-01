---
title: "PPI::Document(3)"
name: "ppi-document"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-document/"
description: "PPI::Document – Object representation of a Perl document"
---

<p>PPI::Document – Object representation of a Perl document</p> <h2>INHERITANCE</h2>
<pre>  PPI::Document
  isa PPI::Node
      isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use PPI;
  
  # Load a document from a file
  my $Document = PPI::Document-&gt;new('My/Module.pm');
  
  # Strip out comments
  $Document-&gt;prune('PPI::Token::Comment');
  
  # Find all the named subroutines
  my $sub_nodes = $Document-&gt;find( 
        sub { $_[1]-&gt;isa('PPI::Statement::Sub') and $_[1]-&gt;name }
  );
  my @sub_names = map { $_-&gt;name } @$sub_nodes;
  
  # Save the file
  $Document-&gt;save('My/Module.pm.stripped');</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;PPI::Document&quot; class represents a single Perl &quot;document&quot;. A &quot;PPI::Document&quot; object acts as a root PPI::Node, with some additional methods for loading and saving, and working with the line/column locations of Elements within a file.</p>
<p>The exemption to its PPI::Node-like behavior this is that a &quot;PPI::Document&quot; object can NEVER have a parent node, and is always the root node in a tree.</p> <h3>Storable Support</h3>
<p>&quot;PPI::Document&quot; implements the necessary &quot;STORABLE_freeze&quot; and &quot;STORABLE_thaw&quot; hooks to provide native support for Storable, if you have it installed.</p>
<p>However if you want to clone a Document, you are highly recommended to use the &quot;$Document-&gt;clone&quot; method rather than Storable's &quot;dclone&quot; function (although &quot;dclone&quot; should still work).</p> <h2>METHODS</h2>
<p>Most of the things you are likely to want to do with a Document are probably going to involve the methods from PPI::Node class, of which this is a subclass.</p>
<p>The methods listed here are the remaining few methods that are truly Document-specific.</p> <h3>new</h3>
<pre>  # Simple construction
  $doc = PPI::Document-&gt;new( $filename );
  $doc = PPI::Document-&gt;new( \$source  );
  
  # With the readonly attribute set
  $doc = PPI::Document-&gt;new( $filename,
          readonly =&gt; 1,
  );
</pre>
<p>The &quot;new&quot; constructor takes as argument a variety of different sources of Perl code, and creates a single cohesive Perl &quot;PPI::Document&quot; for it.</p>
<p>If passed a file name as a normal string, it will attempt to load the document from the file.</p>
<p>If passed a reference to a &quot;SCALAR&quot;, this is taken to be source code and parsed directly to create the document.</p>
<p>If passed zero arguments, a &quot;blank&quot; document will be created that contains no content at all.</p>
<p>In all cases, the document is considered to be &quot;anonymous&quot; and not tied back to where it was created from. Specifically, if you create a PPI::Document from a filename, the document will <b>not</b> remember where it was created from.</p>
<p>Returns a &quot;PPI::Document&quot; object, or &quot;undef&quot; if parsing fails. PPI::Exception objects can also be thrown if there are parsing problems.</p>
<p>The constructor also takes attribute flags.</p>
<p><i>readonly</i></p>
<p>Setting &quot;readonly&quot; to true will allow various systems to provide additional optimisations and caching. Note that because &quot;readonly&quot; is an optimisation flag, it is off by default and you will need to explicitly enable it.</p>
<p><i>feature_mods</i></p>
<p>Setting feature_mods with a hashref allows defining perl parsing features to be enabled for the whole document. (e.g. when the code is assumed to be run as a oneliner)</p>
<p><i>custom_feature_includes</i></p>

<pre>  custom_feature_includes =&gt;
    { $my_custom_pragma_name =&gt; { $feature_name =&gt; $feature_provider } }
  
  # e.g.
  custom_feature_includes =&gt;
    { MyStrict =&gt; { try =&gt; &quot;Syntax::Keyword::Try&quot; } }
</pre>
<p>Setting custom_feature_includes with a hashref allows defining include names which act like pragmas that enable parsing features within their scope. This is mostly useful when your work project has its own boilerplate module. The provider is either perl, or the name of a cpan module that implements the feature.</p>
<p>It can also be provided as JSON or YAML in the environment variable PPI_CUSTOM_FEATURE_INCLUDES, like so:</p>

<pre>  PPI_CUSTOM_FEATURE_INCLUDES='MyStrict: {signatures: perl}' \
    perlcritic lib/OurModule.pm
  PPI_CUSTOM_FEATURE_INCLUDES='{&quot;MyStrict&quot;:{&quot;signatures&quot;:&quot;perl&quot;}}' \
    perlcritic lib/OurModule.pm
</pre>
<p><i>custom_feature_include_cb</i></p>

<pre>  custom_feature_include_cb =&gt; sub {
    my ($statement) = @_;
    return $statement-&gt;module eq &quot;MyStrict&quot; ? { signatures =&gt; &quot;perl&quot; } : ();
  },
</pre>
<p>Setting custom_feature_include_cb with a code reference causes all inspections on includes to call that sub before doing any other inspections. The sub can decide to either return a hashref of features to be enabled or disabled, which will be used for the scope the include was called in, or undef to continue with the default inspections. The argument to the sub will be the PPI::Statement::Include object.</p>
<p>This can be useful when your work project has a complex boilerplate module.</p> <h3>set_cache $cache</h3>
<p>As of PPI 1.100, &quot;PPI::Document&quot; supports parser caching.</p>
<p>The default cache class PPI::Cache provides a Storable-based caching or the parsed document based on the MD5 hash of the document as a string.</p>
<p>The static &quot;set_cache&quot; method is used to set the cache object for &quot;PPI::Document&quot; to use when loading documents. It takes as argument a PPI::Cache object (or something that &quot;isa&quot; the same).</p>
<p>If passed &quot;undef&quot;, this method will stop using the current cache, if any.</p>
<p>For more information on caching, see PPI::Cache.</p>
<p>Returns true on success, or &quot;undef&quot; if not passed a valid param.</p> <h3>get_cache</h3>
<p>If a document cache is currently set, the &quot;get_cache&quot; method will return it.</p>
<p>Returns a PPI::Cache object, or &quot;undef&quot; if there is no cache currently set for &quot;PPI::Document&quot;.</p> <h3>filename</h3>
<p>The &quot;filename&quot; accessor returns the name of the file in which the document is stored.</p> <h3>readonly</h3>
<p>The &quot;readonly&quot; attribute indicates if the document is intended to be read-only, and will never be modified. This is an advisory flag, that writers of PPI-related systems may or may not use to enable optimisations and caches for your document.</p>
<p>Returns true if the document is read-only or false if not.</p> <h3>tab_width [ $width ]</h3>
<p>In order to handle support for &quot;location&quot; correctly, &quot;Documents&quot; need to understand the concept of tabs and tab width. The &quot;tab_width&quot; method is used to get and set the size of the tab width.</p>
<p>At the present time, PPI only supports &quot;naive&quot; (width 1) tabs, but we do plan on supporting arbitrary, default and auto-sensing tab widths later.</p>
<p>Returns the tab width as an integer, or &quot;die&quot;s if you attempt to set the tab width.</p> <h3>feature_mods { feature_name =&gt; $provider }</h3> <h3>custom_feature_includes { module_name =&gt; { feature_name =&gt; $provider } }</h3> <h3>custom_feature_include_cb sub { ... }</h3> <h3>save</h3>
<pre>  $document-&gt;save( $file )
</pre>
<p>The &quot;save&quot; method serializes the &quot;PPI::Document&quot; object and saves the resulting Perl document to a file. Returns &quot;undef&quot; on failure to open or write to the file.</p> <h3>serialize</h3>
<p>Unlike the &quot;content&quot; method, which shows only the immediate content within an element, Document objects also have to be able to be written out to a file again.</p>
<p>When doing this we need to take into account some additional factors.</p>
<p>Primarily, we need to handle here-docs correctly, so that are written to the file in the expected place.</p>
<p>The &quot;serialize&quot; method generates the actual file content for a given Document object. The resulting string can be written straight to a file.</p>
<p>Returns the serialized document as a string.</p> <h3>hex_id</h3>
<p>The &quot;hex_id&quot; method generates an unique identifier for the Perl document.</p>
<p>This identifier is basically just the serialized document, with Unix-specific newlines, passed through MD5 to produce a hexadecimal string.</p>
<p>This identifier is used by a variety of systems (such as PPI::Cache and Perl::Metrics) as a unique key against which to store or cache information about a document (or indeed, to cache the document itself).</p>
<p>Returns a 32 character hexadecimal string.</p> <h3>index_locations</h3>
<p>Within a document, all PPI::Element objects can be considered to have a &quot;location&quot;, a line/column position within the document when considered as a file. This position is primarily useful for debugging type activities.</p>
<p>The method for finding the position of a single Element is a bit laborious, and very slow if you need to do it a lot. So the &quot;index_locations&quot; method will index and save the locations of every Element within the Document in advance, making future calls to &lt;PPI::Element::location&gt; virtually free.</p>
<p>Please note that this index should always be cleared using &quot;flush_locations&quot; once you are finished with the locations. If content is added to or removed from the file, these indexed locations will be <b>wrong</b>.</p> <h3>flush_locations</h3>
<p>When no longer needed, the &quot;flush_locations&quot; method clears all location data from the tokens.</p> <h3>normalized</h3>
<p>The &quot;normalized&quot; method is used to generate a &quot;Layer 1&quot; PPI::Document::Normalized object for the current Document.</p>
<p>A &quot;normalized&quot; Perl Document is an arbitrary structure that removes any irrelevant parts of the document and refactors out variations in style, to attempt to approach something that is closer to the &quot;true meaning&quot; of the Document.</p>
<p>See PPI::Normal for more information on document normalization and the tasks for which it is useful.</p>
<p>Returns a PPI::Document::Normalized object, or &quot;undef&quot; on error.</p> <h2>complete</h2>
<p>The &quot;complete&quot; method is used to determine if a document is cleanly structured, all braces are closed, the final statement is fully terminated and all heredocs are fully entered.</p>
<p>Returns true if the document is complete or false if not.</p> <h3>errstr</h3>
<p>For error that occur when loading and saving documents, you can use &quot;errstr&quot;, as either a static or object method, to access the error message.</p>
<p>If a Document loads or saves without error, &quot;errstr&quot; will return false.</p> <h2>TO DO</h2>
<p>- May need to overload some methods to forcefully prevent Document objects becoming children of another Node.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>PPI, &lt;https://web.archive.org/web/20230911221703/http://ali.as/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
