---
title: "XML::TreePP(3)"
name: "xml-treepp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-treepp/"
description: "XML::TreePP – Pure Perl implementation for parsing/writing XML documents"
---

<p>XML::TreePP -- Pure Perl implementation for parsing/writing XML documents</p> <h2>SYNOPSIS</h2>
<p>parse an XML document from file into hash tree:</p><pre><code>    use XML::TreePP;
    my $tpp = XML::TreePP-&gt;new();
    my $tree = $tpp-&gt;parsefile( "index.rdf" );
    print "Title: ", $tree-&gt;{"rdf:RDF"}-&gt;{item}-&gt;[0]-&gt;{title}, "\n";
    print "URL:   ", $tree-&gt;{"rdf:RDF"}-&gt;{item}-&gt;[0]-&gt;{link}, "\n";</code></pre><p>write an XML document as string from hash tree:</p><pre><code>    use XML::TreePP;
    my $tpp = XML::TreePP-&gt;new();
    my $tree = { rss =&gt; { channel =&gt; { item =&gt; [ {
        title   =&gt; "The Perl Directory",
        link    =&gt; "http://www.perl.org/",
    }, {
        title   =&gt; "The Comprehensive Perl Archive Network",
        link    =&gt; "http://cpan.perl.org/",
    } ] } } };
    my $xml = $tpp-&gt;write( $tree );
    print $xml;</code></pre><p>get a remote XML document by HTTP-GET and parse it into hash tree:</p><pre><code>    use XML::TreePP;
    my $tpp = XML::TreePP-&gt;new();
    my $tree = $tpp-&gt;parsehttp( GET =&gt; "http://use.perl.org/index.rss" );
    print "Title: ", $tree-&gt;{"rdf:RDF"}-&gt;{channel}-&gt;{title}, "\n";
    print "URL:   ", $tree-&gt;{"rdf:RDF"}-&gt;{channel}-&gt;{link}, "\n";</code></pre><p>get a remote XML document by HTTP-POST and parse it into hash tree:</p><pre><code>    use XML::TreePP;
    my $tpp = XML::TreePP-&gt;new( force_array =&gt; [qw( item )] );
    my $cgiurl = "http://search.hatena.ne.jp/keyword";
    my $keyword = "ajax";
    my $cgiquery = "mode=rss2&amp;word=".$keyword;
    my $tree = $tpp-&gt;parsehttp( POST =&gt; $cgiurl, $cgiquery );
    print "Link: ", $tree-&gt;{rss}-&gt;{channel}-&gt;{item}-&gt;[0]-&gt;{link}, "\n";
    print "Desc: ", $tree-&gt;{rss}-&gt;{channel}-&gt;{item}-&gt;[0]-&gt;{description}, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>XML::TreePP module parses an XML document and expands it for a hash tree. This generates an XML document from a hash tree as the opposite way around. This is a pure Perl implementation and requires no modules depended. This can also fetch and parse an XML document from remote web server like the XMLHttpRequest object does at JavaScript language.</p> <h2>EXAMPLES</h2> <h3>Parse XML file</h3>
<p>Sample XML document:</p>

<pre>    &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    &lt;family name=&quot;Kawasaki&quot;&gt;
        &lt;father&gt;Yasuhisa&lt;/father&gt;
        &lt;mother&gt;Chizuko&lt;/mother&gt;
        &lt;children&gt;
            &lt;girl&gt;Shiori&lt;/girl&gt;
            &lt;boy&gt;Yusuke&lt;/boy&gt;
            &lt;boy&gt;Kairi&lt;/boy&gt;
        &lt;/children&gt;
    &lt;/family&gt;
</pre>
<p>Sample program to read a xml file and dump it:</p>

<pre>    use XML::TreePP;
    use Data::Dumper;
    my $tpp = XML::TreePP-&gt;new();
    my $tree = $tpp-&gt;parsefile( &quot;family.xml&quot; );
    my $text = Dumper( $tree );
    print $text;
</pre>
<p>Result dumped:</p>

<pre>    $VAR1 = {
        'family' =&gt; {
            '-name' =&gt; 'Kawasaki',
            'father' =&gt; 'Yasuhisa',
            'mother' =&gt; 'Chizuko',
            'children' =&gt; {
                'girl' =&gt; 'Shiori'
                'boy' =&gt; [
                    'Yusuke',
                    'Kairi'
                ],
            }
        }
    };
</pre>
<p>Details:</p>

<pre>    print $tree-&gt;{family}-&gt;{father};        # the father's given name.
</pre>
<p>The prefix '-' is added on every attribute's name.</p>

<pre>    print $tree-&gt;{family}-&gt;{&quot;-name&quot;};       # the family name of the family
</pre>
<p>The array is used because the family has two boys.</p>

<pre>    print $tree-&gt;{family}-&gt;{children}-&gt;{boy}-&gt;[1];  # The second boy's name
    print $tree-&gt;{family}-&gt;{children}-&gt;{girl};      # The girl's name
</pre> <h3>Text node and attributes:</h3>
<p>If a element has both of a text node and attributes or both of a text node and other child nodes, value of a text node is moved to &quot;#text&quot; like child nodes.</p>

<pre>    use XML::TreePP;
    use Data::Dumper;
    my $tpp = XML::TreePP-&gt;new();
    my $source = '&lt;span class=&quot;author&quot;&gt;Kawasaki Yusuke&lt;/span&gt;';
    my $tree = $tpp-&gt;parse( $source );
    my $text = Dumper( $tree );
    print $text;
</pre>
<p>The result dumped is following:</p>

<pre>    $VAR1 = {
        'span' =&gt; {
            '-class' =&gt; 'author',
            '#text'  =&gt; 'Kawasaki Yusuke'
        }
    };
</pre>
<p>The special node name of &quot;#text&quot; is used because this elements has attribute(s) in addition to the text node. See also &quot;text_node_key&quot; option.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This constructor method returns a new XML::TreePP object with %options.</p>

<pre>    $tpp = XML::TreePP-&gt;new( %options );
</pre> <h3>set</h3>
<p>This method sets a option value for &quot;option_name&quot;. If $option_value is not defined, its option is deleted.</p>

<pre>    $tpp-&gt;set( option_name =&gt; $option_value );
</pre>
<p>See OPTIONS section below for details.</p> <h3>get</h3>
<p>This method returns a current option value for &quot;option_name&quot;.</p>

<pre>    $tpp-&gt;get( 'option_name' );
</pre> <h3>parse</h3>
<p>This method reads an XML document by string and returns a hash tree converted. The first argument is a scalar or a reference to a scalar.</p>

<pre>        $tree = $tpp-&gt;parse( $source );
</pre> <h3>parsefile</h3>
<p>This method reads an XML document by file and returns a hash tree converted. The first argument is a filename.</p>

<pre>    $tree = $tpp-&gt;parsefile( $file );
</pre> <h3>parsehttp</h3>
<p>This method receives an XML document from a remote server via HTTP and returns a hash tree converted.</p>

<pre>    $tree = $tpp-&gt;parsehttp( $method, $url, $body, $head );
</pre>
<p>$method is a method of HTTP connection: GET/POST/PUT/DELETE $url is an URI of an XML file. $body is a request body when you use POST method. $head is a request headers as a hash ref. LWP::UserAgent module or HTTP::Lite module is required to fetch a file.</p>

<pre>    ( $tree, $xml, $code ) = $tpp-&gt;parsehttp( $method, $url, $body, $head );
</pre>
<p>In array context, This method returns also raw XML document received and HTTP response's status code.</p> <h3>write</h3>
<p>This method parses a hash tree and returns an XML document as a string.</p>

<pre>    $source = $tpp-&gt;write( $tree, $encode );
</pre>
<p>$tree is a reference to a hash tree.</p> <h3>writefile</h3>
<p>This method parses a hash tree and writes an XML document into a file.</p>

<pre>    $tpp-&gt;writefile( $file, $tree, $encode );
</pre>
<p>$file is a filename to create. $tree is a reference to a hash tree.</p> <h2>OPTIONS FOR PARSING XML</h2>
<p>This module accepts option parameters following:</p> <h3>force_array</h3>
<p>This option allows you to specify a list of element names which should always be forced into an array representation.</p>

<pre>    $tpp-&gt;set( force_array =&gt; [ 'rdf:li', 'item', '-xmlns' ] );
</pre>
<p>The default value is null, it means that context of the elements will determine to make array or to keep it scalar or hash. Note that the special wildcard name '*' means all elements.</p> <h3>force_hash</h3>
<p>This option allows you to specify a list of element names which should always be forced into an hash representation.</p>

<pre>    $tpp-&gt;set( force_hash =&gt; [ 'item', 'image' ] );
</pre>
<p>The default value is null, it means that context of the elements will determine to make hash or to keep it scalar as a text node. See also &quot;text_node_key&quot; option below. Note that the special wildcard name '*' means all elements.</p> <h3>cdata_scalar_ref</h3>
<p>This option allows you to convert a cdata section into a reference for scalar on parsing an XML document.</p>

<pre>    $tpp-&gt;set( cdata_scalar_ref =&gt; 1 );
</pre>
<p>The default value is false, it means that each cdata section is converted into a scalar.</p> <h3>user_agent</h3>
<p>This option allows you to specify a HTTP_USER_AGENT string which is used by <b>parsehttp()</b> method.</p>

<pre>    $tpp-&gt;set( user_agent =&gt; 'Mozilla/4.0 (compatible; ...)' );
</pre>
<p>The default string is 'XML-TreePP/#.##', where '#.##' is substituted with the version number of this library.</p> <h3>http_lite</h3>
<p>This option forces <b>pasrsehttp()</b> method to use a HTTP::Lite instance.</p>

<pre>    my $http = HTTP::Lite-&gt;new();
    $tpp-&gt;set( http_lite =&gt; $http );
</pre> <h3>lwp_useragent</h3>
<p>This option forces <b>parsehttp()</b> method to use a LWP::UserAgent instance.</p>

<pre>    my $ua = LWP::UserAgent-&gt;new();
    $ua-&gt;timeout( 60 );
    $ua-&gt;env_proxy;
    $tpp-&gt;set( lwp_useragent =&gt; $ua );
</pre>
<p>You may use this with LWP::UserAgent::WithCache.</p> <h3>base_class</h3>
<p>This blesses class name for each element's hashref. Each class is named straight as a child class of it parent class.</p>

<pre>    $tpp-&gt;set( base_class =&gt; 'MyElement' );
    my $xml  = '&lt;root&gt;&lt;parent&gt;&lt;child key=&quot;val&quot;&gt;text&lt;/child&gt;&lt;/parent&gt;&lt;/root&gt;';
    my $tree = $tpp-&gt;parse( $xml );
    print ref $tree-&gt;{root}-&gt;{parent}-&gt;{child}, &quot;\n&quot;;
</pre>
<p>A hash for &lt;child&gt; element above is blessed to &quot;MyElement::root::parent::child&quot; class. You may use this with Class::Accessor.</p> <h3>elem_class</h3>
<p>This blesses class name for each element's hashref. Each class is named horizontally under the direct child of &quot;MyElement&quot;.</p>

<pre>    $tpp-&gt;set( base_class =&gt; 'MyElement' );
    my $xml  = '&lt;root&gt;&lt;parent&gt;&lt;child key=&quot;val&quot;&gt;text&lt;/child&gt;&lt;/parent&gt;&lt;/root&gt;';
    my $tree = $tpp-&gt;parse( $xml );
    print ref $tree-&gt;{root}-&gt;{parent}-&gt;{child}, &quot;\n&quot;;
</pre>
<p>A hash for &lt;child&gt; element above is blessed to &quot;MyElement::child&quot; class.</p> <h3>xml_deref</h3>
<p>This option dereferences the numeric character references, like &amp;#xEB;, &amp;#28450;, etc., in an XML document when this value is true.</p>

<pre>    $tpp-&gt;set( xml_deref =&gt; 1 );
</pre>
<p>Note that, for security reasons and your convenient, this module dereferences the predefined character entity references, &amp;amp;, &amp;lt;, &amp;gt;, &amp;apos; and &amp;quot;, and the numeric character references up to U+007F without xml_deref per default.</p> <h3>require_xml_decl</h3>
<p>This option requires XML declaration at the top of XML document to parse.</p>

<pre>    $tpp-&gt;set( require_xml_decl =&gt; 1 );
</pre>
<p>This will die when &lt;?xml .../?&gt; declration not found.</p> <h2>OPTIONS FOR WRITING XML</h2> <h3>first_out</h3>
<p>This option allows you to specify a list of element/attribute names which should always appears at first on output XML document.</p>

<pre>    $tpp-&gt;set( first_out =&gt; [ 'link', 'title', '-type' ] );
</pre>
<p>The default value is null, it means alphabetical order is used.</p> <h3>last_out</h3>
<p>This option allows you to specify a list of element/attribute names which should always appears at last on output XML document.</p>

<pre>    $tpp-&gt;set( last_out =&gt; [ 'items', 'item', 'entry' ] );
</pre> <h3>indent</h3>
<p>This makes the output more human readable by indenting appropriately.</p>

<pre>    $tpp-&gt;set( indent =&gt; 2 );
</pre>
<p>This doesn't strictly follow the XML specification but does looks nice.</p> <h3>xml_decl</h3>
<p>This module inserts an XML declaration on top of the XML document generated per default. This option forces to change it to another or just remove it.</p>

<pre>    $tpp-&gt;set( xml_decl =&gt; '' );
</pre> <h3>output_encoding</h3>
<p>This option allows you to specify a encoding of the XML document generated by write/writefile methods.</p>

<pre>    $tpp-&gt;set( output_encoding =&gt; 'UTF-8' );
</pre>
<p>On Perl 5.8.0 and later, you can select it from every encodings supported by Encode.pm. On Perl 5.6.x and before with Jcode.pm, you can use &quot;Shift_JIS&quot;, &quot;EUC-JP&quot;, &quot;ISO-2022-JP&quot; and &quot;UTF-8&quot;. The default value is &quot;UTF-8&quot; which is recommended encoding.</p> <h3>empty_element_tag_end</h3>
<pre>    $tpp-&gt;set( empty_element_tag_end =&gt; '&gt;' );
</pre>
<p>Set characters which close empty tag. The default value is ' /&gt;'.</p> <h2>OPTIONS FOR BOTH</h2> <h3>utf8_flag</h3>
<p>This makes utf8 flag on for every element's value parsed and makes it on for the XML document generated as well.</p>

<pre>    $tpp-&gt;set( utf8_flag =&gt; 1 );
</pre>
<p>Perl 5.8.1 or later is required to use this.</p> <h3>attr_prefix</h3>
<p>This option allows you to specify a prefix character(s) which is inserted before each attribute names.</p>

<pre>    $tpp-&gt;set( attr_prefix =&gt; '@' );
</pre>
<p>The default character is '-'. Or set '@' to access attribute values like E4X, ECMAScript for XML. Zero-length prefix '' is available as well, it means no prefix is added.</p> <h3>text_node_key</h3>
<p>This option allows you to specify a hash key for text nodes.</p>

<pre>    $tpp-&gt;set( text_node_key =&gt; '#text' );
</pre>
<p>The default key is &quot;#text&quot;.</p> <h3>ignore_error</h3>
<p>This module calls Carp::croak function on an error per default. This option makes all errors ignored and just returns.</p>

<pre>    $tpp-&gt;set( ignore_error =&gt; 1 );
</pre> <h3>use_ixhash</h3>
<p>This option keeps the order for each element appeared in XML. Tie::IxHash module is required.</p>

<pre>    $tpp-&gt;set( use_ixhash =&gt; 1 );
</pre>
<p>This makes parsing performance slow. (about 100% slower than default)</p> <h2>AUTHOR</h2>
<p>Yusuke Kawasaki, http://www.kawa.net/</p> <h2>REPOSITORY</h2>
<p>https://github.com/kawanet/XML-TreePP</p> <h2>COPYRIGHT</h2>
<p>The following copyright notice applies to all the files provided in this distribution, including binary files, unless explicitly noted otherwise.</p>
<p>Copyright 2006-2010 Yusuke Kawasaki</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
