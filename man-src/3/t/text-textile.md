---
title: "Text::Textile(3)"
name: "text-textile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-textile/"
description: "Text::Textile – A humane web text generator."
---

<p>Text::Textile – A humane web text generator.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Textile qw(textile);
    my $text = &lt;&lt;EOT;
    h1. Heading
    A _simple_ demonstration of Textile markup.
    * One
    * Two
    * Three
    "More information":http://www.textism.com/tools/textile is available.
    EOT
    # procedural usage
    my $html = textile($text);
    print $html;
    # OOP usage
    my $textile = new Text::Textile;
    $html = $textile-&gt;process($text);
    print $html;</code></pre><h2>ABSTRACT</h2>
<p>Text::Textile is a Perl-based implementation of Dean Allen's Textile syntax. Textile is shorthand for doing common formatting tasks.</p> <h2>METHODS</h2> <h3>new( [%options] )</h3>
<p>Instantiates a new Text::Textile object. Optional options can be passed to initialize the object. Attributes for the options key are the same as the get/set method names documented here.</p> <h3>set( $attribute, $value )</h3>
<p>Used to set Textile attributes. Attribute names are the same as the get/set method names documented here.</p> <h3>get( $attribute )</h3>
<p>Used to get Textile attributes. Attribute names are the same as the get/set method names documented here.</p> <h3>disable_html( [$disable] )</h3>
<p>Gets or sets the &quot;disable html&quot; control, which allows you to prevent HTML tags from being used within the text processed. Any HTML tags encountered will be removed if disable html is enabled. Default behavior is to allow HTML.</p> <h3>flavor( [$flavor] )</h3>
<p>Assigns the HTML flavor of output from Text::Textile. Currently these are the valid choices: html, xhtml (behaves like &quot;xhtml1&quot;), xhtml1, xhtml2. Default flavor is &quot;xhtml1&quot;.</p>
<p>Note that the xhtml2 flavor support is experimental and incomplete (and will remain that way until the XHTML 2.0 draft becomes a proper recommendation).</p> <h3>css( [$css] )</h3>
<p>Gets or sets the CSS support for Textile. If CSS is enabled, Textile will emit CSS rules. You may pass a 1 or 0 to enable or disable CSS behavior altogether. If you pass a hashref, you may assign the CSS class names that are used by Text::Textile. The following key names for such a hash are recognized:</p>
<dl> 
<dt>class_align_right</dt> 
<dd>defaults to &quot;right&quot;</dd> 
<dt>class_align_left</dt> 
<dd>defaults to &quot;left&quot;</dd> 
<dt>class_align_center</dt> 
<dd>defaults to &quot;center&quot;</dd> 
<dt>class_align_top</dt> 
<dd>defaults to &quot;top&quot;</dd> 
<dt>class_align_bottom</dt> 
<dd>defaults to &quot;bottom&quot;</dd> 
<dt>class_align_middle</dt> 
<dd>defaults to &quot;middle&quot;</dd> 
<dt>class_align_justify</dt> 
<dd>defaults to &quot;justify&quot;</dd> 
<dt>class_caps</dt> 
<dd>defaults to &quot;caps&quot;</dd> 
<dt>class_footnote</dt> 
<dd>defaults to &quot;footnote&quot;</dd> 
<dt>id_footnote_prefix</dt> 
<dd>defaults to &quot;fn&quot;</dd>
</dl> <h3>charset( [$charset] )</h3>
<p>Gets or sets the character set targeted for publication. At this time, Text::Textile only changes its behavior if the &quot;utf-8&quot; character set is assigned.</p>
<p>Specifically, if utf-8 is requested, any special characters created by Textile will be output as native utf-8 characters rather than HTML entities.</p> <h3>docroot( [$path] )</h3>
<p>Gets or sets the physical file path to root of document files. This path is utilized when images are referenced and size calculations are needed (the Image::Size module is used to read the image dimensions).</p> <h3>trim_spaces( [$trim] )</h3>
<p>Gets or sets the &quot;trim spaces&quot; control flag. If enabled, this will clear any lines that have only spaces on them (the newline itself will remain).</p> <h3>preserve_spaces( [$preserve] )</h3>
<p>Gets or sets the &quot;preserve spaces&quot; control flag. If enabled, this will replace any double spaces within the paragraph data with the &amp;#8195; HTML entity (wide space). The default is 0. Spaces will pass through to the browser unchanged and render as a single space. Note that this setting has no effect on spaces within &quot;&lt;pre&gt;&quot;, &quot;&lt;code&gt;&quot; or &quot;&lt;script&gt;&quot;.</p> <h3>filter_param( [$data] )</h3>
<p>Gets or sets a parameter that is passed to filters.</p> <h3>filters( [\%filters] )</h3>
<p>Gets or sets a list of filters to make available for Text::Textile to use. Returns a hash reference of the currently assigned filters.</p> <h3>char_encoding( [$encode] )</h3>
<p>Gets or sets the character encoding logical flag. If character encoding is enabled, the HTML::Entities package is used to encode special characters. If character encoding is disabled, only &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&quot;&quot; and &quot;&amp;&quot; are encoded to HTML entities.</p> <h3>disable_encode_entities( $boolean )</h3>
<p>Gets or sets the disable encode entities logical flag. If this value is set to true no entities are encoded at all. This also supersedes the &quot;char_encoding&quot; flag.</p> <h3>handle_quotes( [$handle] )</h3>
<p>Gets or sets the &quot;smart quoting&quot; control flag. Returns the current setting.</p> <h3>process( $str )</h3>
<p>Alternative method for invoking the textile method.</p> <h3>textile( $str )</h3>
<p>Can be called either procedurally or as a method. Transforms <i></i><i>$str</i><i></i> using Textile markup rules.</p> <h3>format_paragraph( [$args] )</h3>
<p>Processes a single paragraph. The following attributes are allowed:</p>
<dl> 
<dt>text</dt> 
<dd>The text to be processed.</dd>
</dl> <h3>format_inline( [%args] )</h3>
<p>Processes an inline string (plaintext) for Textile syntax. The following attributes are allowed:</p>
<dl> 
<dt>text</dt> 
<dd>The text to be processed.</dd>
</dl> <h3>format_macro( %args )</h3>
<p>Responsible for processing a particular macro. Arguments passed include:</p>
<dl> 
<dt>pre</dt> 
<dd>open brace character</dd> 
<dt>post</dt> 
<dd>close brace character</dd> 
<dt>macro</dt> 
<dd>the macro to be executed</dd>
</dl>
<p>The return value from this method would be the replacement text for the macro given. If the macro is not defined, it will return pre + macro + post, thereby preserving the original macro string.</p> <h3>format_cite( %args )</h3>
<p>Processes text for a citation tag. The following attributes are allowed:</p>
<dl> 
<dt>pre</dt> 
<dd>Any text that comes before the citation.</dd> 
<dt>text</dt> 
<dd>The text that is being cited.</dd> 
<dt>cite</dt> 
<dd>The URL of the citation.</dd> 
<dt>post</dt> 
<dd>Any text that follows the citation.</dd>
</dl> <h3>format_code( %args )</h3>
<p>Processes '@...@' type blocks (code snippets). The following attributes are allowed:</p>
<dl> 
<dt>text</dt> 
<dd>The text of the code itself.</dd> 
<dt>lang</dt> 
<dd>The language (programming language) for the code.</dd>
</dl> <h3>format_classstyle( $clsty, $class, $style )</h3>
<p>Returns a string of tag attributes to accommodate the class, style and symbols present in $clsty.</p>
<p><i></i><i>$clsty</i><i></i> is checked for:</p>
<dl> 
<dt>&quot;{...}&quot;</dt> 
<dd>style rules. If present, they are appended to $style.</dd> 
<dt>&quot;(...#...)&quot;</dt> 
<dd>class and/or ID name declaration</dd> 
<dt>&quot;(&quot; (one or more)</dt> 
<dd>pad left characters</dd> 
<dt>&quot;)&quot; (one or more)</dt> 
<dd>pad right characters</dd> 
<dt>&quot;[ll]&quot;</dt> 
<dd>language declaration</dd>
</dl>
<p>The attribute string returned will contain any combination of class, id, style and/or lang attributes.</p> <h3>format_tag( %args )</h3>
<p>Constructs an HTML tag. Accepted arguments:</p>
<dl> 
<dt>tag</dt> 
<dd>the tag to produce</dd> 
<dt>text</dt> 
<dd>the text to output inside the tag</dd> 
<dt>pre</dt> 
<dd>text to produce before the tag</dd> 
<dt>post</dt> 
<dd>text to produce following the tag</dd> 
<dt>clsty</dt> 
<dd>class and/or style attributes that should be assigned to the tag.</dd>
</dl> <h3>format_list( %args )</h3>
<p>Takes a Textile formatted list (numeric or bulleted) and returns the markup for it. Text that is passed in requires substantial parsing, so the format_list method is a little involved. But it should always produce a proper ordered or unordered list. If it cannot (due to misbalanced input), it will return the original text. Arguments accepted:</p>
<dl> 
<dt>text</dt> 
<dd>The text to be processed.</dd>
</dl> <h3>format_block( %args )</h3>
<p>Processes &quot;==xxxxx==&quot; type blocks for filters. A filter would follow the open &quot;==&quot; sequence and is specified within pipe characters, like so:</p>

<pre>    ==|filter|text to be filtered==
</pre>
<p>You may specify multiple filters in the filter portion of the string. Simply comma delimit the filters you desire to execute. Filters are defined using the filters method.</p> <h3>format_link( %args )</h3>
<p>Takes the Textile link attributes and transforms them into a hyperlink.</p> <h3>format_url( %args )</h3>
<p>Takes the given $url and transforms it appropriately.</p> <h3>format_span( %args )</h3> <h3>format_image( %args )</h3>
<p>Returns markup for the given image. $src is the location of the image, $extra contains the optional height/width and/or alt text. $url is an optional hyperlink for the image. $class holds the optional CSS class attribute.</p>
<p>Arguments you may pass:</p>
<dl> 
<dt>src</dt> 
<dd>The &quot;src&quot; (URL) for the image. This may be a local path, ideally starting with a &quot;/&quot;. Images can be located within the file system if the docroot method is used to specify where the docroot resides. If the image can be found, the image_size method is used to determine the dimensions of the image.</dd> 
<dt>extra</dt> 
<dd>Additional parameters for the image. This would include alt text, height/width specification or scaling instructions.</dd> 
<dt>align</dt> 
<dd>Alignment attribute.</dd> 
<dt>pre</dt> 
<dd>Text to produce prior to the tag.</dd> 
<dt>post</dt> 
<dd>Text to produce following the tag.</dd> 
<dt>link</dt> 
<dd>Optional URL to connect with the image tag.</dd> 
<dt>clsty</dt> 
<dd>Class and/or style attributes.</dd>
</dl> <h3>format_table( %args )</h3>
<p>Takes a Wiki-ish string of data and transforms it into a full table.</p> <h3>apply_filters( %args )</h3>
<p>The following attributes are allowed:</p>
<dl> 
<dt>text</dt> 
<dd>The text to be processed.</dd> 
<dt>filters</dt> 
<dd>An array reference of filter names to run for the given text.</dd>
</dl> <h3>encode_html( $html, $can_double_encode )</h3>
<p>Encodes input $html string, escaping characters as needed to HTML entities. This relies on the HTML::Entities package for full effect. If unavailable, encode_html_basic is used as a fallback technique. If the &quot;char_encoding&quot; flag is set to false, encode_html_basic is used exclusively.</p> <h3>decode_html( $html )</h3>
<p>Decodes HTML entities in $html to their natural character equivelants.</p> <h3>encode_html_basic( $html, $can_double_encode )</h3>
<p>Encodes the input $html string for the following characters: &lt;, &gt;, &amp; and &quot;. If $can_double_encode is true, all ampersand characters are escaped even if they already were. If $can_double_encode is false, ampersands are only escaped when they aren't part of a HTML entity already.</p> <h3>image_size( $file )</h3>
<p>Returns the size for the image identified in $file. This method relies upon the Image::Size Perl package. If unavailable, image_size will return undef. Otherwise, the expected return value is a list of the width and height (in that order), in pixels.</p> <h3>encode_url( $str )</h3>
<p>Encodes the query portion of a URL, escaping characters as necessary.</p> <h3>mail_encode( $email )</h3>
<p>Encodes the email address in <i></i><i>$email</i><i></i> for &quot;mailto:&quot; links.</p> <h3>process_quotes( $str )</h3>
<p>Processes string, formatting plain quotes into curly quotes.</p> <h3>default_macros</h3>
<p>Returns a hashref of macros that are assigned to be processed by default within the format_inline method.</p> <h3>_halign( $alignment )</h3>
<p>Returns the alignment keyword depending on the symbol passed.</p>
<dl> 
<dt>&quot;&lt;&gt;&quot;</dt> 
<dd>becomes &quot;justify&quot;</dd> 
<dt>&quot;&lt;&quot;</dt> 
<dd>becomes &quot;left&quot;</dd> 
<dt>&quot;&gt;&quot;</dt> 
<dd>becomes &quot;right&quot;</dd> 
<dt>&quot;=&quot;</dt> 
<dd>becomes &quot;center&quot;</dd>
</dl> <h3>_valign( $alignment )</h3>
<p>Returns the alignment keyword depending on the symbol passed.</p>
<dl> 
<dt>&quot;^&quot;</dt> 
<dd>becomes &quot;top&quot;</dd> 
<dt>&quot;~&quot;</dt> 
<dd>becomes &quot;bottom&quot;</dd> 
<dt>&quot;-&quot;</dt> 
<dd>becomes &quot;middle&quot;</dd>
</dl> <h3>_imgalign( $alignment )</h3>
<p>Returns the alignment keyword depending on the symbol passed. The following alignment symbols are recognized, and given preference in the order listed:</p>
<dl> 
<dt>&quot;^&quot;</dt> 
<dd>becomes &quot;top&quot;</dd> 
<dt>&quot;~&quot;</dt> 
<dd>becomes &quot;bottom&quot;</dd> 
<dt>&quot;-&quot;</dt> 
<dd>becomes &quot;middle&quot;</dd> 
<dt>&quot;&lt;&quot;</dt> 
<dd>becomes &quot;left&quot;</dd> 
<dt>&quot;&gt;&quot;</dt> 
<dd>becomes &quot;right&quot;</dd>
</dl> <h3>_repl( \@arr, $str )</h3>
<p>An internal routine that takes a string and appends it to an array. It returns a marker that is used later to restore the preserved string.</p> <h3>_tokenize( $str )</h3>
<p>An internal routine responsible for breaking up a string into individual tag and plaintext elements.</p> <h3>_css_defaults</h3>
<p>Sets the default CSS names for CSS controlled markup. This is an internal function that should not be called directly.</p> <h3>_strip_borders( $pre, $post )</h3>
<p>This utility routine will take &quot;border&quot; characters off of the given $pre and $post strings if they match one of these conditions:</p>

<pre>    $pre starts with &quot;[&quot;, $post ends with &quot;]&quot;
    $pre starts with &quot;{&quot;, $post ends with &quot;}&quot;
</pre>
<p>If neither condition is met, then the $pre and $post values are left untouched.</p> <h2>SYNTAX</h2>
<p>Text::Textile processes text in units of blocks and lines. A block might also be considered a paragraph, since blocks are separated from one another by a blank line. Blocks can begin with a signature that helps identify the rest of the block content. Block signatures include:</p>
<dl> 
<dt>p</dt> 
<dd>A paragraph block. This is the default signature if no signature is explicitly given. Paragraphs are formatted with all the inline rules (see inline formatting) and each line receives the appropriate markup rules for the flavor of HTML in use. For example, newlines for XHTML content receive a &quot;&lt;br /&gt;&quot; tag at the end of the line (with the exception of the last line in the paragraph). Paragraph blocks are enclosed in a &quot;&lt;p&gt;&quot; tag.</dd> 
<dt>pre</dt> 
<dd>A pre-formatted block of text. Textile will not add any HTML tags for individual lines. Whitespace is also preserved. <p>Note that within a &quot;pre&quot; block, &lt; and &gt; are translated into HTML entities automatically.</p> </dd> 
<dt>bc</dt> 
<dd>A &quot;bc&quot; signature is short for &quot;block code&quot;, which implies a preformatted section like the &quot;pre&quot; block, but it also gets a &quot;&lt;code&gt;&quot; tag (or for XHTML 2, a &quot;&lt;blockcode&gt;&quot; tag is used instead). <p>Note that within a &quot;bc&quot; block, &lt; and &gt; are translated into HTML entities automatically.</p> </dd> 
<dt>table</dt> 
<dd>For composing HTML tables. See the &quot;TABLES&quot; section for more information.</dd> 
<dt>bq</dt> 
<dd>A &quot;bq&quot; signature is short for &quot;block quote&quot;. Paragraph text formatting is applied to these blocks and they are enclosed in a &lt;blockquote&gt; tag as well as &lt;p&gt; tags within.</dd> 
<dt>h1, h2, h3, h4, h5, h6</dt> 
<dd>Headline signatures that produce &quot;&lt;h1&gt;&quot;, etc. tags. You can adjust the relative output of these using the head_offset attribute.</dd> 
<dt>clear</dt> 
<dd>A &quot;clear&quot; signature is simply used to indicate that the next block should emit a CSS style attribute that clears any floating elements. The default behavior is to clear &quot;both&quot;, but you can use the left (&lt;) or right (&gt;) alignment characters to indicate which side to clear.</dd> 
<dt>dl</dt> 
<dd>A &quot;dl&quot; signature is short for &quot;definition list&quot;. See the &quot;LISTS&quot; section for more information.</dd> 
<dt>fn</dt> 
<dd>A &quot;fn&quot; signature is short for &quot;footnote&quot;. You add a number following the &quot;fn&quot; keyword to number the footnote. Footnotes are output as paragraph tags but are given a special CSS class name which can be used to style them as you see fit.</dd>
</dl>
<p>All signatures should end with a period and be followed with a space. Inbetween the signature and the period, you may use several parameters to further customize the block. These include:</p>
<dl> 
<dt>&quot;{style rule}&quot;</dt> 
<dd>A CSS style rule. Style rules can span multiple lines.</dd> 
<dt>&quot;[ll]&quot;</dt> 
<dd>A language identifier (for a &quot;lang&quot; attribute).</dd> 
<dt>&quot;(class)&quot; or &quot;(#id)&quot; or &quot;(class#id)&quot;</dt> 
<dd>For CSS class and id attributes.</dd> 
<dt>&quot;&gt;&quot;, &quot;&lt;&quot;, &quot;=&quot;, &quot;&lt;&gt;&quot;</dt> 
<dd>Modifier characters for alignment. Right-justification, left-justification, centered, and full-justification.</dd> 
<dt>&quot;(&quot; (one or more)</dt> 
<dd>Adds padding on the left. 1em per &quot;(&quot; character is applied. When combined with the align-left or align-right modifier, it makes the block float.</dd> 
<dt>&quot;)&quot; (one or more)</dt> 
<dd>Adds padding on the right. 1em per &quot;)&quot; character is applied. When combined with the align-left or align-right modifier, it makes the block float.</dd> 
<dt>&quot;|filter|&quot; or &quot;|filter|filter|filter|&quot;</dt> 
<dd>A filter may be invoked to further format the text for this signature. If one or more filters are identified, the text will be processed first using the filters and then by Textile's own block formatting rules.</dd>
</dl> <h3>Extended Blocks</h3>
<p>Normally, a block ends with the first blank line encountered. However, there are situations where you may want a block to continue for multiple paragraphs of text. To cause a given block signature to stay active, use two periods in your signature instead of one. This will tell Textile to keep processing using that signature until it hits the next signature is found.</p>
<p>For example:</p>

<pre>    bq.. This is paragraph one of a block quote.
    This is paragraph two of a block quote.
    p. Now we're back to a regular paragraph.
</pre>
<p>You can apply this technique to any signature (although for some it doesn't make sense, like &quot;h1&quot; for example). This is especially useful for &quot;bc&quot; blocks where your code may have many blank lines scattered through it.</p> <h3>Escaping</h3>
<p>Sometimes you want Textile to just get out of the way and let you put some regular HTML markup in your document. You can disable Textile formatting for a given block using the &quot;==&quot; escape mechanism:</p>

<pre>    p. Regular paragraph
    ==
    Escaped portion -- will not be formatted
    by Textile at all
    ==
    p. Back to normal.
</pre>
<p>You can also use this technique within a Textile block, temporarily disabling the inline formatting functions:</p>

<pre>    p. This is ==*a test*== of escaping.
</pre> <h3>Inline Formatting</h3>
<p>Formatting within a block of text is covered by the &quot;inline&quot; formatting rules. These operators must be placed up against text/punctuation to be recognized. These include:</p>
<dl> 
<dt>*&quot;strong&quot;*</dt> 
<dd>Translates into &lt;strong&gt;strong&lt;/strong&gt;.</dd> 
<dt>&quot;_emphasis_&quot;</dt> 
<dd>Translates into &lt;em&gt;emphasis&lt;/em&gt;.</dd> 
<dt>**&quot;bold&quot;**</dt> 
<dd>Translates into &lt;b&gt;bold&lt;/b&gt;.</dd> 
<dt>&quot;__italics__&quot;</dt> 
<dd>Translates into &lt;i&gt;italics&lt;/i&gt;.</dd> 
<dt>&quot;++bigger++&quot;</dt> 
<dd>Translates into &lt;big&gt;bigger&lt;/big&gt;.</dd> 
<dt>&quot;--smaller--&quot;</dt> 
<dd>Translates into: &lt;small&gt;smaller&lt;/small&gt;.</dd> 
<dt>&quot;-deleted text-&quot;</dt> 
<dd>Translates into &lt;del&gt;deleted text&lt;/del&gt;.</dd> 
<dt>&quot;+inserted text+&quot;</dt> 
<dd>Translates into &lt;ins&gt;inserted text&lt;/ins&gt;.</dd> 
<dt>&quot;^superscript^&quot;</dt> 
<dd>Translates into &lt;sup&gt;superscript&lt;/sup&gt;.</dd> 
<dt>&quot;~subscript~&quot;</dt> 
<dd>Translates into &lt;sub&gt;subscript&lt;/sub&gt;.</dd> 
<dt>&quot;%span%&quot;</dt> 
<dd>Translates into &lt;span&gt;span&lt;/span&gt;.</dd> 
<dt>&quot;@code@&quot;</dt> 
<dd>Translates into &lt;code&gt;code&lt;/code&gt;. Note that within a &quot;@...@&quot; section, &lt; and &gt; are translated into HTML entities automatically.</dd>
</dl>
<p>Inline formatting operators accept the following modifiers:</p>
<dl> 
<dt>&quot;{style rule}&quot;</dt> 
<dd>A CSS style rule.</dd> 
<dt>&quot;[ll]&quot;</dt> 
<dd>A language identifier (for a &quot;lang&quot; attribute).</dd> 
<dt>&quot;(class)&quot; or &quot;(#id)&quot; or &quot;(class#id)&quot;</dt> 
<dd>For CSS class and id attributes.</dd>
</dl>
<p><i>Examples</i></p>

<pre>    Textile is *way* cool.
    Textile is *_way_* cool.
</pre>
<p>Now this won't work, because the formatting characters need whitespace before and after to be properly recognized.</p>

<pre>    Textile is way c*oo*l.
</pre>
<p>However, you can supply braces or brackets to further clarify that you want to format, so this would work:</p>

<pre>    Textile is way c[*oo*]l.
</pre> <h3>Footnotes</h3>
<p>You can create footnotes like this:</p>

<pre>    And then he went on a long trip[1].
</pre>
<p>By specifying the brackets with a number inside, Textile will recognize that as a footnote marker. It will replace that with a construct like this:</p>

<pre>    And then he went on a long
    trip&lt;sup class=&quot;footnote&quot;&gt;&lt;a href=&quot;#fn1&quot;&gt;1&lt;/a&gt;&lt;/sup&gt;
</pre>
<p>To supply the content of the footnote, place it at the end of your document using a &quot;fn&quot; block signature:</p>

<pre>    fn1. And there was much rejoicing.
</pre>
<p>Which creates a paragraph that looks like this:</p>

<pre>    &lt;p class=&quot;footnote&quot; id=&quot;fn1&quot;&gt;&lt;sup&gt;1&lt;/sup&gt; And there was
    much rejoicing.&lt;/p&gt;
</pre> <h3>Links</h3>
<p>Textile defines a shorthand for formatting hyperlinks. The format looks like this:</p>

<pre>    &quot;Text to display&quot;:http://example.com
</pre>
<p>In addition to this, you can add &quot;title&quot; text to your link:</p>

<pre>    &quot;Text to display (Title text)&quot;:http://example.com
</pre>
<p>The URL portion of the link supports relative paths as well as other protocols like ftp, mailto, news, telnet, etc.</p>

<pre>    &quot;E-mail me please&quot;:mailto:someone@example.com
</pre>
<p>You can also use single quotes instead of double-quotes if you prefer. As with the inline formatting rules, a hyperlink must be surrounded by whitespace to be recognized (an exception to this is common punctuation which can reside at the end of the URL). If you have to place a URL next to some other text, use the bracket or brace trick to do that:</p>

<pre>    You[&quot;gotta&quot;:http://example.com]seethis!
</pre>
<p>Textile supports an alternate way to compose links. You can optionally create a lookup list of links and refer to them separately. To do this, place one or more links in a block of it's own (it can be anywhere within your document):</p>

<pre>    [excom]http://example.com
    [exorg]http://example.org
</pre>
<p>For a list like this, the text in the square brackets is used to uniquely identify the link given. To refer to that link, you would specify it like this:</p>

<pre>    &quot;Text to display&quot;:excom
</pre>
<p>Once you've defined your link lookup table, you can use the identifiers any number of times.</p> <h3>Images</h3>
<p>Images are identified by the following pattern:</p>

<pre>    !/path/to/image!
</pre>
<p>Image attributes may also be specified:</p>

<pre>    !/path/to/image 10x20!
</pre>
<p>Which will render an image 10 pixels wide and 20 pixels high. Another way to indicate width and height:</p>

<pre>    !/path/to/image 10w 20h!
</pre>
<p>You may also redimension the image using a percentage.</p>

<pre>    !/path/to/image 20%x40%!
</pre>
<p>Which will render the image at 20% of it's regular width and 40% of it's regular height.</p>
<p>Or specify one percentage to resize proprotionately:</p>

<pre>    !/path/to/image 20%!
</pre>
<p>Alt text can be given as well:</p>

<pre>    !/path/to/image (Alt text)!
</pre>
<p>The path of the image may refer to a locally hosted image or can be a full URL.</p>
<p>You can also use the following modifiers after the opening &quot;!&quot; character:</p>
<dl> 
<dt>&quot;&lt;&quot;</dt> 
<dd>Align the image to the left (causes the image to float if CSS options are enabled).</dd> 
<dt>&quot;&gt;&quot;</dt> 
<dd>Align the image to the right (causes the image to float if CSS options are enabled).</dd> 
<dt>&quot;-&quot; (dash)</dt> 
<dd>Aligns the image to the middle.</dd> 
<dt>&quot;^&quot;</dt> 
<dd>Aligns the image to the top.</dd> 
<dt>&quot;~&quot; (tilde)</dt> 
<dd>Aligns the image to the bottom.</dd> 
<dt>&quot;{style rule}&quot;</dt> 
<dd>Applies a CSS style rule to the image.</dd> 
<dt>&quot;(class)&quot; or &quot;(#id)&quot; or &quot;(class#id)&quot;</dt> 
<dd>Applies a CSS class and/or id to the image.</dd> 
<dt>&quot;(&quot; (one or more)</dt> 
<dd>Pads 1em on the left for each &quot;(&quot; character.</dd> 
<dt>&quot;)&quot; (one or more)</dt> 
<dd>Pads 1em on the right for each &quot;)&quot; character.</dd>
</dl> <h3>Character Replacements</h3>
<p>A few simple, common symbols are automatically replaced:</p>

<pre>    (c)
    (r)
    (tm)
</pre>
<p>In addition to these, there are a whole set of character macros that are defined by default. All macros are enclosed in curly braces. These include:</p>

<pre>    {c|} or {|c} cent sign
    {L-} or {-L} pound sign
    {Y=} or {=Y} yen sign
</pre>
<p>Many of these macros can be guessed. For example:</p>

<pre>    {A'} or {'A}
    {a&quot;} or {&quot;a}
    {1/4}
    {*}
    {:)}
    {:(}
</pre> <h3>Lists</h3>
<p>Textile also supports ordered and unordered lists. You simply place an asterisk or pound sign, followed with a space at the start of your lines.</p>
<p>Simple lists:</p>

<pre>    * one
    * two
    * three
</pre>
<p>Multi-level lists:</p>

<pre>    * one
    ** one A
    ** one B
    *** one B1
    * two
    ** two A
    ** two B
    * three
</pre>
<p>Ordered lists:</p>

<pre>    # one
    # two
    # three
</pre>
<p>Styling lists:</p>

<pre>    (class#id)* one
    * two
    * three
</pre>
<p>The above sets the class and id attributes for the &lt;ul&gt; tag.</p>

<pre>    *(class#id) one
    * two
    * three
</pre>
<p>The above sets the class and id attributes for the first &lt;li&gt; tag.</p>
<p>Definition lists:</p>

<pre>    dl. textile:a cloth, especially one manufactured by weaving
    or knitting; a fabric
    format:the arrangement of data for storage or display.
</pre>
<p>Note that there is no space between the term and definition. The term must be at the start of the line (or following the &quot;dl&quot; signature as shown above).</p> <h3>Tables</h3>
<p>Textile supports tables. Tables must be in their own block and must have pipe characters delimiting the columns. An optional block signature of &quot;table&quot; may be used, usually for applying style, class, id or other options to the table element itself.</p>
<p>From the simple:</p>

<pre>    |a|b|c|
    |1|2|3|
</pre>
<p>To the complex:</p>

<pre>    table(fig). {color:red}_|Top|Row|
    {color:blue}|/2. Second|Row|
    |_{color:green}. Last|
</pre>
<p>Modifiers can be specified for the table signature itself, for a table row (prior to the first &quot;|&quot; character) and for any cell (following the &quot;|&quot; for that cell). Note that for cells, a period followed with a space must be placed after any modifiers to distinguish the modifier from the cell content.</p>
<p>Modifiers allowed are:</p>
<dl> 
<dt>&quot;{style rule}&quot;</dt> 
<dd>A CSS style rule.</dd> 
<dt>&quot;(class)&quot; or &quot;(#id)&quot; or &quot;(class#id)&quot;</dt> 
<dd>A CSS class and/or id attribute.</dd> 
<dt>&quot;(&quot; (one or more)</dt> 
<dd>Adds 1em of padding to the left for each &quot;(&quot; character.</dd> 
<dt>&quot;)&quot; (one or more)</dt> 
<dd>Adds 1em of padding to the right for each &quot;)&quot; character.</dd> 
<dt>&quot;&lt;&quot;</dt> 
<dd>Aligns to the left (floats to left for tables if combined with the &quot;)&quot; modifier).</dd> 
<dt>&quot;&gt;&quot;</dt> 
<dd>Aligns to the right (floats to right for tables if combined with the &quot;(&quot; modifier).</dd> 
<dt>&quot;=&quot;</dt> 
<dd>Aligns to center (sets left, right margins to &quot;auto&quot; for tables).</dd> 
<dt>&quot;&lt;&gt;&quot;</dt> 
<dd>For cells only. Justifies text.</dd> 
<dt>&quot;^&quot;</dt> 
<dd>For rows and cells only. Aligns to the top.</dd> 
<dt>&quot;~&quot; (tilde)</dt> 
<dd>For rows and cells only. Aligns to the bottom.</dd> 
<dt>&quot;_&quot; (underscore)</dt> 
<dd>Can be applied to a table row or cell to indicate a header row or cell.</dd> 
<dt>&quot;\2&quot; or &quot;\3&quot; or &quot;\4&quot;, etc.</dt> 
<dd>Used within cells to indicate a colspan of 2, 3, 4, etc. columns. When you see &quot;\&quot;, think &quot;push forward&quot;.</dd> 
<dt>&quot;/2&quot; or &quot;/3&quot; or &quot;/4&quot;, etc.</dt> 
<dd>Used within cells to indicate a rowspan or 2, 3, 4, etc. rows. When you see &quot;/&quot;, think &quot;push downward&quot;.</dd>
</dl>
<p>When a cell is identified as a header cell and an alignment is specified, that becomes the default alignment for cells below it. You can always override this behavior by specifying an alignment for one of the lower cells.</p> <h3>CSS Notes</h3>
<p>When CSS is enabled (and it is by default), CSS class names are automatically applied in certain situations.</p>
<dl> 
<dt>Aligning a block or span or other element to left, right, etc.</dt> 
<dd>&quot;left&quot; for left justified, &quot;right&quot; for right justified, &quot;center&quot; for centered text, &quot;justify&quot; for full-justified text.</dd> 
<dt>Aligning an image to the top or bottom</dt> 
<dd>&quot;top&quot; for top alignment, &quot;bottom&quot; for bottom alignment, &quot;middle&quot; for middle alignment.</dd> 
<dt>Footnotes</dt> 
<dd>&quot;footnote&quot; is applied to the paragraph tag for the footnote text itself. An id of &quot;fn&quot; plus the footnote number is placed on the paragraph for the footnote as well. For the footnote superscript tag, a class of &quot;footnote&quot; is used.</dd> 
<dt>Capped text</dt> 
<dd>For a series of characters that are uppercased, a span is placed around them with a class of &quot;caps&quot;.</dd>
</dl> <h3>Miscellaneous</h3>
<p>Textile tries to do it's very best to ensure proper XHTML syntax. It will even attempt to fix errors you may introduce writing in HTML yourself. Unescaped &quot;&amp;&quot; characters within URLs will be properly escaped. Singlet tags such as br, img and hr are checked for the &quot;/&quot; terminator (and it's added if necessary). The best way to make sure you produce valid XHTML with Textile is to not use any HTML markup at all-- use the Textile syntax and let it produce the markup for you.</p> <h2>BUGS &amp; SOURCE</h2>
<p>Text::Textile is hosted at github.</p>
<p>Source: &lt;http://github.com/bradchoate/text-textile/tree/master&gt;</p>
<p>Bugs: &lt;http://github.com/bradchoate/text-textile/issues&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2009 Brad Choate, brad@bradchoate.com.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<ul> <li>the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or</li> <li>the Artistic License version 2.0.</li>
</ul>
<p>Text::Textile is an adaptation of Textile, developed by Dean Allen of Textism.com.</p>
