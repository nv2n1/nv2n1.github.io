---
title: "HTML::TokeParser(3)"
name: "html-tokeparser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tokeparser/"
description: "HTML::TokeParser – Alternative HTML::Parser interface"
---

<p>HTML::TokeParser – Alternative HTML::Parser interface</p> <h2>SYNOPSIS</h2>
<pre><code> require HTML::TokeParser;
 $p = HTML::TokeParser-&gt;new("index.html") ||
      die "Can't open: $!";
 $p-&gt;empty_element_tags(1);  # configure its behaviour
 while (my $token = $p-&gt;get_token) {
     #...
 }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;HTML::TokeParser&quot; is an alternative interface to the &quot;HTML::Parser&quot; class. It is an &quot;HTML::PullParser&quot; subclass with a predeclared set of token types. If you wish the tokens to be reported differently you probably want to use the &quot;HTML::PullParser&quot; directly.</p>
<p>The following methods are available:</p>
<dl> 
<dt>$p = HTML::TokeParser-&gt;new( $filename, %opt );</dt> 
 
<dt>$p = HTML::TokeParser-&gt;new( $filehandle, %opt );</dt> 
 
<dt>$p = HTML::TokeParser-&gt;new( \$document, %opt );</dt> 
<dd>The object constructor argument is either a file name, a file handle object, or the complete document to be parsed. Extra options can be provided as key/value pairs and are processed as documented by the base classes. <p>If the argument is a plain scalar, then it is taken as the name of a file to be opened and parsed. If the file can't be opened for reading, then the constructor will return &quot;undef&quot; and $! will tell you why it failed.</p> <p>If the argument is a reference to a plain scalar, then this scalar is taken to be the literal document to parse. The value of this scalar should not be changed before all tokens have been extracted.</p> <p>Otherwise the argument is taken to be some object that the &quot;HTML::TokeParser&quot; can <b>read()</b> from when it needs more data. Typically it will be a filehandle of some kind. The stream will be <b>read()</b> until EOF, but not closed.</p> <p>A newly constructed &quot;HTML::TokeParser&quot; differ from its base classes by having the &quot;unbroken_text&quot; attribute enabled by default. See HTML::Parser for a description of this and other attributes that influence how the document is parsed. It is often a good idea to enable &quot;empty_element_tags&quot; behaviour.</p> <p>Note that the parsing result will likely not be valid if raw undecoded UTF-8 is used as a source. When parsing UTF-8 encoded files turn on UTF-8 decoding:</p>  <pre>   open(my $fh, &quot;&lt;:utf8&quot;, &quot;index.html&quot;) || die &quot;Can't open 'index.html': $!&quot;;
   my $p = HTML::TokeParser-&gt;new( $fh );
   # ...
    </pre> <p>If a $filename is passed to the constructor the file will be opened in raw mode and the parsing result will only be valid if its content is Latin-1 or pure ASCII.</p> <p>If parsing from an UTF-8 encoded string buffer decode it first:</p>  <pre>   utf8::decode($document);
   my $p = HTML::TokeParser-&gt;new( \$document );
   # ...
    </pre> </dd> 
<dt>$p-&gt;get_token</dt> 
<dd>This method will return the next <i>token</i> found in the HTML document, or &quot;undef&quot; at the end of the document. The token is returned as an array reference. The first element of the array will be a string denoting the type of this token: &quot;S&quot; for start tag, &quot;E&quot; for end tag, &quot;T&quot; for text, &quot;C&quot; for comment, &quot;D&quot; for declaration, and &quot;PI&quot; for process instructions. The rest of the token array depend on the type like this:  <pre>  [&quot;S&quot;,  $tag, $attr, $attrseq, $text]
  [&quot;E&quot;,  $tag, $text]
  [&quot;T&quot;,  $text, $is_data]
  [&quot;C&quot;,  $text]
  [&quot;D&quot;,  $text]
  [&quot;PI&quot;, $token0, $text]
    </pre> <p>where $attr is a hash reference, $attrseq is an array reference and the rest are plain scalars. The &quot;Argspec&quot; in HTML::Parser explains the details.</p> </dd> 
<dt>$p-&gt;unget_token( @tokens )</dt> 
<dd>If you find you have read too many tokens you can push them back, so that they are returned the next time $p-&gt;get_token is called.</dd> 
<dt>$p-&gt;get_tag</dt> 
 
<dt>$p-&gt;get_tag( @tags )</dt> 
<dd>This method returns the next start or end tag (skipping any other tokens), or &quot;undef&quot; if there are no more tags in the document. If one or more arguments are given, then we skip tokens until one of the specified tag types is found. For example:  <pre>   $p-&gt;get_tag(&quot;font&quot;, &quot;/font&quot;);
    </pre> <p>will find the next start or end tag for a font-element.</p> <p>The tag information is returned as an array reference in the same form as for $p-&gt;get_token above, but the type code (first element) is missing. A start tag will be returned like this:</p>  <pre>  [$tag, $attr, $attrseq, $text]
    </pre> <p>The tagname of end tags are prefixed with &quot;/&quot;, i.e. end tag is returned like this:</p>  <pre>  [&quot;/$tag&quot;, $text]
    </pre> </dd> 
<dt>$p-&gt;get_text</dt> 
 
<dt>$p-&gt;get_text( @endtags )</dt> 
<dd>This method returns all text found at the current position. It will return a zero length string if the next token is not text. Any entities will be converted to their corresponding character. <p>If one or more arguments are given, then we return all text occurring before the first of the specified tags found. For example:</p>  <pre>   $p-&gt;get_text(&quot;p&quot;, &quot;br&quot;);
    </pre> <p>will return the text up to either a paragraph of line break element.</p> <p>The text might span tags that should be <i>textified</i>. This is controlled by the $p-&gt;{textify} attribute, which is a hash that defines how certain tags can be treated as text. If the name of a start tag matches a key in this hash then this tag is converted to text. The hash value is used to specify which tag attribute to obtain the text from. If this tag attribute is missing, then the upper case name of the tag enclosed in brackets is returned, e.g. &quot;[IMG]&quot;. The hash value can also be a subroutine reference. In this case the routine is called with the start tag token content as its argument and the return value is treated as the text.</p> <p>The default $p-&gt;{textify} value is:</p>  <pre>  {img =&gt; &quot;alt&quot;, applet =&gt; &quot;alt&quot;}
    </pre> <p>This means that &lt;IMG&gt; and &lt;APPLET&gt; tags are treated as text, and that the text to substitute can be found in the ALT attribute.</p> </dd> 
<dt>$p-&gt;get_trimmed_text</dt> 
 
<dt>$p-&gt;get_trimmed_text( @endtags )</dt> 
<dd>Same as $p-&gt;get_text above, but will collapse any sequences of white space to a single space character. Leading and trailing white space is removed.</dd> 
<dt>$p-&gt;get_phrase</dt> 
<dd>This will return all text found at the current position ignoring any phrasal-level tags. Text is extracted until the first non phrasal-level tag. Textification of tags is the same as for <b>get_text()</b>. This method will collapse white space in the same way as <b>get_trimmed_text()</b> does. <p>The definition of &lt;i&gt;phrasal-level tags&lt;/i&gt; is obtained from the HTML::Tagset module.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>This example extracts all links from a document. It will print one line for each link, containing the URL and the textual description between the &lt;A&gt;...&lt;/A&gt; tags:</p>

<pre>  use HTML::TokeParser;
  $p = HTML::TokeParser-&gt;new(shift||&quot;index.html&quot;);
  while (my $token = $p-&gt;get_tag(&quot;a&quot;)) {
      my $url = $token-&gt;[1]{href} || &quot;-&quot;;
      my $text = $p-&gt;get_trimmed_text(&quot;/a&quot;);
      print &quot;$url\t$text\n&quot;;
  }
</pre>
<p>This example extract the &lt;TITLE&gt; from the document:</p>

<pre>  use HTML::TokeParser;
  $p = HTML::TokeParser-&gt;new(shift||&quot;index.html&quot;);
  if ($p-&gt;get_tag(&quot;title&quot;)) {
      my $title = $p-&gt;get_trimmed_text;
      print &quot;Title: $title\n&quot;;
  }
</pre> <h2>SEE ALSO</h2>
<p>HTML::PullParser, HTML::Parser</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2005 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
