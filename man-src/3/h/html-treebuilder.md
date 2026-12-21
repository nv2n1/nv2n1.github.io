---
title: "HTML::TreeBuilder(3)"
name: "html-treebuilder"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-treebuilder/"
description: "HTML::TreeBuilder – Parser that builds a HTML syntax tree"
---

<p>HTML::TreeBuilder – Parser that builds a HTML syntax tree</p> <h2>VERSION</h2>
<p>This document describes version 5.07 of HTML::TreeBuilder, released August 31, 2017 as part of HTML-Tree.</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::TreeBuilder 5 -weak; # Ensure weak references in use
  foreach my $file_name (@ARGV) {
    my $tree = HTML::TreeBuilder-&gt;new; # empty tree
    $tree-&gt;parse_file($file_name);
    print "Hey, here's a dump of the parse tree of $file_name:\n";
    $tree-&gt;dump; # a method we inherit from HTML::Element
    print "And here it is, bizarrely rerendered as HTML:\n",
      $tree-&gt;as_HTML, "\n";
    # Now that we're done with it, we must destroy it.
    # $tree = $tree-&gt;delete; # Not required with weak references
  }</code></pre><h2>DESCRIPTION</h2>
<p>(This class is part of the HTML::Tree dist.)</p>
<p>This class is for HTML syntax trees that get built out of HTML source. The way to use it is to:</p>
<p>1. start a new (empty) HTML::TreeBuilder object,</p>
<p>2. then use one of the methods from HTML::Parser (presumably with &quot;$tree-&gt;parse_file($filename)&quot; for files, or with &quot;$tree-&gt;parse($document_content)&quot; and &quot;$tree-&gt;eof&quot; if you've got the content in a string) to parse the HTML document into the tree $tree.</p>
<p>(You can combine steps 1 and 2 with the &quot;new_from_file&quot; or &quot;new_from_content&quot; methods.)</p>
<p>2b. call &quot;$root-&gt;elementify()&quot; if you want.</p>
<p>3. do whatever you need to do with the syntax tree, presumably involving traversing it looking for some bit of information in it,</p>
<p>4. previous versions of HTML::TreeBuilder required you to call &quot;$tree-&gt;delete()&quot; to erase the contents of the tree from memory when you're done with the tree. This is not normally required anymore. See &quot;Weak References&quot; in HTML::Element for details.</p> <h2>ATTRIBUTES</h2>
<p>Most of the following attributes native to HTML::TreeBuilder control how parsing takes place; they should be set <i>before</i> you try parsing into the given object. You can set the attributes by passing a TRUE or FALSE value as argument. E.g., &quot;$root-&gt;implicit_tags&quot; returns the current setting for the &quot;implicit_tags&quot; option, &quot;$root-&gt;implicit_tags(1)&quot; turns that option on, and &quot;$root-&gt;implicit_tags(0)&quot; turns it off.</p> <h3>implicit_tags</h3>
<p>Setting this attribute to true will instruct the parser to try to deduce implicit elements and implicit end tags. If it is false you get a parse tree that just reflects the text as it stands, which is unlikely to be useful for anything but quick and dirty parsing. (In fact, I'd be curious to hear from anyone who finds it useful to have &quot;implicit_tags&quot; set to false.) Default is true.</p>
<p>Implicit elements have the &quot;implicit&quot; in HTML::Element attribute set.</p> <h3>implicit_body_p_tag</h3>
<p>This controls an aspect of implicit element behavior, if &quot;implicit_tags&quot; is on: If a text element (PCDATA) or a phrasal element (such as &quot;&lt;em&gt;&quot;) is to be inserted under &quot;&lt;body&gt;&quot;, two things can happen: if &quot;implicit_body_p_tag&quot; is true, it's placed under a new, implicit &quot;&lt;p&gt;&quot; tag. (Past DTDs suggested this was the only correct behavior, and this is how past versions of this module behaved.) But if &quot;implicit_body_p_tag&quot; is false, nothing is implicated -- the PCDATA or phrasal element is simply placed under &quot;&lt;body&gt;&quot;. Default is false.</p> <h3>no_expand_entities</h3>
<p>This attribute controls whether entities are decoded during the initial parse of the source. Enable this if you don't want entities decoded to their character value. e.g. '&amp;amp;' is decoded to '&amp;' by default, but will be unchanged if this is enabled. Default is false (entities will be decoded.)</p> <h3>ignore_unknown</h3>
<p>This attribute controls whether unknown tags should be represented as elements in the parse tree, or whether they should be ignored. Default is true (to ignore unknown tags.)</p> <h3>ignore_text</h3>
<p>Do not represent the text content of elements. This saves space if all you want is to examine the structure of the document. Default is false.</p> <h3>ignore_ignorable_whitespace</h3>
<p>If set to true, TreeBuilder will try to avoid creating ignorable whitespace text nodes in the tree. Default is true. (In fact, I'd be interested in hearing if there's ever a case where you need this off, or where leaving it on leads to incorrect behavior.)</p> <h3>no_space_compacting</h3>
<p>This determines whether TreeBuilder compacts all whitespace strings in the document (well, outside of PRE or TEXTAREA elements), or leaves them alone. Normally (default, value of 0), each string of contiguous whitespace in the document is turned into a single space. But that's not done if &quot;no_space_compacting&quot; is set to 1.</p>
<p>Setting &quot;no_space_compacting&quot; to 1 might be useful if you want to read in a tree just to make some minor changes to it before writing it back out.</p>
<p>This method is experimental. If you use it, be sure to report any problems you might have with it.</p> <h3>p_strict</h3>
<p>If set to true (and it defaults to false), TreeBuilder will take a narrower than normal view of what can be under a &quot;&lt;p&gt;&quot; element; if it sees a non-phrasal element about to be inserted under a &quot;&lt;p&gt;&quot;, it will close that &quot;&lt;p&gt;&quot;. Otherwise it will close &quot;&lt;p&gt;&quot; elements only for other &quot;&lt;p&gt;&quot;'s, headings, and &quot;&lt;form&gt;&quot; (although the latter may be removed in future versions).</p>
<p>For example, when going thru this snippet of code,</p>

<pre>  &lt;p&gt;stuff
  &lt;ul&gt;
</pre>
<p>TreeBuilder will normally (with &quot;p_strict&quot; false) put the &quot;&lt;ul&gt;&quot; element under the &quot;&lt;p&gt;&quot; element. However, with &quot;p_strict&quot; set to true, it will close the &quot;&lt;p&gt;&quot; first.</p>
<p>In theory, there should be strictness options like this for other/all elements besides just &quot;&lt;p&gt;&quot;; but I treat this as a special case simply because of the fact that &quot;&lt;p&gt;&quot; occurs so frequently and its end-tag is omitted so often; and also because application of strictness rules at parse-time across all elements often makes tiny errors in HTML coding produce drastically bad parse-trees, in my experience.</p>
<p>If you find that you wish you had an option like this to enforce content-models on all elements, then I suggest that what you want is content-model checking as a stage after TreeBuilder has finished parsing.</p> <h3>store_comments</h3>
<p>This determines whether TreeBuilder will normally store comments found while parsing content into $root. Currently, this is off by default.</p> <h3>store_declarations</h3>
<p>This determines whether TreeBuilder will normally store markup declarations found while parsing content into $root. This is on by default.</p> <h3>store_pis</h3>
<p>This determines whether TreeBuilder will normally store processing instructions found while parsing content into $root -- assuming a recent version of HTML::Parser (old versions won't parse PIs correctly). Currently, this is off (false) by default.</p>
<p>It is somewhat of a known bug (to be fixed one of these days, if anyone needs it?) that PIs in the preamble (before the &quot;&lt;html&gt;&quot; start-tag) end up actually <i>under</i> the &quot;&lt;html&gt;&quot; element.</p> <h3>warn</h3>
<p>This determines whether syntax errors during parsing should generate warnings, emitted via Perl's &quot;warn&quot; function.</p>
<p>This is off (false) by default.</p> <h2>METHODS</h2>
<p>Objects of this class inherit the methods of both HTML::Parser and HTML::Element. The methods inherited from HTML::Parser are used for building the HTML tree, and the methods inherited from HTML::Element are what you use to scrutinize the tree. Besides this (HTML::TreeBuilder) documentation, you must also carefully read the HTML::Element documentation, and also skim the HTML::Parser documentation -- probably only its parse and parse_file methods are of interest.</p> <h3>new_from_file</h3>
<pre>  $root = HTML::TreeBuilder-&gt;new_from_file($filename_or_filehandle);
</pre>
<p>This &quot;shortcut&quot; constructor merely combines constructing a new object (with the &quot;new&quot; method, below), and calling &quot;$new-&gt;parse_file(...)&quot; on it. Returns the new object. Note that this provides no way of setting any parse options like &quot;store_comments&quot; (for that, call &quot;new&quot;, and then set options, before calling &quot;parse_file&quot;). See the notes (below) on parameters to &quot;parse_file&quot;.</p>
<p>If HTML::TreeBuilder is unable to read the file, then &quot;new_from_file&quot; dies. The error can also be found in $!. (This behavior is new in HTML-Tree 5. Previous versions returned a tree with only implicit elements.)</p> <h3>new_from_content</h3>
<pre>  $root = HTML::TreeBuilder-&gt;new_from_content(...);
</pre>
<p>This &quot;shortcut&quot; constructor merely combines constructing a new object (with the &quot;new&quot; method, below), and calling &quot;for(...){$new-&gt;parse($_)}&quot; and &quot;$new-&gt;eof&quot; on it. Returns the new object. Note that this provides no way of setting any parse options like &quot;store_comments&quot; (for that, call &quot;new&quot;, and then set options, before calling &quot;parse&quot;). Example usages: &quot;HTML::TreeBuilder-&gt;new_from_content(@lines)&quot;, or &quot;HTML::TreeBuilder-&gt;new_from_content($content)&quot;.</p> <h3>new_from_url</h3>
<pre>  $root = HTML::TreeBuilder-&gt;new_from_url($url)
</pre>
<p>This &quot;shortcut&quot; constructor combines constructing a new object (with the &quot;new&quot; method, below), loading LWP::UserAgent, fetching the specified URL, and calling &quot;$new-&gt;parse( $response-&gt;decoded_content)&quot; and &quot;$new-&gt;eof&quot; on it. Returns the new object. Note that this provides no way of setting any parse options like &quot;store_comments&quot;.</p>
<p>If LWP is unable to fetch the URL, or the response is not HTML (as determined by &quot;content_is_html&quot; in HTTP::Headers), then &quot;new_from_url&quot; dies, and the HTTP::Response object is found in $HTML::TreeBuilder::lwp_response.</p>
<p>You must have installed LWP::UserAgent for this method to work. LWP is not installed automatically, because it's a large set of modules and you might not need it.</p> <h3>new</h3>
<pre>  $root = HTML::TreeBuilder-&gt;new();
</pre>
<p>This creates a new HTML::TreeBuilder object. This method takes no attributes.</p> <h3>parse_file</h3>
<pre> $root-&gt;parse_file(...)
</pre>
<p>[An important method inherited from HTML::Parser, which see. Current versions of HTML::Parser can take a filespec, or a filehandle object, like *FOO, or some object from class IO::Handle, IO::File, IO::Socket) or the like. I think you should check that a given file exists <i>before</i> calling &quot;$root-&gt;parse_file($filespec)&quot;.]</p>
<p>When you pass a filename to &quot;parse_file&quot;, HTML::Parser opens it in binary mode, which means it's interpreted as Latin-1 (ISO-8859-1). If the file is in another encoding, like UTF-8 or UTF-16, this will not do the right thing.</p>
<p>One solution is to open the file yourself using the proper &quot;:encoding&quot; layer, and pass the filehandle to &quot;parse_file&quot;. You can automate this process by using &quot;html_file&quot; in IO::HTML, which will use the HTML5 encoding sniffing algorithm to automatically determine the proper &quot;:encoding&quot; layer and apply it.</p>
<p>In the next major release of HTML-Tree, I plan to have it use IO::HTML automatically. If you really want your file opened in binary mode, you should open it yourself and pass the filehandle to &quot;parse_file&quot;.</p>
<p>The return value is &quot;undef&quot; if there's an error opening the file. In that case, the error will be in $!.</p> <h3>parse</h3>
<pre>  $root-&gt;parse(...)
</pre>
<p>[A important method inherited from HTML::Parser, which see. See the note below for &quot;$root-&gt;eof()&quot;.]</p> <h3>eof</h3>
<pre>  $root-&gt;eof();
</pre>
<p>This signals that you're finished parsing content into this tree; this runs various kinds of crucial cleanup on the tree. This is called <i>for you</i> when you call &quot;$root-&gt;parse_file(...)&quot;, but not when you call &quot;$root-&gt;parse(...)&quot;. So if you call &quot;$root-&gt;parse(...)&quot;, then you <i>must</i> call &quot;$root-&gt;eof()&quot; once you've finished feeding all the chunks to &quot;parse(...)&quot;, and before you actually start doing anything else with the tree in $root.</p> <h3>parse_content</h3>
<pre>  $root-&gt;parse_content(...);
</pre>
<p>Basically a handy alias for &quot;$root-&gt;parse(...); $root-&gt;eof&quot;. Takes the exact same arguments as &quot;$root-&gt;parse()&quot;.</p> <h3>delete</h3>
<pre>  $root-&gt;delete();
</pre>
<p>[A previously important method inherited from HTML::Element, which see.]</p> <h3>elementify</h3>
<pre>  $root-&gt;elementify();
</pre>
<p>This changes the class of the object in $root from HTML::TreeBuilder to the class used for all the rest of the elements in that tree (generally HTML::Element). Returns $root.</p>
<p>For most purposes, this is unnecessary, but if you call this after (after!!) you've finished building a tree, then it keeps you from accidentally trying to call anything but HTML::Element methods on it. (I.e., if you accidentally call &quot;$root-&gt;parse_file(...)&quot; on the already-complete and elementified tree, then instead of charging ahead and <i>wreaking havoc</i>, it'll throw a fatal error -- since $root is now an object just of class HTML::Element which has no &quot;parse_file&quot; method.</p>
<p>Note that &quot;elementify&quot; currently deletes all the private attributes of $root except for &quot;_tag&quot;, &quot;_parent&quot;, &quot;_content&quot;, &quot;_pos&quot;, and &quot;_implicit&quot;. If anyone requests that I change this to leave in yet more private attributes, I might do so, in future versions.</p> <h3>guts</h3>
<pre> @nodes = $root-&gt;guts();
 $parent_for_nodes = $root-&gt;guts();
</pre>
<p>In list context (as in the first case), this method returns the topmost non-implicit nodes in a tree. This is useful when you're parsing HTML code that you know doesn't expect an HTML document, but instead just a fragment of an HTML document. For example, if you wanted the parse tree for a file consisting of just this:</p>

<pre>  &lt;li&gt;I like pie!
</pre>
<p>Then you would get that with &quot;@nodes = $root-&gt;guts();&quot;. It so happens that in this case, @nodes will contain just one element object, representing the &quot;&lt;li&gt;&quot; node (with &quot;I like pie!&quot; being its text child node). However, consider if you were parsing this:</p>

<pre>  &lt;hr&gt;Hooboy!&lt;hr&gt;
</pre>
<p>In that case, &quot;$root-&gt;guts()&quot; would return three items: an element object for the first &quot;&lt;hr&gt;&quot;, a text string &quot;Hooboy!&quot;, and another &quot;&lt;hr&gt;&quot; element object.</p>
<p>For cases where you want definitely one element (so you can treat it as a &quot;document fragment&quot;, roughly speaking), call &quot;guts()&quot; in scalar context, as in &quot;$parent_for_nodes = $root-&gt;guts()&quot;. That works like &quot;guts()&quot; in list context; in fact, &quot;guts()&quot; in list context would have returned exactly one value, and if it would have been an object (as opposed to a text string), then that's what &quot;guts&quot; in scalar context will return. Otherwise, if &quot;guts()&quot; in list context would have returned no values at all, then &quot;guts()&quot; in scalar context returns undef. In all other cases, &quot;guts()&quot; in scalar context returns an implicit &quot;&lt;div&gt;&quot; element node, with children consisting of whatever nodes &quot;guts()&quot; in list context would have returned. Note that that may detach those nodes from $root's tree.</p> <h3>disembowel</h3>
<pre>  @nodes = $root-&gt;disembowel();
  $parent_for_nodes = $root-&gt;disembowel();
</pre>
<p>The &quot;disembowel()&quot; method works just like the &quot;guts()&quot; method, except that disembowel definitively destroys the tree above the nodes that are returned. Usually when you want the guts from a tree, you're just going to toss out the rest of the tree anyway, so this saves you the bother. (Remember, &quot;disembowel&quot; means &quot;remove the guts from&quot;.)</p> <h2>INTERNAL METHODS</h2>
<p>You should not need to call any of the following methods directly.</p> <h3>element_class</h3>
<pre>  $classname = $h-&gt;element_class;
</pre>
<p>This method returns the class which will be used for new elements. It defaults to HTML::Element, but can be overridden by subclassing or esoteric means best left to those will will read the source and then not complain when those esoteric means change. (Just subclass.)</p> <h3>comment</h3>
<p>Accept a &quot;here's a comment&quot; signal from HTML::Parser.</p> <h3>declaration</h3>
<p>Accept a &quot;here's a markup declaration&quot; signal from HTML::Parser.</p> <h3>done</h3>
<p>TODO: document</p> <h3>end</h3>
<p>Either: Accept an end-tag signal from HTML::Parser Or: Method for closing currently open elements in some fairly complex way, as used by other methods in this class.</p>
<p>TODO: Why is this hidden?</p> <h3>process</h3>
<p>Accept a &quot;here's a PI&quot; signal from HTML::Parser.</p> <h3>start</h3>
<p>Accept a signal from HTML::Parser for start-tags.</p>
<p>TODO: Why is this hidden?</p> <h3>stunt</h3>
<p>TODO: document</p> <h3>stunted</h3>
<p>TODO: document</p> <h3>text</h3>
<p>Accept a &quot;here's a text token&quot; signal from HTML::Parser.</p>
<p>TODO: Why is this hidden?</p> <h3>tighten_up</h3>
<p>Legacy</p>
<p>Redirects to &quot;delete_ignorable_whitespace&quot; in HTML::Element.</p> <h3>warning</h3>
<p>Wrapper for CORE::warn</p>
<p>TODO: why not just use carp?</p> <h2>SUBROUTINES</h2> <h3>DEBUG</h3>
<p>Are we in Debug mode? This is a constant subroutine, to allow compile-time optimizations. To control debug mode, set $HTML::TreeBuilder::DEBUG <i>before</i> loading HTML::TreeBuilder.</p> <h2>HTML AND ITS DISCONTENTS</h2>
<p>HTML is rather harder to parse than people who write it generally suspect.</p>
<p>Here's the problem: HTML is a kind of SGML that permits &quot;minimization&quot; and &quot;implication&quot;. In short, this means that you don't have to close every tag you open (because the opening of a subsequent tag may implicitly close it), and if you use a tag that can't occur in the context you seem to using it in, under certain conditions the parser will be able to realize you mean to leave the current context and enter the new one, that being the only one that your code could correctly be interpreted in.</p>
<p>Now, this would all work flawlessly and unproblematically if: 1) all the rules that both prescribe and describe HTML were (and had been) clearly set out, and 2) everyone was aware of these rules and wrote their code in compliance to them.</p>
<p>However, it didn't happen that way, and so most HTML pages are difficult if not impossible to correctly parse with nearly any set of straightforward SGML rules. That's why the internals of HTML::TreeBuilder consist of lots and lots of special cases -- instead of being just a generic SGML parser with HTML DTD rules plugged in.</p> <h2>TRANSLATIONS?</h2>
<p>The techniques that HTML::TreeBuilder uses to perform what I consider very robust parses on everyday code are not things that can work only in Perl. To date, the algorithms at the center of HTML::TreeBuilder have been implemented only in Perl, as far as I know; and I don't foresee getting around to implementing them in any other language any time soon.</p>
<p>If, however, anyone is looking for a semester project for an applied programming class (or if they merely enjoy <i>extra-curricular</i> masochism), they might do well to see about choosing as a topic the implementation/adaptation of these routines to any other interesting programming language that you feel currently suffers from a lack of robust HTML-parsing. I welcome correspondence on this subject, and point out that one can learn a great deal about languages by trying to translate between them, and then comparing the result.</p>
<p>The HTML::TreeBuilder source may seem long and complex, but it is rather well commented, and symbol names are generally self-explanatory. (You are encouraged to read the Mozilla HTML parser source for comparison.) Some of the complexity comes from little-used features, and some of it comes from having the HTML tokenizer (HTML::Parser) being a separate module, requiring somewhat of a different interface than you'd find in a combined tokenizer and tree-builder. But most of the length of the source comes from the fact that it's essentially a long list of special cases, with lots and lots of sanity-checking, and sanity-recovery -- because, as Roseanne Rosannadanna once said, &quot;it's always <i>something</i>&quot;.</p>
<p>Users looking to compare several HTML parsers should look at the source for Raggett's Tidy (&quot;&lt;http://www.w3.org/People/Raggett/tidy/&gt;&quot;), Mozilla (&quot;&lt;http://www.mozilla.org/&gt;&quot;), and possibly root around the browsers section of Yahoo to find the various open-source ones (&quot;&lt;http://dir.yahoo.com/Computers_and_Internet/Software/Internet/World_Wide_Web/Browsers/&gt;&quot;).</p> <h2>BUGS</h2>
<p>* Framesets seem to work correctly now. Email me if you get a strange parse from a document with framesets.</p>
<p>* Really bad HTML code will, often as not, make for a somewhat objectionable parse tree. Regrettable, but unavoidably true.</p>
<p>* If you're running with &quot;implicit_tags&quot; off (God help you!), consider that &quot;$tree-&gt;content_list&quot; probably contains the tree or grove from the parse, and not $tree itself (which will, oddly enough, be an implicit &quot;&lt;html&gt;&quot; element). This seems counter-intuitive and problematic; but seeing as how almost no HTML ever parses correctly with &quot;implicit_tags&quot; off, this interface oddity seems the least of your problems.</p> <h2>BUG REPORTS</h2>
<p>When a document parses in a way different from how you think it should, I ask that you report this to me as a bug. The first thing you should do is copy the document, trim out as much of it as you can while still producing the bug in question, and <i>then</i> email me that mini-document <i>and</i> the code you're using to parse it, to the HTML::Tree bug queue at &quot;&lt;bug-html-tree at rt.cpan.org&gt;&quot;.</p>
<p>Include a note as to how it parses (presumably including its &quot;$tree-&gt;dump&quot; output), and then a <i>careful and clear</i> explanation of where you think the parser is going astray, and how you would prefer that it work instead.</p> <h2>SEE ALSO</h2>
<p>For more information about the HTML-Tree distribution: HTML::Tree.</p>
<p>Modules used by HTML::TreeBuilder: HTML::Parser, HTML::Element, HTML::Tagset.</p>
<p>For converting between XML::DOM::Node, HTML::Element, and XML::Element trees: HTML::DOMbo.</p>
<p>For opening a HTML file with automatic charset detection: IO::HTML.</p> <h2>AUTHOR</h2>
<p>Current maintainers:</p>
<ul> <li>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</li> <li>Jeff Fearn &quot;&lt;jfearn AT cpan.org&gt;&quot;</li>
</ul>
<p>Original HTML-Tree author:</p>
<dl> 
<dt>•</dt> 
<dd>Gisle Aas</dd>
</dl>
<p>Former maintainers:</p>
<ul> <li>Sean M. Burke</li> <li>Andy Lester</li> <li>Pete Krawczyk &quot;&lt;petek AT cpan.org&gt;&quot;</li>
</ul>
<p>You can follow or contribute to HTML-Tree's development at &lt;https://github.com/kentfredric/HTML-Tree&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1995-1998 Gisle Aas, 1999-2004 Sean M. Burke, 2005 Andy Lester, 2006 Pete Krawczyk, 2010 Jeff Fearn, 2012 Christopher J. Madsen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The programs in this library are distributed in the hope that they will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
