---
title: "XML::Hash::LX(3)"
name: "xml-hash-lx"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-hash-lx/"
description: "XML::Hash::LX – Convert hash to xml and xml to hash using LibXML"
---

<p>XML::Hash::LX – Convert hash to xml and xml to hash using LibXML</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Hash::LX;
    my $hash = xml2hash $xmlstring, attr =&gt; '.', text =&gt; '~';
    my $hash = xml2hash $xmldoc;
    
    my $xmlstr = hash2html $hash, attr =&gt; '+', text =&gt; '#text';
    my $xmldoc = hash2html $hash, doc =&gt; 1, attr =&gt; '+';
    
    # Usage with XML::LibXML
    my $doc = XML::LibXML-&gt;new-&gt;parse_string($xml);
    my $xp  = XML::LibXML::XPathContext-&gt;new($doc);
    $xp-&gt;registerNs('rss', 'http://purl.org/rss/1.0/');
    # then process xpath
    for ($xp-&gt;findnodes('//rss:item')) {
        # and convert to hash concrete nodes
        my $item = xml2hash($_);
        print Dumper+$item
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a companion for &quot;XML::LibXML&quot;. It operates with LibXML objects, could return or accept LibXML objects, and may be used for easy data transformations</p>
<p>It is faster in parsing then XML::Simple, XML::Hash, XML::Twig and of course much slower than XML::Bare ;)</p>
<p>It is faster in composing than XML::Hash, but slower than XML::Simple</p>
<p>Parse benchmark:</p>

<pre>               Rate   Simple     Hash     Twig Hash::LX     Bare
    Simple   11.3/s       --      -2%     -16%     -44%     -97%
    Hash     11.6/s       2%       --     -14%     -43%     -97%
    Twig     13.5/s      19%      16%       --     -34%     -96%
    Hash::LX 20.3/s      79%      75%      51%       --     -95%
    Bare      370/s    3162%    3088%    2650%    1721%       --
</pre>
<p>Compose benchmark:</p>

<pre>               Rate     Hash Hash::LX   Simple
    Hash     49.2/s       --     -18%     -40%
    Hash::LX 60.1/s      22%       --     -26%
    Simple   81.5/s      66%      36%       --
</pre>
<p>Benchmark was done on &lt;http://search.cpan.org/uploads.rdf&gt;</p> <h2>EXPORT</h2>
<p>&quot;xml2hash&quot; and &quot;hash2xml&quot; are exported by default</p> <h3>:inject</h3>
<p>Inject toHash method in the namespace of XML::LibXML::Node and allow one to call it on any subclass of XML::LibXML::Node directly</p>
<p>By default is disabled</p>

<pre>    use XML::Hash::LX ':inject';
    
    my $doc = XML::LibXML-&gt;new-&gt;parse_string($xml);
    my $hash = $doc-&gt;toHash(%opts);
</pre> <h2>FUNCTIONS</h2> <h3>xml2hash $xml, [ OPTIONS ]</h3>
<p>XML could be XML::LibXML::Document, XML::LibXML::DocumentPart or string</p> <h3>hash2xml $hash, [ doc =&gt; 1, ] [ OPTIONS ]</h3>
<p>Id &quot;doc&quot; option is true, then returned value is XML::LibXML::Document, not string</p> <h2>OPTIONS</h2>
<p>Every option could be passed as arguments to function or set as global variable in &quot;XML::Hash::LX&quot; namespace</p> <h3>%XML::Hash::LX::X2H</h3>
<p>Options respecting convertations from xml to hash</p>
<dl> 
<dt>order [ = 0 ]</dt> 
<dd><b>Strictly</b> keep the output order. When enabled, structures become more complex, but xml could be completely reverted</dd> 
<dt>attr [ = '-' ]</dt> 
<dd>Attribute prefix  <pre>        &lt;node attr=&quot;test&quot; /&gt;  =&gt;  { node =&gt; { -attr =&gt; &quot;test&quot; } }
    </pre> </dd> 
<dt>text [ = '#text' ]</dt> 
<dd>Key name for storing text  <pre>        &lt;node&gt;text&lt;sub /&gt;&lt;/node&gt;  =&gt;  { node =&gt; { sub =&gt; '', '#text' =&gt; &quot;test&quot; } }
    </pre> </dd> 
<dt>join [ = '' ]</dt> 
<dd>Join separator for text nodes, split by subnodes <p>Ignored when &quot;order&quot; in effect</p>  <pre>        # default:
        xml2hash( '&lt;item&gt;Test1&lt;sub /&gt;Test2&lt;/item&gt;' )
        : { item =&gt; { sub =&gt; '', '~' =&gt; 'Test1Test2' } };
        
        # global
        $XML::Hash::LX::X2H{join} = '+';
        xml2hash( '&lt;item&gt;Test1&lt;sub /&gt;Test2&lt;/item&gt;' )
        : { item =&gt; { sub =&gt; '', '~' =&gt; 'Test1+Test2' } };
        
        # argument
        xml2hash( '&lt;item&gt;Test1&lt;sub /&gt;Test2&lt;/item&gt;', join =&gt; '+' )
        : { item =&gt; { sub =&gt; '', '~' =&gt; 'Test1+Test2' } };
    </pre> </dd> 
<dt>trim [ = 1 ]</dt> 
<dd>Trim leading and trailing whitespace from text nodes</dd> 
<dt>cdata [ = undef ]</dt> 
<dd>When defined, CDATA sections will be stored under this key  <pre>        # cdata = undef
        &lt;node&gt;&lt;![CDATA[ test ]]&gt;&lt;/node&gt;  =&gt;  { node =&gt; 'test' }
        # cdata = '#'
        &lt;node&gt;&lt;![CDATA[ test ]]&gt;&lt;/node&gt;  =&gt;  { node =&gt; { '#' =&gt; 'test' } }
    </pre> </dd> 
<dt>comm [ = undef ]</dt> 
<dd>When defined, comments sections will be stored under this key <p>When undef, comments will be ignored</p>  <pre>        # comm = undef
        &lt;node&gt;&lt;!-- comm --&gt;&lt;sub/&gt;&lt;/node&gt;  =&gt;  { node =&gt; { sub =&gt; '' } }
        # comm = '/'
        &lt;node&gt;&lt;!-- comm --&gt;&lt;sub/&gt;&lt;/node&gt;  =&gt;  { node =&gt; { sub =&gt; '', '/' =&gt; 'comm' } }
    </pre> </dd>
</dl> <h3>$XML::Hash::LX::X2A [ = 0 ]</h3>
<p>Global array casing</p>
<p>Ignored when &quot;X2H{order}&quot; in effect</p>
<p>As option should be passed as</p>

<pre>        xml2hash $xml, array =&gt; 1;
</pre>
<p>Effect:</p>

<pre>        # $X2A = 0
        &lt;node&gt;&lt;sub/&gt;&lt;/node&gt;  =&gt;  { node =&gt; { sub =&gt; '' } }
        # $X2A = 1
        &lt;node&gt;&lt;sub/&gt;&lt;/node&gt;  =&gt;  { node =&gt; [ { sub =&gt; [ '' ] } ] }
</pre> <h3>%XML::Hash::LX::X2A</h3>
<p>By element array casing</p>
<p>Ignored when &quot;X2H{order}&quot; in effect</p>
<p>As option should be passed as</p>

<pre>        xml2hash $xml, array =&gt; [ nodes list ];
</pre>
<p>Effect:</p>

<pre>        # %X2A = ()
        &lt;node&gt;&lt;sub/&gt;&lt;/node&gt;  =&gt;  { node =&gt; { sub =&gt; '' } }
        # %X2A = ( sub =&gt; 1 )
        &lt;node&gt;&lt;sub/&gt;&lt;/node&gt;  =&gt;  { node =&gt; { sub =&gt; [ '' ] } }
</pre> <h3>%XML::Hash::LX::H2X</h3>
<p>Options respecting convertations from hash to xml</p>
<dl> 
<dt>encoding [ = 'utf-8' ]</dt> 
<dd>XML output encoding</dd> 
<dt>attr [ = '-' ]</dt> 
<dd>Attribute prefix  <pre>        { node =&gt; { -attr =&gt; &quot;test&quot;, sub =&gt; 'test' } }
        &lt;node attr=&quot;test&quot;&gt;&lt;sub&gt;test&lt;/sub&gt;&lt;/node&gt;
    </pre> </dd> 
<dt>text [ = '#text' ]</dt> 
<dd>Key name for storing text  <pre>        { node =&gt; { sub =&gt; '', '#text' =&gt; &quot;test&quot; } }
        &lt;node&gt;text&lt;sub /&gt;&lt;/node&gt;
        # or 
        &lt;node&gt;&lt;sub /&gt;text&lt;/node&gt;
        # order of keys is not predictable
    </pre> </dd> 
<dt>trim [ = 1 ]</dt> 
<dd>Trim leading and trailing whitespace from text nodes  <pre>        # trim = 1
        { node =&gt; { sub =&gt; [ '    ', 'test' ], '#text' =&gt; &quot;test&quot; } }
        &lt;node&gt;test&lt;sub&gt;test&lt;/sub&gt;&lt;/node&gt;
        # trim = 0
        { node =&gt; { sub =&gt; [ '    ', 'test' ], '#text' =&gt; &quot;test&quot; } }
        &lt;node&gt;test&lt;sub&gt;    test&lt;/sub&gt;&lt;/node&gt;
    </pre> </dd> 
<dt>cdata [ = undef ]</dt> 
<dd>When defined, such key elements will be saved as CDATA sections  <pre>        # cdata = undef
        { node =&gt; { '#' =&gt; 'test' } } =&gt; &lt;node&gt;&lt;#&gt;test&lt;/#&gt;&lt;/node&gt; # it's bad ;)
        # cdata = '#'
        { node =&gt; { '#' =&gt; 'test' } } =&gt; &lt;node&gt;&lt;![CDATA[test]]&gt;&lt;/node&gt;
    </pre> </dd> 
<dt>comm [ = undef ]</dt> 
<dd>When defined, such key elements will be saved as comment sections  <pre>        # comm = undef
        { node =&gt; { '/' =&gt; 'test' } } =&gt; &lt;node&gt;&lt;/&gt;test&lt;//&gt;&lt;/node&gt; # it's very bad! ;)
        # comm = '/'
        { node =&gt; { '/' =&gt; 'test' } } =&gt; &lt;node&gt;&lt;!-- test --&gt;&lt;/node&gt;
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>None known</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>XML::Parser::Style::EasyTree <p>With default settings should produce the same output as this module. Settings are similar by effect</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons at cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Mons Anderson, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
