---
title: "CSS::Inliner(3)"
name: "css-inliner"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-inliner/"
description: "CSS::Inliner – Library for converting CSS <style> blocks to inline styles."
---

<p>CSS::Inliner – Library for converting CSS &lt;style&gt; blocks to inline styles.</p> <h2>SYNOPSIS</h2>
<pre><code>use CSS::Inliner;
my $inliner = new CSS::Inliner();
$inliner-&gt;read_file({ filename =&gt; 'myfile.html' });
print $inliner-&gt;inlinify();</code></pre><h2>DESCRIPTION</h2>
<p>Library for converting CSS style blocks into inline styles in an HTML document. Specifically this is intended for the ease of generating HTML emails. This is useful as certain email clients don't support top level &lt;style&gt; declarations despite it being 2017.</p>
<p>NOTE: The development of the this module is currently suspended as the sponsoring entity, MailerMailer LLC, has been sold to j2 Global.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates the Inliner object. Sets up class variables that are used during file parsing/processing. Possible options are:</p>
<p>html_tree - (optional) Pass in a fresh unparsed instance of HTML::Treebuilder</p>
<p>NOTE: Any passed references to HTML::TreeBuilder will be substantially altered by passing it in here...</p>
<p>strip_attrs - (optional) Remove all &quot;id&quot; and &quot;class&quot; attributes during inlining</p>
<p>leave_style - (optional) Leave style/link tags alone within &lt;head&gt; during inlining</p>
<p>relaxed - (optional) Relaxed HTML parsing which will attempt to interpret non-HTML4 documents.</p>
<p>encode_entities - (optional) Encode generated inline-styles (in case they contain HTML meta characters)</p>
<p>ignore_style_type_attr - (optional) Ignore the deprecated type attribute of &quot;style&quot; tag</p>
<p>NOTE: This argument is not compatible with passing an html_tree.</p>
<p>agent - (optional) Pass in a string containing a preferred user-agent, overrides the internal default provided by the module for handling remote documents</p> <h3>fetch_file</h3>
<p>Fetches a remote HTML file that supposedly contains both HTML and a style declaration, properly tags the data with the proper charset as provided by the remote webserver (if any). Subsequently calls the read method automatically.</p>
<p>This method expands all relative urls, as well as fully expands the stylesheet reference within the document.</p>
<p>This method requires you to pass in a params hash that contains a url argument for the requested document. For example:</p>
<p>$self-&gt;fetch_file({ url =&gt; 'http://www.example.com' });</p>
<p>Note that you can specify a user-agent to override the default user-agent of 'Mozilla/4.0' within the constructor. Doing so may avoid certain issues with agent filtering related to quirky webserver configs.</p>
<p>Input Parameters: <br/> url - the desired url for a remote asset presumably containing both html and css <br/> charset - (optional) programmer specified charset for the pass url</p> <h3>read_file</h3>
<p>Opens and reads an HTML file that supposedly contains both HTML and a style declaration, properly tags the data with the proper charset if specified. It subsequently calls the <b>read()</b> method automatically.</p>
<p>This method requires you to pass in a params hash that contains a filename argument. For example:</p>
<p>$self-&gt;read_file({ filename =&gt; 'myfile.html' });</p>
<p>Additionally you can specify the character encoding within the file, for example:</p>
<p>$self-&gt;read_file({ filename =&gt; 'myfile.html', charset =&gt; 'utf8' });</p>
<p>Input Parameters: <br/> filename - name of local file presumably containing both html and css <br/> charset - (optional) programmer specified charset of the passed file</p> <h3>read</h3>
<p>Reads passed html data and parses it. The intermediate data is stored in class variables.</p>
<p>The &lt;style&gt; block is ripped out of the html here, and stored separately. Class/ID/Names used in the markup are left alone.</p>
<p>This method requires you to pass in a params hash that contains scalar html data. For example:</p>
<p>$self-&gt;read({ html =&gt; $html });</p>
<p>NOTE: You are required to pass a properly encoded perl reference to the html data. This method does *not* do the dirty work of encoding the html as utf8 - do that before calling this method.</p>
<p>Input Parameters: <br/> html - scalar presumably containing both html and css <br/> charset - (optional) scalar representing the original charset of the passed html</p> <h3>detect_charset</h3>
<p>Detect the charset of the passed content.</p>
<p>The algorithm present here is roughly based off of the HTML5 W3C working group document, which lays out a recommendation for determining the character set of a received document, which can be seen here under the &quot;determining the character encoding&quot; section: http://www.w3.org/TR/html5/syntax.html</p>
<p>NOTE: In the event that no charset can be identified the library will handle the content as a mix of UTF-8/CP-1252/8859-1/ASCII by attempting to use the Encoding::FixLatin module, as this combination is relatively common in the wild. Finally, if Encoding::FixLatin is unavailable the content will be treated as ASCII.</p>
<p>Input Parameters: <br/> content - scalar presumably containing both html and css <br/> charset - (optional) programmer specified charset for the passed content <br/> ctcharset - (optional) content-type specified charset for content retrieved via a url</p> <h3>decode_characters</h3>
<p>Implement the character decoding algorithm for HTML as outlined by the various working groups</p>
<p>Basically apply best practices for determining the applied character encoding and properly decode it</p>
<p>It is expected that this method will be called before any calls to <b>read()</b></p>
<p>Input Parameters: <br/> content - scalar presumably containing both html and css <br/> charset - known charset for the passed content</p> <h3>inlinify</h3>
<p>Processes the html data that was entered through either 'read' or 'read_file', returns a scalar that contains a composite chunk of html that has inline styles instead of a top level &lt;style&gt; declaration.</p> <h3>query</h3>
<p>Given a particular selector return back the applicable styles</p> <h3>specificity</h3>
<p>Given a particular selector return back the associated selectivity</p> <h3>content_warnings</h3>
<p>Return back any warnings thrown while inlining a given block of content.</p>
<p>Note: content warnings are initialized at inlining time, not at read time. In order to receive back content feedback you must perform inlinify first</p> <h2>AUTHOR</h2>
<pre> Kevin Kamel &lt;kamelkev@underprint.com&gt;
</pre> <h2>CONTRIBUTORS</h2>
<pre> Dave Gray &lt;cpan@doesntsuck.com&gt;
 Vivek Khera &lt;vivek@khera.org&gt;
 Michael Peters &lt;wonko@cpan.org&gt;
 Chelsea Rio &lt;chelseario@gmail.com&gt;
</pre> <h2>LICENSE</h2>
<p>This module is Copyright 2017 Khera Communications, Inc. It is licensed under the same terms as Perl itself.</p>
