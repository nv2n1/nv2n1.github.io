---
title: "HTML::SimpleParse(3)"
name: "html-simpleparse"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-simpleparse/"
description: "HTML::SimpleParse – a bare-bones HTML parser"
---

<p>HTML::SimpleParse – a bare-bones HTML parser</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::SimpleParse;
 # Parse the text into a simple tree
 my $p = new HTML::SimpleParse( $html_text );
 $p-&gt;output;                 # Output the HTML verbatim
 
 $p-&gt;text( $new_text );      # Give it some new HTML to chew on
 $p-&gt;parse                   # Parse the new HTML
 $p-&gt;output;
 my %attrs = HTML::SimpleParse-&gt;parse_args('A="xx" B=3');
 # %attrs is now ('A' =&gt; 'xx', 'B' =&gt; '3')</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple HTML parser. It is similar in concept to HTML::Parser, but it differs from HTML::TreeBuilder in a couple of important ways.</p>
<p>First, HTML::TreeBuilder knows which tags can contain other tags, which start tags have corresponding end tags, which tags can exist only in the &lt;HEAD&gt; portion of the document, and so forth. HTML::SimpleParse does not know any of these things. It just finds tags and text in the HTML you give it, it does not care about the specific content of these tags (though it does distiguish between different _types_ of tags, such as comments, starting tags like &lt;b&gt;, ending tags like &lt;/b&gt;, and so on).</p>
<p>Second, HTML::SimpleParse does not create a hierarchical tree of HTML content, but rather a simple linear list. It does not pay any attention to balancing start tags with corresponding end tags, or which pairs of tags are inside other pairs of tags.</p>
<p>Because of these characteristics, you can make a very effective HTML filter by sub-classing HTML::SimpleParse. For example, to remove all comments from HTML:</p>

<pre> package NoComment;
 use HTML::SimpleParse;
 @ISA = qw(HTML::SimpleParse);
 sub output_comment {}
 
 package main;
 NoComment-&gt;new($some_html)-&gt;output;
</pre>
<p>Historically, I started the HTML::SimpleParse project in part because of a misunderstanding about HTML::Parser's functionality. Many aspects of these two modules actually overlap. I continue to maintain the HTML::SimpleParse module because people seem to be depending on it, and because beginners sometimes find HTML::SimpleParse to be simpler than HTML::Parser's more powerful interface. People also seem to get a fair amount of usage out of the &quot;parse_args()&quot; method directly.</p> <h3>Methods</h3>
<ul> <li>new  <pre> $p = new HTML::SimpleParse( $some_html );
    </pre> <p>Creates a new HTML::SimpleParse object. Optionally takes one argument, a string containing some HTML with which to initialize the object. If you give it a non-empty string, the HTML will be parsed into a tree and ready for outputting.</p> <p>Can also take a list of attributes, such as</p>  <pre> $p = new HTML::SimpleParse( $some_html, 'fix_case' =&gt; -1);
    </pre> <p>See the &quot;parse_args()&quot; method below for an explanation of this attribute.</p> </li> <li>text  <pre> $text = $p-&gt;text;
 $p-&gt;text( $new_text );
    </pre> <p>Get or set the contents of the HTML to be parsed.</p> </li> <li>tree  <pre> foreach ($p-&gt;tree) { ... }
    </pre> <p>Returns a list of all the nodes in the tree, in case you want to step through them manually or something. Each node in the tree is an anonymous hash with (at least) three data members, $node-&gt;{type} (is this a comment, a start tag, an end tag, etc.), $node-&gt;{content} (all the text between the angle brackets, verbatim), and $node-&gt;{offset} (number of bytes from the beginning of the string).</p> <p>The possible values of $node-&gt;{type} are &quot;text&quot;, &quot;starttag&quot;, &quot;endtag&quot;, &quot;ssi&quot;, and &quot;markup&quot;.</p> </li> <li>parse  <pre> $p-&gt;parse;
    </pre> <p>Once an object has been initialized with some text, call $p-&gt;parse and a tree will be created. After the tree is created, you can call $p-&gt;output. If you feed some text to the <b>new()</b> method, parse will be called automatically during your object's construction.</p> </li> <li>parse_args  <pre> %hash = $p-&gt;parse_args( $arg_string );
    </pre> <p>This routine is handy for parsing the contents of an HTML tag into key=value pairs. For instance:</p>  <pre>  $text = 'type=checkbox checked name=flavor value=&quot;chocolate or strawberry&quot;';
  %hash = $p-&gt;parse_args( $text );
  # %hash is ( TYPE=&gt;'checkbox', CHECKED=&gt;undef, NAME=&gt;'flavor',
  #            VALUE=&gt;'chocolate or strawberry' )
    </pre> <p>Note that the position of the last m//g search on the string (the value returned by Perl's <b>pos()</b> function) will be altered by the parse_args function, so make sure you take that into account if (in the above example) you do &quot;$text =~ m/something/g&quot;.</p> <p>The <b>parse_args()</b> method can be run as either an object method or as a class method, i.e. as either $p-&gt;parse_args(...) or HTML::SimpleParse-&gt;parse_args(...).</p> <p>HTML attribute lists are supposed to be case-insensitive with respect to attribute names. To achieve this behavior, <b>parse_args()</b> respects the 'fix_case' flag, which can be set either as a package global $FIX_CASE, or as a class member datum 'fix_case'. If set to 0, no case conversion is done. If set to 1, all keys are converted to upper case. If set to -1, all keys are converted to lower case. The default is 1, i.e. all keys are uppercased.</p> <p>If an attribute takes no value (like &quot;checked&quot; in the above example) then it will still have an entry in the returned hash, but its value will be &quot;undef&quot;. For example:</p>  <pre>  %hash = $p-&gt;parse_args('type=checkbox checked name=banana value=&quot;&quot;');
  # $hash{CHECKED} is undef, but $hash{VALUE} is &quot;&quot;
    </pre> <p>This method actually returns a list (not a hash), so duplicate attributes and order will be preserved if you want them to be:</p>  <pre> @hash = $p-&gt;parse_args(&quot;name=family value=gwen value=mom value=pop&quot;);
 # @hash is qw(NAME family VALUE gwen VALUE mom VALUE pop)
    </pre> </li> <li>output  <pre> $p-&gt;output;
    </pre> <p>This will output the contents of the HTML, passing the real work off to the output_text, output_comment, etc. functions. If you do not override any of these methods, this module will output the exact text that it parsed into a tree in the first place.</p> </li> <li>get_output  <pre> print $p-&gt;get_output
    </pre> <p>Similar to $p-&gt;<b>output()</b>, but returns its result instead of printing it.</p> </li> <li>execute  <pre> foreach ($p-&gt;tree) {
    print $p-&gt;execute($_);
 }
    </pre> <p>Executes a single node in the HTML parse tree. Useful if you want to loop through the nodes and output them individually.</p> </li>
</ul>
<p>The following methods do the actual outputting of the various parts of the HTML. Override some of them if you want to change the way the HTML is output. For instance, to strip comments from the HTML, override the output_comment method like so:</p>

<pre> # In subclass:
 sub output_comment { }  # Does nothing
</pre>
<ul> <li>output_text</li> <li>output_comment</li> <li>output_endtag</li> <li>output_starttag</li> <li>output_markup</li> <li>output_ssi</li>
</ul> <h2>CAVEATS</h2>
<p>Please do not assume that the interface here is stable. This is a first pass, and I'm still trying to incorporate suggestions from the community. If you employ this module somewhere, make doubly sure before upgrading that none of your code breaks when you use the newer version.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Embedded &gt;s are broken <p>Won't handle tags with embedded &gt;s in them, like &lt;input name=expr value=&quot;x &gt; y&quot;&gt;. This will be fixed in a future version, probably by using the parse_args method. Suggestions are welcome.</p> </dd>
</dl> <h2>TO DO</h2>
<ul> <li>extensibility <p>Based on a suggestion from Randy Harmon (thanks), I'd like to make it easier for subclasses of SimpleParse to pick out other kinds of HTML blocks, i.e. extend the set {text, comment, endtag, starttag, markup, ssi} to include more members. Currently the only easy way to do that is by overriding the &quot;parse&quot; method:</p>  <pre> sub parse {  # In subclass
    my $self = $_[0];
    $self-&gt;SUPER::parse(@_);
    foreach ($self-&gt;tree) {
       if ($_-&gt;{content} =~ m#^a\s+#i) {
          $_-&gt;{type} = 'anchor_start';
       }
    }
 }
 sub output_anchor_start {
    # Whatever you want...
 }
    </pre> <p>Alternatively, this feature might be implemented by hanging attatchments onto the parsing loop, like this:</p>  <pre> my $parser = new SimpleParse( $html_text );
 $regex = '&lt;(a\s+.*?)&gt;';
 $parser-&gt;watch_for( 'anchor_start', $regex );
 
 sub SimpleParse::output_anchor_start {
    # Whatever you want...
 }
    </pre> <p>I think I like that idea better. If you wanted to, you could make a subclass with output_anchor_start as one of its methods, and put the -&gt;watch_for stuff in the constructor.</p> </li> <li>reading from filehandles <p>It would be nice if you could initialize an object by giving it a filehandle or filename instead of the text itself.</p> </li> <li>tests <p>I need to write a few tests that run under &quot;make test&quot;.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Ken Williams &lt;ken@forum.swarthmore.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998 Swarthmore College. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
