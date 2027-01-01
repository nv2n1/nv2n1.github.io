---
title: "XML::TokeParser(3)"
name: "xml-tokeparser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-tokeparser/"
description: "XML::TokeParser – Simplified interface to XML::Parser"
---

<p>XML::TokeParser – Simplified interface to XML::Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::TokeParser;
                                                                    #
    #parse from file
    my $p = XML::TokeParser-&gt;new('file.xml')
                                                                    #
    #parse from open handle
    open IN, 'file.xml' or die $!;
    my $p = XML::TokeParser-&gt;new( \*IN, Noempty =&gt; 1 );
                                                                    #
    #parse literal text
    my $text = '&lt;tag xmlns="http://www.omsdev.com"&gt;text&lt;/tag&gt;';
    my $p    = XML::TokeParser-&gt;new( \$text, Namespaces =&gt; 1 );
                                                                    #
    #read next token
    my $token = $p-&gt;get_token();
                                                                    #
    #skip to &lt;title&gt; and read text
    $p-&gt;get_tag('title');
    $p-&gt;get_text();
                                                                    #
    #read text of next &lt;para&gt;, ignoring any internal markup
    $p-&gt;get_tag('para');
    $p-&gt;get_trimmed_text('/para');
                                                                    #
    #process &lt;para&gt; if interesting text
    $t = $p-&gt;get_tag('para');
    $p-&gt;begin_saving($t);
    if ( $p-&gt;get_trimmed_text('/para') =~ /interesting stuff/ ) {
        $p-&gt;restore_saved();
        process_para($p);
    }</code></pre><h2>DESCRIPTION</h2>
<p>XML::TokeParser provides a procedural (&quot;pull mode&quot;) interface to XML::Parser in much the same way that Gisle Aas' HTML::TokeParser provides a procedural interface to HTML::Parser. XML::TokeParser splits its XML input up into &quot;tokens,&quot; each corresponding to an XML::Parser event.</p>
<p>A token is a <b>bless'd</b> reference to an array whose first element is an event-type string and whose last element is the literal text of the XML input that generated the event, with intermediate elements varying according to the event type.</p>
<p>Each token is an <i>object</i> of type XML::TokeParser::Token. Read &quot;XML::TokeParser::Token&quot; to learn what methods are available for inspecting the token, and retrieving data from it.</p> <h2>METHODS</h2>
<dl> 
<dt>$p = XML::TokeParser-&gt;new($input, [options])</dt> 
<dd>Creates a new parser, specifying the input source and any options. If $input is a string, it is the name of the file to parse. If $input is a reference to a string, that string is the actual text to parse. If $input is a reference to a typeglob or an IO::Handle object corresponding to an open file or socket, the text read from the handle will be parsed. <p>Options are name=&gt;value pairs and can be any of the following:</p> </dd>
</dl> <dl> 
<dt>Namespaces</dt> 
<dd>If set to a true value, namespace processing is enabled.</dd> 
<dt>ParseParamEnt</dt> 
<dd>This option is passed on to the underlying XML::Parser object; see that module's documentation for details.</dd> 
<dt>Noempty</dt> 
<dd>If set to a true value, text tokens consisting of only whitespace (such as those created by indentation and line breaks in between tags) will be ignored.</dd> 
<dt>Latin</dt> 
<dd>If set to a true value, all text other than the literal text elements of tokens will be translated into the ISO 8859-1 (Latin-1) character encoding rather than the normal UTF-8 encoding.</dd> 
<dt>Catalog</dt> 
<dd>The value is the URI of a catalog file used to resolve PUBLIC and SYSTEM identifiers. See XML::Catalog for details.</dd>
</dl> 
<dl> 
<dt>$token = $p-&gt;<b>get_token()</b></dt> 
<dd>Returns the next token, as an array reference, from the input. Returns undef if there are no remaining tokens.</dd> 
<dt>$p-&gt;unget_token($token,...)</dt> 
<dd>Pushes tokens back so they will be re-read. Useful if you've read one or more tokens too far. Correctly handles &quot;partial&quot; tokens returned by <b>get_tag()</b>.</dd> 
<dt>$token = $p-&gt;get_tag( [$token] )</dt> 
<dd>If no argument given, skips tokens until the next start tag or end tag token. If an argument is given, skips tokens until the start tag or end tag (if the argument begins with '/') for the named element. The returned token does not include an event type code; its first element is the element name, prefixed by a '/' if the token is for an end tag.</dd> 
<dt>$text = $p-&gt;get_text( [$token] )</dt> 
<dd>If no argument given, returns the text at the current position, or an empty string if the next token is not a 'T' token. If an argument is given, gathers up all text between the current position and the specified start or end tag, stripping out any intervening tags (much like the way a typical Web browser deals with unknown tags).</dd> 
<dt>$text = $p-&gt;get_trimmed_text( [$token] )</dt> 
<dd>Like <b>get_text()</b>, but deletes any leading or trailing whitespaces and collapses multiple whitespace (including newlines) into single spaces.</dd> 
<dt>$p-&gt;begin_saving( [$token] )</dt> 
<dd>Causes subsequent calls to <b>get_token()</b>, <b>get_tag()</b>, <b>get_text()</b>, and <b>get_trimmed_text()</b> to save the returned tokens. In conjunction with <b>restore_saved()</b>, allows you to &quot;back up&quot; within a token stream. If an argument is supplied, it is placed at the beginning of the list of saved tokens (useful because you often won't know you want to begin saving until you've already read the first token you want saved).</dd> 
<dt>$p-&gt;<b>restore_saved()</b></dt> 
<dd>Pushes all the tokens saved by <b>begin_saving()</b> back onto the token stream. Stops saving tokens. To cancel saving without backing up, call <b>begin_saving()</b> and <b>restore_saved()</b> in succession.</dd>
</dl> <h3>XML::TokeParser::Token</h3>
<p>A token is a blessed array reference, that you acquire using &quot;$p-&gt;get_token&quot; or &quot;$p-&gt;get_tag&quot;, and that might look like:</p>

<pre>    [&quot;S&quot;,  $tag, $attr, $attrseq, $raw]
    [&quot;E&quot;,  $tag, $raw]
    [&quot;T&quot;,  $text, $raw]
    [&quot;C&quot;,  $text, $raw]
    [&quot;PI&quot;, $target, $data, $raw]
</pre>
<p>If you don't like remembering array indices (you're a real programmer), you may access the attributes of a token like:</p>
<p>&quot;$t-&gt;tag&quot;, &quot;$t-&gt;attr&quot;, &quot;$t-&gt;attrseq&quot;, &quot;$t-&gt;raw&quot;, &quot;$t-&gt;text&quot;, &quot;$t-&gt;target&quot;, &quot;$t-&gt;data&quot;.</p>
<p><b>****Please note that this may change in the future,</b> <b>where as there will be 4 token types, XML::TokeParser::Token::StartTag ....</b></p>
<p>What kind of token is it?</p>
<p>To find out, inspect your token using any of these is_* methods (1 == true, 0 == false, d'oh):</p>
<dl> 
<dt>is_text</dt> 
 
<dt>is_comment</dt> 
 
<dt>is_pi which is short for is_process_instruction</dt> 
 
<dt>is_start_tag</dt> 
 
<dt>is_end_tag</dt> 
 
<dt>is_tag</dt> 

</dl>
<p>What's that token made of? To retrieve data from your token, use any of the following methods, depending on the kind of token you have:</p>
<dl> 
<dt>target</dt> 
<dd>only for process instructions</dd> 
<dt>data</dt> 
<dd>only for process instructions</dd> 
<dt>raw</dt> 
<dd>for all tokens</dd> 
<dt>attr</dt> 
<dd>only for start tags, returns a hashref ( &quot;print &quot;#link &quot;, &quot;&quot;$t-&gt;attr&quot;&quot;-&gt;{href}&quot; ).</dd> 
<dt>my $attrseq = $t-&gt;attrseq</dt> 
<dd>only for start tags, returns an array ref of the keys found in &quot;$t-&gt;attr&quot; in the order they originally appeared in.</dd> 
<dt>my $tagname = $t-&gt;tag</dt> 
<dd>only for tags ( &quot;print &quot;opening &quot;, &quot;&quot;$t-&gt;tag&quot;&quot; if &quot;&quot;$t-&gt;is_start_tag&quot; ).</dd> 
<dt>my $text = $token-&gt;text</dt> 
<dd>only for tokens of type text and comment</dd>
</dl>
<p>Here's more detailed info about the tokens.</p>
<dl> 
<dt>Start tag</dt> 
<dd>The token has five elements: 'S', the element's name, a reference to a hash of attribute values keyed by attribute names, a reference to an array of attribute names in the order in which they appeared in the tag, and the literal text.</dd> 
<dt>End tag</dt> 
<dd>The token has three elements: 'E', the element's name, and the literal text.</dd> 
<dt>Character data (text)</dt> 
<dd>The token has three elements: 'T', the parsed text, and the literal text. All contiguous runs of text are gathered into single tokens; there will never be two 'T' tokens in a row.</dd> 
<dt>Comment</dt> 
<dd>The token has three elements: 'C', the parsed text of the comment, and the literal text.</dd> 
<dt>Processing instruction</dt> 
<dd>The token has four elements: 'PI', the target, the data, and the literal text.</dd>
</dl>
<p>The literal text includes any markup delimiters (pointy brackets, &lt;![CDATA[, etc.), entity references, and numeric character references and is in the XML document's original character encoding. All other text is in UTF-8 (unless the Latin option is set, in which case it's in ISO-8859-1) regardless of the original encoding, and all entity and character references are expanded.</p>
<p>If the Namespaces option is set, element and attribute names are prefixed by their (possibly empty) namespace URIs enclosed in curly brackets and xmlns:* attributes do not appear in 'S' tokens.</p> <h2>DIFFERENCES FROM HTML::TokeParser</h2>
<p>Uses a true XML parser rather than a modified HTML parser.</p>
<p>Text and comment tokens include extracted text as well as literal text.</p>
<p>PI tokens include target and data as well as literal text.</p>
<p>No tokens for declarations.</p>
<p>No &quot;textify&quot; hash.</p>
<p>unget_token correctly handles partial tokens returned by <b>get_tag()</b>.</p>
<p><b>begin_saving()</b> and <b>restore_saved()</b></p> <h2>EXAMPLES</h2>
<p>Example:</p>

<pre>    use XML::TokeParser;
    use strict;
                                                                               #
    my $text = '&lt;tag foo=&quot;bar&quot; foy=&quot;floy&quot;&gt; some text &lt;!--comment--&gt;&lt;/tag&gt;';
    my $p    = XML::TokeParser-&gt;new( \$text );
                                                                               #
    print $/;
                                                                               #
    while( defined( my $t = $p-&gt;get_token() ) ){
        local $\=&quot;\n&quot;;
        print '         raw = ', $t-&gt;raw;
                                                                               #
        if( $t-&gt;tag ){
            print '         tag = ', $t-&gt;tag;
                                                                               #
            if( $t-&gt;is_start_tag ) {
                print '        attr = ', join ',', %{$t-&gt;attr};
                print '     attrseq = ', join ',', @{$t-&gt;attrseq};
            }
                                                                               #
            print 'is_tag       ', $t-&gt;is_tag;
            print 'is_start_tag ', $t-&gt;is_start_tag;
            print 'is_end_tag   ', $t-&gt;is_end_tag;
        }
        elsif( $t-&gt;is_pi ){
            print '      target = ', $t-&gt;target;
            print '        data = ', $t-&gt;data;
            print 'is_pi        ', $t-&gt;is_pi;
        }
        else {
            print '        text = ', $t-&gt;text;
            print 'is_text      ', $t-&gt;is_text;
            print 'is_comment   ', $t-&gt;is_comment;
        }
                                                                               #
        print $/;
    }
    __END__
</pre>
<p>Output:</p>

<pre>             raw = &lt;tag foo=&quot;bar&quot; foy=&quot;floy&quot;&gt;
             tag = tag
            attr = foo,bar,foy,floy
         attrseq = foo,foy
    is_tag       1
    is_start_tag 1
    is_end_tag   0
             raw =  some text 
            text =  some text 
    is_text      1
    is_comment   0
             raw = &lt;!--comment--&gt;
            text = comment
    is_text      0
    is_comment   1
             raw = &lt;/tag&gt;
             tag = tag
    is_tag       1
    is_start_tag 0
    is_end_tag   1
</pre> <h2>BUGS</h2>
<p>To report bugs, go to &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-TokeParser&gt; or send mail to &lt;bug-XML-Tokeparser@rt.cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2003 D.H. aka PodMaster (current maintainer). Copyright (c) 2001 Eric Bohlman (original author).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. If you don't know what this means, visit &lt;http://perl.com/&gt; or &lt;http://cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::TokeParser, XML::Parser, XML::Catalog, XML::Smart, XML::Twig.</p>
