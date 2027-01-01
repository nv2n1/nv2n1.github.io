---
title: "HTML::TokeParser::Simple(3)"
name: "html-tokeparser-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser-simple/"
description: "HTML::TokeParser::Simple – Easy to use \"HTML::TokeParser\" interface"
---

<p>HTML::TokeParser::Simple – Easy to use &quot;HTML::TokeParser&quot; interface</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::TokeParser::Simple;
 my $p = HTML::TokeParser::Simple-&gt;new( $somefile );
 while ( my $token = $p-&gt;get_token ) {
     # This prints all text in an HTML doc (i.e., it strips the HTML)
     next unless $token-&gt;is_text;
     print $token-&gt;as_is;
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::TokeParser&quot; is an excellent module that's often used for parsing HTML. However, the tokens returned are not exactly intuitive to parse:</p>

<pre> [&quot;S&quot;,  $tag, $attr, $attrseq, $text]
 [&quot;E&quot;,  $tag, $text]
 [&quot;T&quot;,  $text, $is_data]
 [&quot;C&quot;,  $text]
 [&quot;D&quot;,  $text]
 [&quot;PI&quot;, $token0, $text]
</pre>
<p>To simplify this, &quot;HTML::TokeParser::Simple&quot; allows the user ask more intuitive (read: more self-documenting) questions about the tokens returned.</p>
<p>You can also rebuild some tags on the fly. Frequently, the attributes associated with start tags need to be altered, added to, or deleted. This functionality is built in.</p>
<p>Since this is a subclass of &quot;HTML::TokeParser&quot;, all &quot;HTML::TokeParser&quot; methods are available. To truly appreciate the power of this module, please read the documentation for &quot;HTML::TokeParser&quot; and &quot;HTML::Parser&quot;.</p> <h2>CONTRUCTORS</h2> <h3>&quot;new($source)&quot;</h3>
<p>The constructor for &quot;HTML::TokeParser::Simple&quot; can be used just like &quot;HTML::TokeParser&quot;'s constructor:</p>

<pre>  my $parser = HTML::TokeParser::Simple-&gt;new($filename);
  # or
  my $parser = HTML::TokeParser::Simple-&gt;new($filehandle);
  # or
  my $parser = HTML::TokeParser::Simple-&gt;new(\$html_string);
</pre> <h3>&quot;new($source_type, $source)&quot;</h3>
<p>If you wish to be more explicit, there is a new style of constructor available.</p>

<pre>  my $parser = HTML::TokeParser::Simple-&gt;new(file   =&gt; $filename);
  # or
  my $parser = HTML::TokeParser::Simple-&gt;new(handle =&gt; $filehandle);
  # or
  my $parser = HTML::TokeParser::Simple-&gt;new(string =&gt; $html_string);
</pre>
<p>Note that you do not have to provide a reference for the string if using the string constructor.</p>
<p>As a convenience, you can also attempt to fetch the HTML directly from a URL.</p>

<pre>  my $parser = HTML::TokeParser::Simple-&gt;new(url =&gt; 'http://some.url');
</pre>
<p>This method relies on &quot;LWP::Simple&quot;. If this module is not found or the page cannot be fetched, the constructor will &quot;croak()&quot;.</p> <h2>PARSER METHODS</h2> <h3>get_token</h3>
<p>This method will return the next token that &quot;HTML::TokeParser::get_token()&quot; method would return. However, it will be blessed into a class appropriate which represents the token type.</p> <h3>get_tag</h3>
<p>This method will return the next token that &quot;HTML::TokeParser::get_tag()&quot; method would return. However, it will be blessed into either the HTML::TokeParser::Simple::Token::Tag::Start or HTML::TokeParser::Simple::Token::Tag::End class.</p> <h3>peek</h3>
<p>As of version 3.14, you can now &quot;peek()&quot; at the upcomings tokens without affecting the state of the parser. By default, &quot;peek()&quot; will return the text of the next token, but specifying an integer $count will return the text of the next $count tokens.</p>
<p>This is useful when you're trying to debug where you are in a document.</p>

<pre> warn $parser-&gt;peek(3); # show the next 3 tokens
</pre> <h2>ACCESSORS</h2>
<p>The following methods may be called on the token object which is returned, not on the parser object.</p> <h3>Boolean Accessors</h3>
<p>These accessors return true or false.</p>
<ul> <li>&quot;is_tag([$tag])&quot; <p>Use this to determine if you have any tag. An optional &quot;tag type&quot; may be passed. This will allow you to match if it's a <i>particular</i> tag. The supplied tag is case-insensitive.</p>  <pre> if ( $token-&gt;is_tag ) { ... }
    </pre> <p>Optionally, you may pass a regular expression as an argument.</p> </li> <li>&quot;is_start_tag([$tag])&quot; <p>Use this to determine if you have a start tag. An optional &quot;tag type&quot; may be passed. This will allow you to match if it's a <i>particular</i> start tag. The supplied tag is case-insensitive.</p>  <pre> if ( $token-&gt;is_start_tag ) { ... }
 if ( $token-&gt;is_start_tag( 'font' ) ) { ... }
    </pre> <p>Optionally, you may pass a regular expression as an argument. To match all header (h1, h2, ... h6) tags:</p>  <pre> if ( $token-&gt;is_start_tag( qr/^h[123456]$/ ) ) { ... }
    </pre> </li> <li>&quot;is_end_tag([$tag])&quot; <p>Use this to determine if you have an end tag. An optional &quot;tag type&quot; may be passed. This will allow you to match if it's a <i>particular</i> end tag. The supplied tag is case-insensitive.</p> <p>When testing for an end tag, the forward slash on the tag is optional.</p>  <pre> while ( $token = $p-&gt;get_token ) {
   if ( $token-&gt;is_end_tag( 'form' ) ) { ... }
 }
    </pre> <p>Or:</p>  <pre> while ( $token = $p-&gt;get_token ) {
   if ( $token-&gt;is_end_tag( '/form' ) ) { ... }
 }
    </pre> <p>Optionally, you may pass a regular expression as an argument.</p> </li> <li>&quot;is_text()&quot; <p>Use this to determine if you have text. Note that this is <i>not</i> to be confused with the &quot;return_text&quot; (<i>deprecated</i>) method described below! &quot;is_text&quot; will identify text that the user typically sees display in the Web browser.</p> </li> <li>&quot;is_comment()&quot; <p>Are you still reading this? Nobody reads POD. Don't you know you're supposed to go to CLPM, ask a question that's answered in the POD and get flamed? It's a rite of passage.</p> <p>Really.</p> <p>&quot;is_comment&quot; is used to identify comments. See the HTML::Parser documentation for more information about comments. There's more than you might think.</p> </li> <li>&quot;is_declaration()&quot; <p>This will match the DTD at the top of your HTML. (You <i>do</i> use DTD's, don't you?)</p> </li> <li>&quot;is_process_instruction()&quot; <p>Process Instructions are from XML. This is very handy if you need to parse out PHP and similar things with a parser.</p> <p>Currently, there appear to be some problems with process instructions. You can override &quot;HTML::TokeParser::Simple::Token::ProcessInstruction&quot; if you need to.</p> </li> <li>&quot;is_pi()&quot; <p>This is a shorthand for &quot;is_process_instruction()&quot;.</p> </li>
</ul> <h3>Data Accessors</h3>
<p>Some of these were originally &quot;return_&quot; methods, but that name was not only unwieldy, but also went against reasonable conventions. The &quot;get_&quot; methods listed below still have &quot;return_&quot; methods available for backwards compatibility reasons, but they merely call their &quot;get_&quot; counterpart. For example, calling &quot;return_tag()&quot; actually calls &quot;get_tag()&quot; internally.</p>
<ul> <li>&quot;get_tag()&quot; <p>Do you have a start tag or end tag? This will return the type (lower case). Note that this is <i>not</i> the same as the &quot;get_tag()&quot; method on the actual parser object.</p> </li> <li>&quot;get_attr([$attribute])&quot; <p>If you have a start tag, this will return a hash ref with the attribute names as keys and the values as the values.</p> <p>If you pass in an attribute name, it will return the value for just that attribute.</p> <p>Returns false if the token is not a start tag.</p> </li> <li>&quot;get_attrseq()&quot; <p>For a start tag, this is an array reference with the sequence of the attributes, if any.</p> <p>Returns false if the token is not a start tag.</p> </li> <li>&quot;return_text()&quot; <p>This method has been heavily deprecated (for a couple of years) in favor of &quot;as_is&quot;. Programmers were getting confused over the difference between &quot;is_text&quot;, &quot;return_text&quot;, and some parser methods such as &quot;HTML::TokeParser::get_text&quot; and friends.</p> <p>Using this method still succeeds, but will now carp and <b>will be removed</b> in the next major release of this module.</p> </li> <li>&quot;as_is()&quot; <p>This is the exact text of whatever the token is representing.</p> </li> <li>&quot;get_token0()&quot; <p>For processing instructions, this will return the token found immediately after the opening tag. Example: For &lt;?php, &quot;php&quot; will be the start of the returned string.</p> <p>Note that process instruction handling appears to be incomplete in &quot;HTML::TokeParser&quot;.</p> <p>Returns false if the token is not a process instruction.</p> </li>
</ul> <h2>MUTATORS</h2>
<p>The &quot;delete_attr()&quot; and &quot;set_attr()&quot; methods allow the programmer to rewrite start tag attributes on the fly. It should be noted that bad HTML will be &quot;corrected&quot; by this. Specifically, the new tag will have all attributes lower-cased with the values properly quoted.</p>
<p>Self-closing tags (e.g. &lt;hr /&gt;) are also handled correctly. Some older browsers require a space prior to the final slash in a self-closed tag. If such a space is detected in the original HTML, it will be preserved.</p>
<p>Calling a mutator on an token type that does not support that property is a no-op. For example:</p>

<pre> if ($token-&gt;is_comment) {
    $token-&gt;set_attr(foo =&gt; 'bar'); # does nothing
 }
</pre>
<ul> <li>&quot;delete_attr($name)&quot; <p>This method attempts to delete the attribute specified. It will silently fail if called on anything other than a start tag. The argument is case-insensitive, but must otherwise be an exact match of the attribute you are attempting to delete. If the attribute is not found, the method will return without changing the tag.</p>  <pre> # &lt;body bgcolor=&quot;#FFFFFF&quot;&gt;
 $token-&gt;delete_attr('bgcolor');
 print $token-&gt;as_is;
 # &lt;body&gt;
    </pre> <p>After this method is called, if successful, the &quot;as_is()&quot;, &quot;get_attr()&quot; and &quot;get_attrseq()&quot; methods will all return updated results.</p> </li> <li>&quot;set_attr($name,$value)&quot; <p>This method will set the value of an attribute. If the attribute is not found, then &quot;get_attrseq()&quot; will have the new attribute listed at the end.</p>  <pre> # &lt;p&gt;
 $token-&gt;set_attr(class =&gt; 'some_class');
 print $token-&gt;as_is;
 # &lt;p class=&quot;some_class&quot;&gt;
 # &lt;body bgcolor=&quot;#FFFFFF&quot;&gt;
 $token-&gt;set_attr('bgcolor','red');
 print $token-&gt;as_is;
 # &lt;body bgcolor=&quot;red&quot;&gt;
    </pre> <p>After this method is called, if successful, the &quot;as_is()&quot;, &quot;get_attr()&quot; and &quot;get_attrseq()&quot; methods will all return updated results.</p> </li> <li>&quot;set_attr($hashref)&quot; <p>Under the premise that &quot;set_&quot; methods should accept what their corresponding &quot;get_&quot; methods emit, the following works:</p>  <pre>  $tag-&gt;set_attr($tag-&gt;get_attr);
    </pre> <p>Theoretically that's a no-op and for purposes of rendering HTML, it should be. However, internally this calls &quot;$tag-&gt;rewrite_tag&quot;, so see that method to understand how this may affect you.</p> <p>Of course, this is useless if you want to actually change the attributes, so you can do this:</p>  <pre>  my $attrs = {
    class  =&gt; 'headline',
    valign =&gt; 'top'
  };
  $token-&gt;set_attr($attrs) 
    if $token-&gt;is_start_tag('td') &amp;&amp;  $token-&gt;get_attr('class') eq 'stories';
    </pre> </li> <li>&quot;rewrite_tag()&quot; <p>This method rewrites the tag. The tag name and the name of all attributes will be lower-cased. Values that are not quoted with double quotes will be. This may be called on both start or end tags. Note that both &quot;set_attr()&quot; and &quot;delete_attr()&quot; call this method prior to returning.</p> <p>If called on a token that is not a tag, it simply returns. Regardless of how it is called, it returns the token.</p>  <pre> # &lt;body alink=#0000ff BGCOLOR=#ffffff class='none'&gt;
 $token-&gt;rewrite_tag;
 print $token-&gt;as_is;
 # &lt;body alink=&quot;#0000ff&quot; bgcolor=&quot;#ffffff&quot; class=&quot;none&quot;&gt;
    </pre> <p>A quick cleanup of sloppy HTML is now the following:</p>  <pre> my $parser = HTML::TokeParser::Simple-&gt;new( string =&gt; $ugly_html );
 while (my $token = $parser-&gt;get_token) {
     $token-&gt;rewrite_tag;
     print $token-&gt;as_is;
 }
    </pre> </li>
</ul> <h2>PARSER VERSUS TOKENS</h2>
<p>The parser returns tokens that are blessed into appropriate classes. Some people get confused and try to call parser methods on tokens and token methods on the parser. To prevent this, &quot;HTML::TokeParser::Simple&quot; versions 1.4 and above now bless all tokens into appropriate token classes. Please keep this in mind while using this module (and many thanks to PodMaster &lt;http://www.perlmonks.org/index.pl?node_id=107642&gt; for pointing out this issue to me.)</p> <h2>EXAMPLES</h2> <h3>Finding comments</h3>
<p>For some strange reason, your Pointy-Haired Boss (PHB) is convinced that the graphics department is making fun of him by embedding rude things about him in HTML comments. You need to get all HTML comments from the HTML.</p>

<pre> use strict;
 use HTML::TokeParser::Simple;
 my @html_docs = glob( &quot;*.html&quot; );
 open PHB, &quot;&gt; phbreport.txt&quot; or die &quot;Cannot open phbreport for writing: $!&quot;;
 foreach my $doc ( @html_docs ) {
     print &quot;Processing $doc\n&quot;;
     my $p = HTML::TokeParser::Simple-&gt;new( file =&gt; $doc );
     while ( my $token = $p-&gt;get_token ) {
         next unless $token-&gt;is_comment;
         print PHB $token-&gt;as_is, &quot;\n&quot;;
     }
 }
 close PHB;
</pre> <h3>Stripping Comments</h3>
<p>Uh oh. Turns out that your PHB was right for a change. Many of the comments in the HTML weren't very polite. Since your entire graphics department was just fired, it falls on you need to strip those comments from the HTML.</p>

<pre> use strict;
 use HTML::TokeParser::Simple;
 my $new_folder = 'no_comment/';
 my @html_docs  = glob( &quot;*.html&quot; );
 foreach my $doc ( @html_docs ) {
     print &quot;Processing $doc\n&quot;;
     my $new_file = &quot;$new_folder$doc&quot;;
     open PHB, &quot;&gt; $new_file&quot; or die &quot;Cannot open $new_file for writing: $!&quot;;
     my $p = HTML::TokeParser::Simple-&gt;new( $file =&gt; doc );
     while ( my $token = $p-&gt;get_token ) {
         next if $token-&gt;is_comment;
         print PHB $token-&gt;as_is;
     }
     close PHB;
 }
</pre> <h3>Changing form tags</h3>
<p>Your company was foo.com and now is bar.com. Unfortunately, whoever wrote your HTML decided to hardcode &quot;http://www.foo.com/&quot; into the &quot;action&quot; attribute of the form tags. You need to change it to &quot;http://www.bar.com/&quot;.</p>

<pre> use strict;
 use HTML::TokeParser::Simple;
 my $new_folder = 'new_html/';
 my @html_docs  = glob( &quot;*.html&quot; );
 foreach my $doc ( @html_docs ) {
     print &quot;Processing $doc\n&quot;;
     my $new_file = &quot;$new_folder$doc&quot;;
     open FILE, &quot;&gt; $new_file&quot; or die &quot;Cannot open $new_file for writing: $!&quot;;
     my $p = HTML::TokeParser::Simple-&gt;new( file =&gt; $doc );
     while ( my $token = $p-&gt;get_token ) {
         if ( $token-&gt;is_start_tag('form') ) {
             my $action = $token-&gt;get_attr(action);
             $action =~ s/www\.foo\.com/www.bar.com/;
             $token-&gt;set_attr('action', $action);
         }
         print FILE $token-&gt;as_is;
     }
     close FILE;
 }
</pre> <h2>CAVEATS</h2>
<p>For compatibility reasons with &quot;HTML::TokeParser&quot;, methods that return references are violating encapsulation and altering the references directly <b>will</b> alter the state of the object. Subsequent calls to &quot;rewrite_tag()&quot; can thus have unexpected results. Do not alter these references directly unless you are following behavior described in these docs. In the future, certain methods such as &quot;get_attr&quot;, &quot;get_attrseq&quot; and others may return a copy of the reference rather than the original reference. This behavior has not yet been changed in order to maintain compatibility with previous versions of this module. At the present time, your author is not aware of anyone taking advantage of this &quot;feature,&quot; but it's better to be safe than sorry.</p>
<p>Use of $HTML::Parser::VERSION which is less than 3.25 may result in incorrect behavior as older versions do not always handle XHTML correctly. It is the programmer's responsibility to verify that the behavior of this code matches the programmer's needs.</p>
<p>Note that &quot;HTML::Parser&quot; processes text in 512 byte chunks. This sometimes will cause strange behavior and cause text to be broken into more than one token. You can suppress this behavior with the following command:</p>

<pre> $p-&gt;unbroken_text( [$bool] );
</pre>
<p>See the &quot;HTML::Parser&quot; documentation and http://www.perlmonks.org/index.pl?node_id=230667 for more information.</p> <h2>BUGS</h2>
<p>There are no known bugs, but that's no guarantee.</p>
<p>Address bug reports and comments to: &lt;eop_divo_sitruc@yahoo.com&gt;. When sending bug reports, please provide the version of &quot;HTML::Parser&quot;, &quot;HTML::TokeParser&quot;, &quot;HTML::TokeParser::Simple&quot;, the version of Perl, and the version of the operating system you are using.</p>
<p>Reverse the name to email the author.</p> <h2>SUBCLASSING</h2>
<p>You may wish to change the behavior of this module. You probably do not want to subclass &quot;HTML::TokeParser::Simple&quot;. Instead, you'll want to subclass one of the token classes. &quot;HTML::TokeParser::Simple::Token&quot; is the base class for all tokens. Global behavioral changes should go there. Otherwise, see the appropriate token class for the behavior you wish to alter.</p> <h2>SEE ALSO</h2>
<p>HTML::TokeParser::Simple::Token</p>
<p>HTML::TokeParser::Simple::Token::Tag</p>
<p>HTML::TokeParser::Simple::Token::Text</p>
<p>HTML::TokeParser::Simple::Token::Comment</p>
<p>HTML::TokeParser::Simple::Token::Declaration</p>
<p>HTML::TokeParser::Simple::Token::ProcessInstruction</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by Curtis &quot;Ovid&quot; Poe. All rights reserved. This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself</p> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe &lt;eop_divo_sitruc@yahoo.com&gt;</p>
<p>Reverse the name to email the author.</p>
