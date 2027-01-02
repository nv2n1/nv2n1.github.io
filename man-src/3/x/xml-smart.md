---
title: "XML::Smart(3)"
name: "xml-smart"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-smart/"
description: "XML::Smart – A smart, easy and powerful way to access or create XML from fiels, data and URLs."
---

<p>XML::Smart – A smart, easy and powerful way to access or create XML from fiels, data and URLs.</p> <h2>VERSION</h2>
<p>Version 1.78</p> <h2>SYNOPSIS</h2>
<p>This module provides an easy way to access/create XML data. It's based on a HASH tree created from the XML data, and enables dynamic access to it through the standard Perl syntax for Hash and Array, without necessarily caring about which you are working with. In other words, each point in the tree works as a Hash and an Array at the same time!</p><p>This module additionally provides special resources such as: search for nodes by attribute, select an attribute value in each multiple node, change the returned format, and so on.</p><p>The module also automatically handles binary data (encoding/decoding to/from base64), CDATA (like contents with &lt;tags&gt;) and Unicode. It can be used to create XML files, load XML from the Web ( just by using an URL as the file path ) and has an easy way to send XML data through sockets - just adding the length of the data in the &lt;?xml?&gt; header.</p><p>You can use XML::Smart with XML::Parser, or with the 2 standard parsers of XML::Smart:</p><dl> 
<dt><i>XML::Smart::Parser</i></dt> 
 
<dt><i>XML::Smart::HTMLParser</i>.</dt> 

</dl><p>XML::Smart::HTMLParser can be used to load/parse wild/bad XML data, or HTML tags.</p><h2>Tutorial and F.A.Q.</h2>
<p>You can find some extra documents about <i>XML::Smart</i> at:</p>
<dl> 
<dt>XML::Smart::Tutorial - Tutorial and examples for XML::Smart.</dt> 
 
<dt>XML::Smart::FAQ - Frequently Asked Questions about XML::Smart.</dt> 

</dl> <h2>USAGE</h2>
<pre>  ## Create the object and load the file:
  my $XML = XML::Smart-&gt;new('file.xml') ;
  
  ## Force the use of the parser 'XML::Smart::Parser'.
  my $XML = XML::Smart-&gt;new('file.xml' , 'XML::Smart::Parser') ;
  
  ## Get from the web:
  my $XML = XML::Smart-&gt;new('http://www.perlmonks.org/index.pl?node_id=16046') ;
  ## Cut the root:
  $XML = $XML-&gt;cut_root ;
  ## Or change the root:
  $XML = $XML-&gt;{hosts} ;
  ## Get the address [0] of server [0]:
  my $srv0_addr0 = $XML-&gt;{server}[0]{address}[0] ;
  ## ...or...
  my $srv0_addr0 = $XML-&gt;{server}{address} ;
  
  ## Get the server where the attibute 'type' eq 'suse':
  my $server = $XML-&gt;{server}('type','eq','suse') ;
  
  ## Get the address again:
  my $addr1 = $server-&gt;{address}[1] ;
  ## ...or...
  my $addr1 = $XML-&gt;{server}('type','eq','suse'){address}[1] ;
  
  ## Get all the addresses of a server:
  my @addrs = @{$XML-&gt;{server}{address}} ;
  ## ...or...
  my @addrs = $XML-&gt;{server}{address}('@') ;
  
  ## Get a list of types of all the servers:
  my @types = $XML-&gt;{server}('[@]','type') ;
  
  ## Add a new server node:
  my $newsrv = {
  os      =&gt; 'Linux' ,
  type    =&gt; 'Mandrake' ,
  version =&gt; 8.9 ,
  address =&gt; [qw(192.168.3.201 192.168.3.202)]
  } ;
  
  push(@{$XML-&gt;{server}} , $newsrv) ;
  ## Get/rebuild the XML data:
  my $xmldata = $XML-&gt;data ;
  
  ## Save in some file:
  $XML-&gt;save('newfile.xml') ;
  
  ## Send through a socket:
  print $socket $XML-&gt;data(length =&gt; 1) ; ## show the 'length' in the XML header to the
                                          ## socket know the amount of data to read.
  
  __DATA__
  &lt;?xml version=&quot;1.0&quot; encoding=&quot;iso-8859-1&quot;?&gt;
  &lt;hosts&gt;
    &lt;server os=&quot;linux&quot; type=&quot;redhat&quot; version=&quot;8.0&quot;&gt;
      &lt;address&gt;192.168.0.1&lt;/address&gt;
      &lt;address&gt;192.168.0.2&lt;/address&gt;
    &lt;/server&gt;
    &lt;server os=&quot;linux&quot; type=&quot;suse&quot; version=&quot;7.0&quot;&gt;
      &lt;address&gt;192.168.1.10&lt;/address&gt;
      &lt;address&gt;192.168.1.20&lt;/address&gt;
    &lt;/server&gt;
    &lt;server address=&quot;192.168.2.100&quot; os=&quot;linux&quot; type=&quot;conectiva&quot; version=&quot;9.0&quot;/&gt;
  &lt;/hosts&gt;
</pre> <h2>METHODS</h2> <h3>new (FILE|DATA|URL , PARSER , OPTIONS)</h3>
<p>Create a XML object.</p>
<p><b>Arguments:</b></p>
<dl> 
<dt>FILE|DATA|URL</dt> 
<dd>The first argument can be:  <pre>  - XML data as string.
  - File path.
  - File Handle (GLOB).
  - URL (Need LWP::UserAgent).
    </pre> <p>If not passed, a null XML tree is started, where you should create your own XML data, than build/save/send it.</p> </dd> 
<dt>PARSER <b>(optional)</b></dt> 
<dd>Set the XML parser to use. Options:  <pre>  XML::Parser
  XML::Smart::Parser
  XML::Smart::HTMLParser
    </pre> <p><i>XML::Smart::Parser</i> can only handle basic XML data (not supported PCDATA, and any header like: ENTITY, NOTATION, etc...), but is a good choice when you don't want to install big modules to parse XML, since it comes with the main module. But it still can handle CDATA and binary data.</p> <p>** See <i>&quot;PARSING HTML as XML&quot;</i> for <b>XML::Smart::HTMLParser</b>.</p> <p>Aliases for the options:</p>  <pre>  SMART|REGEXP   =&gt; XML::Smart::Parser
  HTML           =&gt; XML::Smart::HTMLParser
    </pre> <p><i>Default:</i></p> <p>If not set it will look for XML::Parser and load it. If XML::Parser can't be loaded it will use XML::Smart::Parser, which is actually a clone of XML::Parser::Lite with some fixes.</p> </dd> 
<dt>OPTIONS</dt> 
<dd>You can force the uper case and lower case for tags (nodes) and arguments (attributes), and other extra things.</dd>
</dl> <dl> 
<dt>lowtag</dt> 
<dd>Make the tags lower case.</dd> 
<dt>lowarg</dt> 
<dd>Make the arguments lower case.</dd> 
<dt>upertag</dt> 
<dd>Make the tags uper case.</dd> 
<dt>uperarg</dt> 
<dd>Make the arguments uper case.</dd> 
<dt>arg_single</dt> 
<dd>Set the value of arguments to 1 when they have a <i>undef</i> value. <p><i>** This option will work only when the XML is parsed by </i><b><i>XML::Smart::HTMLParser</i></b><i>, since it accept arguments without values:</i></p>  <pre>  my $xml = new XML::Smart(
  '&lt;root&gt;&lt;foo arg1=&quot;&quot; flag&gt;&lt;/root&gt;' ,
  'XML::Smart::HTMLParser' ,
  arg_single =&gt; 1 ,
  ) ;
    </pre> <p>In this example the option &quot;arg_single&quot; was used, what will define <i>flag</i> to 1, but <i>arg1</i> will still have a null string value (&quot;&quot;).</p> <p>Here's the tree of the example above:</p>  <pre>  'root' =&gt; {
              'foo' =&gt; {
                         'flag' =&gt; 1,
                         'arg1' =&gt; ''
                       },
            },
    </pre> </dd> 
<dt>use_spaces</dt> 
<dd>Accept contents that have only spaces.</dd> 
<dt>on_start (CODE) <i>*optional</i></dt> 
<dd>Code/sub to call on start a tag. <p><i>** This will be called after XML::Smart parse the tag, should be used only if you want to change the tree.</i></p> </dd> 
<dt>on_char (CODE) <i>*optional</i></dt> 
<dd>Code/sub to call on content. <p><i>** This will be called after XML::Smart parse the tag, should be used only if you want to change the tree.</i></p> </dd> 
<dt>on_end (CODE) <i>*optional</i></dt> 
<dd>Code/sub to call on end a tag. <p><i>** This will be called after XML::Smart parse the tag, should be used only if you want to change the tree.</i></p> </dd>
</dl> <p><i>** This options are applied when the XML data is loaded. For XML generation see </i><b><i>data()</i></b><i> OPTIONS.</i></p> <p><b>Examples of use:</b></p>

<pre>  my $xml_from_url = XML::Smart-&gt;new(&quot;http://www.perlmonks.org/index.pl?node_id=16046&quot;) ;
  
  ...
  
  my $xml_from_str = XML::Smart-&gt;new(q`&lt;?xml version=&quot;1.0&quot; encoding=&quot;iso-8859-1&quot; ?&gt;
  &lt;root&gt;
    &lt;foo arg=&quot;xyz&quot;/&gt;
  &lt;/root&gt;
  `) ;
  ...
  my $null_xml = XML::Smart-&gt;new() ;
  ...
  my $xml_from_html = XML::Smart-&gt;new($html_data , 'html' ,
  lowtag =&gt; 1 ,
  lowarg =&gt; 1 ,
  on_char =&gt; sub {
               my ( $tag , $pointer , $pointer_back , $cont) = @_ ;
               $pointer-&gt;{extra_arg} = 123 ; ## add an extrar argument.
               $pointer_back-&gt;{$tag}{extra_arg} = 123 ; ## Same, but using the previous pointer.
               $$cont .= &quot;\n&quot; ; ## append data to the content.
             }
  ) ;
</pre> <h3>apply_dtd (DTD , OPTIONS)</h3>
<p>Apply the <i>DTD</i> to the XML tree.</p>
<p><i>DTD</i> can be a source, file, GLOB or URL.</p>
<p>This method is useful if you need to have the XML generated by <i></i><b><i>data()</i></b><i></i> formated in a specific DTD, so, elements will be nodes automatically, attributes will be checked, required elements and attributes will be created, the element order will be set, etc...</p>
<p><b>OPTIONS:</b></p>
<dl> 
<dt>no_delete BOOL</dt> 
<dd>If TRUE tells that not defined elements and attributes in the DTD won't be deleted from the XML tree.</dd>
</dl>
<p><b>Example of use:</b></p>

<pre>  $xml-&gt;apply_dtd(q`
  &lt;!DOCTYPE cds [
  &lt;!ELEMENT cds (album+)&gt;
  &lt;!ATTLIST cds
            creator  CDATA
            date     CDATA #REQUIRED
            type     (a|b|c) #REQUIRED &quot;a&quot;
  &gt;
  &lt;!ELEMENT album (#PCDATA)&gt;
  ]&gt;
  ` ,
  no_delete =&gt; 1 ,
  );
</pre> <h3><b>args()</b></h3>
<p>Return the arguments names (not nodes).</p> <h3><b>args_values()</b></h3>
<p>Return the arguments values (not nodes).</p> <h3><b>back()</b></h3>
<p>Get back one level the pointer in the tree.</p>
<p>** Se <i></i><b><i>base()</i></b><i></i>.</p> <h3><b>base()</b></h3>
<p>Get back to the base of the tree.</p>
<p>Each query to the XML::Smart object return an object pointing to a different place in the tree (and share the same HASH tree). So, you can get the main object again (an object that points to the base):</p>

<pre>  my $srv = $XML-&gt;{root}{host}{server} ;
  my $addr = $srv-&gt;{adress} ;
  my $XML2 = $srv-&gt;base() ;
  $XML2-&gt;{root}{hosts}...
</pre> <h3><b>content()</b></h3>
<p>Return the content of a node:</p>

<pre>  ## Data:
  &lt;foo&gt;my content&lt;/foo&gt;
  
  ## Access:
  
  my $content = $XML-&gt;{foo}-&gt;content ;
  print &quot;&lt;&lt;$content&gt;&gt;\n&quot; ; ## show: &lt;&lt;my content&gt;&gt;
  
  ## or just:
  my $content = $XML-&gt;{foo} ;
</pre>
<p><b>Also can be used with multiple contents:</b></p>
<p>For this XML data:</p>

<pre>  &lt;root&gt;
  content0
  &lt;tag1 arg=&quot;1&quot;/&gt;
  content1
  &lt;/root&gt;
</pre>
<p>Getting all the content:</p>

<pre>  my $all_content = $XML-&gt;{root}-&gt;content ;
  print &quot;[$all_content]\n&quot; ;
</pre>
<p>Output:</p>

<pre>  [
  content0
  
  content1
  ]
</pre>
<p>Getting in parts:</p>

<pre>  my @contents = $XML-&gt;{root}-&gt;content ;
  print &quot;[@contents[0]]\n&quot; ;
  print &quot;[@contents[1]]\n&quot; ;
</pre>
<p>Output</p>

<pre>  [
  content0
  ]
  [
  content1
  ]
</pre>
<p><b>Setting multiple contents:</b></p>

<pre>  $XML-&gt;{root}-&gt;content(0,&quot;aaaaa&quot;) ;
  $XML-&gt;{root}-&gt;content(1,&quot;bbbbb&quot;) ;
</pre>
<p>Output now will be:</p>

<pre>  [aaaaa]
  [bbbbb]
</pre>
<p>And now the XML data generated will be:</p>

<pre>  &lt;root&gt;aaaaa&lt;tag1 arg=&quot;1&quot;/&gt;bbbbb&lt;/root&gt;
</pre> <h3><b>copy()</b></h3>
<p>Return a copy of the XML::Smart object (pointing to the base).</p>
<p>** This is good when you want to keep 2 versions of the same XML tree in the memory, since one object can't change the tree of the other!</p>
<p><b>WARNING:</b> <b>set_node()</b>, <b>set_cdata()</b> and <b>set_binary()</b> changes are not persistent over copy - Once you create a second copy these states are lost.</p>
<p>b&lt;warning:&gt; do not copy after <b>apply_dtd()</b> unless you have checked for dtd errors.</p> <h3><b>cut_root()</b></h3>
<p>Cut the root key:</p>

<pre>  my $srv = $XML-&gt;{rootx}{host}{server} ;
  
  ## Or if you don't know the root name:
  $XML = $XML-&gt;cut_root() ;
  my $srv = $XML-&gt;{host}{server} ;
</pre>
<p>** Note that this will cut the root of the pointer in the tree. So, if you are in some place that have more than one key (multiple roots), the same object will be retuned without cut anything.</p> <h3>data (OPTIONS)</h3>
<p>Return the data of the XML object (rebuilding it).</p>
<p><b>Options:</b></p>
<dl> 
<dt>nodtd</dt> 
<dd>Do not add in the XML content the DTD applied by the method <i></i><b><i>apply_dtd()</i></b><i></i>.</dd> 
<dt>noident</dt> 
<dd>If set to true the data isn't idented.</dd> 
<dt>nospace</dt> 
<dd>If set to true the data isn't idented and doesn't have space between the tags (unless the CONTENT have).</dd> 
<dt>lowtag</dt> 
<dd>Make the tags lower case.</dd> 
<dt>lowarg</dt> 
<dd>Make the arguments lower case.</dd> 
<dt>upertag</dt> 
<dd>Make the tags uper case.</dd> 
<dt>uperarg</dt> 
<dd>Make the arguments uper case.</dd> 
<dt>length</dt> 
<dd>If set true, add the attribute 'length' with the size of the data to the xml header (&lt;?xml ...?&gt;). This is useful when you send the data through a socket, since the socket can know the total amount of data to read.</dd> 
<dt>noheader</dt> 
<dd>Do not add the &lt;?xml ...?&gt; header.</dd> 
<dt>nometagen</dt> 
<dd>Do not add the meta generator tag: &lt;?meta generator=&quot;XML::Smart&quot; ?&gt;</dd> 
<dt>meta</dt> 
<dd>Set the meta tags of the XML document.</dd> 
<dt>decode</dt> 
<dd>As of VERSION 1.73 there are three different base64 encodings that are used. They are picked based on which of them support the data provided. If you want to retrieve data using the 'data' function the resultant xml will have dt:dt=&quot;binary.based&quot; contained within it. To retrieve the decoded data use: $XML-&gt;data( decode =&gt; 1 ) <p>Examples:</p>  <pre>    my $meta = {
    build_from =&gt; &quot;wxWindows 2.4.0&quot; ,
    file =&gt; &quot;wx26.htm&quot; ,
    } ;
    
    print $XML-&gt;data( meta =&gt; $meta ) ;
    
    __DATA__
    &lt;?meta build_from=&quot;wxWindows 2.4.0&quot; file=&quot;wx283.htm&quot; ?&gt;
    </pre> <p>Multiple meta:</p>  <pre>    my $meta = [
    {build_from =&gt; &quot;wxWindows 2.4.0&quot; , file =&gt; &quot;wx26.htm&quot; } ,
    {script =&gt; &quot;genxml.pl&quot; , ver =&gt; &quot;1.0&quot; } ,
    ] ;
    
    __DATA__
    &lt;?meta build_from=&quot;wxWindows 2.4.0&quot; file=&quot;wx26.htm&quot; ?&gt;
    &lt;?meta script=&quot;genxml.pl&quot; ver=&quot;1.0&quot; ?&gt;
    </pre> <p>Or set directly the meta tag:</p>  <pre>    my $meta = '&lt;?meta foo=&quot;bar&quot; ?&gt;' ;
    ## For multiple:
    my $meta = ['&lt;?meta foo=&quot;bar&quot; ?&gt;' , '&lt;?meta x=&quot;1&quot; ?&gt;'] ;
    
    print $XML-&gt;data( meta =&gt; $meta ) ;
    </pre> </dd> 
<dt>tree</dt> 
<dd>Set the HASH tree to parse. If not set will use the tree of the XML::Smart object (<i></i><b><i>tree()</i></b><i></i>). ;</dd> 
<dt>wild</dt> 
<dd>Accept wild tags and arguments. <p>** This wont fix wrong keys and tags.</p> </dd> 
<dt>sortall</dt> 
<dd>Sort all the tags alphabetically. If not set will keep the order of the document loaded, or the order of tag creation. <i>Default:</i> off</dd>
</dl> <h3>data_pointer (OPTIONS)</h3>
<p>Make the tree from current point in the XML tree (not from the base as <b>data()</b>).</p>
<p>Accept the same OPTIONS of the method <b></b><b><i></i></b><b><i>data()</i></b><b><i></i></b><b></b>.</p> <h3><b>dump_tree()</b></h3>
<p>Dump the tree of the object using Data::Dumper.</p> <h3><b>dump_tree_pointer()</b></h3>
<p>Dump the tree of the object, from the pointer, using Data::Dumper.</p> <h3><b>dump_pointer()</b></h3>
<p><i>** Same as </i><b><i>dump_tree_pointer()</i></b><i></i>.</p> <h3>i()</h3>
<p>Return the index of the value.</p>
<p>** If the value is from an hash key (not an ARRAY ref) undef is returned.</p> <h3><b>is_node()</b></h3>
<p>Return if a key is a node.</p> <h3><b>key()</b></h3>
<p>Return the key of the value.</p>
<p>If wantarray return the index too: return(KEY , I) ;</p> <h3><b>nodes()</b></h3>
<p>Return the nodes (objects) in the pointer (keys that aren't arguments).</p> <h3><b>nodes_keys()</b></h3>
<p>Return the nodes names (not the object) in the pointer (keys that aren't arguments).</p> <h3><b>null()</b></h3>
<p>Return <i>true</i> if the XML object has a null tree or if the pointer is in some place that doesn't exist.</p> <h3><b>order()</b></h3>
<p>Return the order of the keys. See <i></i><b><i>set_order()</i></b><i></i>.</p> <h3><b>path()</b></h3>
<p>Return the path of the pointer.</p>
<p><i>Example</i>:</p>

<pre>  /hosts/server[1]/address[0]
</pre>
<p><b>Note that the index is 0 based and 'address' can be an attribute or a node, what is not compatible with XPath.</b></p>
<p><b>** See </b><b><i></i></b><b><i>path_as_xpath()</i></b><b><i></i></b><b>.</b></p> <h3><b>path_as_xpath()</b></h3>
<p>Return the path of the pointer in the XPath format.</p> <h3>pointer</h3>
<p>Return the HASH tree from the pointer.</p> <h3>pointer_ok</h3>
<p>Return a copy of the tree of the object, <b>from the pointer</b>, but without internal keys added by <i>XML::Smart</i>.</p> <h3>root</h3>
<p>Return the ROOT name of the XML tree (main key).</p>
<p>** See also <i></i><b><i>key()</i></b><i></i> for sub nodes.</p> <h3>save (FILEPATH , OPTIONS)</h3>
<p>Save the XML data inside a file.</p>
<p>Accept the same OPTIONS of the method <b></b><b><i></i></b><b><i>data()</i></b><b><i></i></b><b></b>.</p> <h3>set_auto</h3>
<p>Define the key to be handled automatically. Soo, <b>data()</b> will define automatically if it's a node, content or attribute.</p>
<p><i>** This method is useful to remove </i><b><i>set_node()</i></b><i>, </i><b><i>set_cdata()</i></b><i> and </i><b><i>set_binary()</i></b><i> changes.</i></p> <h3>set_auto_node</h3>
<p>Define the key as a node, and <b>data()</b> will define automatically if it's CDATA or BINARY.</p>
<p><i>** This method is useful to remove </i><b><i>set_cdata()</i></b><i> and </i><b><i>set_binary()</i></b><i> changes.</i></p> <h3>set_binary(BOOL)</h3>
<p>Define the node as a BINARY content when TRUE, or force to <b>not</b> handle it as a BINARY on FALSE.</p>
<p>Example of node handled as BINARY:</p>

<pre>  &lt;root&gt;&lt;foo dt:dt=&quot;binary.base64&quot;&gt;PGgxPnRlc3QgAzwvaDE+&lt;/foo&gt;&lt;/root&gt;
</pre>
<p>Original content of foo (the base64 data):</p>

<pre>  &lt;h1&gt;test \x03&lt;/h1&gt;
</pre> <h3>set_cdata(BOOL)</h3>
<p>Define the node as CDATA when TRUE, or force to <b>not</b> handle it as CDATA on FALSE.</p>
<p>Example of CDATA node:</p>

<pre>  &lt;root&gt;&lt;foo&gt;&lt;![CDATA[bla bla bla &lt;tag&gt; bla bla]]&gt;&lt;/foo&gt;&lt;/root&gt;
</pre> <h3>set_node(BOOL)</h3>
<p>Set/unset the current key as a node (tag).</p>
<p>** If BOOL is not defined will use <i>TRUE</i>.</p>
<p><b>WARNING:</b> You cannot set_node, copy the object and then set_node( 0 ) [ Unset node ]</p> <h3>set_order(KEYS)</h3>
<p>Set the order of the keys (nodes and attributes) in this point.</p> <h3>set_tag</h3>
<p>Same as set_node.</p> <h3><b>tree()</b></h3>
<p>Return the HASH tree of the XML data.</p>
<p>** Note that the real HASH tree is returned here. All the other ways return an object that works like a HASH/ARRAY through tie.</p> <h3><b>tree_pointer()</b></h3>
<p>Same as <i></i><b><i>pointer()</i></b><i></i>.</p> <h3><b>tree_ok()</b></h3>
<p>Return a copy of the tree of the object, but without internal keys added by <i>XML::Smart</i>, like <i>/order</i> and <i>/nodes</i>.</p> <h3><b>tree_pointer_ok()</b></h3>
<p>Return a copy of the tree of the object, <b>from the pointer</b>, but without internal keys added by <i>XML::Smart</i>.</p> <h3><b>xpath()</b> || <b>XPath()</b></h3>
<p>Return a XML::XPath object, based in the XML root in the tree.</p>

<pre>  ## look from the root:
  my $data = $XML-&gt;XPath-&gt;findnodes_as_string('/') ;
</pre>
<p><i>** Need XML::XPath installed, but only load when is needed.</i></p> <h3><b>xpath_pointer()</b> || <b>XPath_pointer()</b></h3>
<p>Return a XML::XPath object, based in the XML::Smart pointer in the tree.</p>

<pre>  ## look from this point, soo XPath '/' actually starts at /server/:
  
  my $srvs = $XML-&gt;{server} ;
  my $data = $srvs-&gt;XPath_pointer-&gt;findnodes_as_string('/') ;
</pre>
<p><i>** Need XML::XPath installed, but only load when is needed.</i></p> <h3>ANNIHILATE</h3>
<p>XML::Smart uses XML::XPath that, for perfomance reasons, leaks memory. The ensure that this memory is freed you can explicitly call ANNIHILATE before the XML::Smart object goes out of scope.</p> <h2>ACCESS</h2>
<p>To access the data you use the object in a way similar to HASH and ARRAY:</p>

<pre>  my $XML = XML::Smart-&gt;new('file.xml') ;
  
  my $server = $XML-&gt;{server} ;
</pre>
<p>But when you get a key {server}, you are actually accessing the data through <b>tie()</b>, not directly to the HASH tree inside the object, (This will fix wrong accesses):</p>

<pre>  ## {server} is a normal key, not an ARRAY ref:
  my $server = $XML-&gt;{server}[0] ; ## return $XML-&gt;{server}
  my $server = $XML-&gt;{server}[1] ; ## return UNDEF
  
  ## {server} has an ARRAY with 2 items:
  my $server = $XML-&gt;{server} ;    ## return $XML-&gt;{server}[0]
  my $server = $XML-&gt;{server}[0] ; ## return $XML-&gt;{server}[0]
  my $server = $XML-&gt;{server}[1] ; ## return $XML-&gt;{server}[1]
</pre>
<p>To get all the values of multiple elements/keys:</p>

<pre>  ## This work having only a string inside {address}, or with an ARRAY ref:
  my @addrsses = @{$XML-&gt;{server}{address}} ;
</pre> <h3>Select search</h3>
<p>When you don't know the position of the nodes, you can select it by some attribute value:</p>

<pre>  my $server = $XML-&gt;{server}('type','eq','suse') ; ## return $XML-&gt;{server}[1]
</pre>
<p>Syntax for the select search:</p>

<pre>  (NAME, CONDITION , VALUE)
</pre>
<dl> 
<dt>NAME</dt> 
<dd>The attribute name in the node (tag).</dd> 
<dt>CONDITION</dt> 
<dd>Can be  <pre>  eq  ne  ==  !=  &lt;=  &gt;=  &lt;  &gt;
    </pre> <p>For REGEX:</p>  <pre>  =~  !~
  
  ## Case insensitive:
  =~i !~i
    </pre> </dd> 
<dt>VALUE</dt> 
<dd>The value. <p>For REGEX use like this:</p>  <pre>  $XML-&gt;{server}('type','=~','^s\w+$') ;
    </pre> </dd>
</dl> <h3>Select attributes in multiple nodes:</h3>
<p>You can get the list of values of an attribute looking in all multiple nodes:</p>

<pre>  ## Get all the server types:
  my @types = $XML-&gt;{server}('[@]','type') ;
</pre>
<p>Also as:</p>

<pre>  my @types = $XML-&gt;{server}{type}('&lt;@') ;
</pre>
<p>Without the resource:</p>

<pre>  my @list ;
  my @servers = @{$XML-&gt;{server}} ;
  
  foreach my $servers_i ( @servers ) {
    push(@list , $servers_i-&gt;{type} ) ;
  }
</pre> <h3>Return format</h3>
<p>You can change the returned format:</p>
<p>Syntax:</p>

<pre>  (TYPE)
</pre>
<p>Where TYPE can be:</p>

<pre>  $  ## the content.
  @  ## an array (list of multiple values).
  %  ## a hash.
  .  ## The exact point in the tree, not an object.
  
  $@  ## an array, but with the content, not an objects.
  $%  ## a hash, but the values are the content, not an object.
  
  ## The use of $@ and $% is good if you don't want to keep the object
  ## reference (and save memory).
  
  @keys  ## The keys of the node. note that if you have a key with
         ## multiple nodes, it will be replicated (this is the
         ## difference of &quot;keys %{$this-&gt;{node}}&quot; ).
  &lt;@ ## Return the attribute in the previous node, but looking for
     ## multiple nodes. Example:
     
  my @names = $this-&gt;{method}{wxFrame}{arg}{name}('&lt;@') ;
  #### @names = (parent , id , title) ;
  
  &lt;xml&gt; ## Return a XML data from this point.
     
  __DATA__
  &lt;method&gt;
    &lt;wxFrame return=&quot;wxFrame&quot;&gt;
      &lt;arg name=&quot;parent&quot; type=&quot;wxWindow&quot; /&gt; 
      &lt;arg name=&quot;id&quot; type=&quot;wxWindowID&quot; /&gt; 
      &lt;arg name=&quot;title&quot; type=&quot;wxString&quot; /&gt; 
    &lt;/wxFrame&gt;
  &lt;/method&gt;
</pre>
<p>Example:</p>

<pre>  ## A servers content
  my $name = $XML-&gt;{server}{name}('$') ;
  ## ... or:
  my $name = $XML-&gt;{server}{name}-&gt;content ;
  ## ... or:
  my $name = $XML-&gt;{server}{name} ;
  $name = &quot;$name&quot; ;
  
  ## All the servers
  my @servers = $XML-&gt;{server}('@') ;
  ## ... or:
  my @servers = @{$XML-&gt;{server}} ;
  
  ## It still has the object reference:
  @servers[0]-&gt;{name} ;
  
  ## Without the reference:
  my @servers = $XML-&gt;{server}('$@') ;
  
  ## A XML data, same as data_pointer():
  my $xml_data = $XML-&gt;{server}('&lt;xml&gt;') ;
</pre> <h3>CONTENT</h3>
<p>If a {key} has a content you can access it directly from the variable or from the method:</p>

<pre>  my $server = $XML-&gt;{server} ;
  print &quot;Content: $server\n&quot; ;
  ## ...or...
  print &quot;Content: &quot;. $server-&gt;content .&quot;\n&quot; ;
</pre>
<p>So, if you use the object as a string it works as a string, if you use as an object it works as an object! ;-P</p>
<p><i>**See the method </i><b><i>content()</i></b><i> for more.</i></p> <h2>CREATING XML DATA</h2>
<p>To create XML data is easy, you just use as a normal HASH, but you don't need to care with multiple nodes, and ARRAY creation/convertion!</p>

<pre>  ## Create a null XML object:
  my $XML = XML::Smart-&gt;new() ;
  
  ## Add a server to the list:
  $XML-&gt;{server} = {
  os =&gt; 'Linux' ,
  type =&gt; 'mandrake' ,
  version =&gt; 8.9 ,
  address =&gt; '192.168.3.201' ,
  } ;
  
  ## The data now:
  &lt;server address=&quot;192.168.3.201&quot; os=&quot;Linux&quot; type=&quot;mandrake&quot; version=&quot;8.9&quot;/&gt;
  
  ## Add a new address to the server. Have an ARRAY creation, convertion
  ## of the previous key to ARRAY:
  $XML-&gt;{server}{address}[1] = '192.168.3.202' ;
  
  ## The data now:
  &lt;server os=&quot;Linux&quot; type=&quot;mandrake&quot; version=&quot;8.9&quot;&gt;
    &lt;address&gt;192.168.3.201&lt;/address&gt;
    &lt;address&gt;192.168.3.202&lt;/address&gt;
  &lt;/server&gt;
</pre>
<p>After create your XML tree you just save it or get the data:</p>

<pre>  ## Get the data:
  my $data = $XML-&gt;data ;
  
  ## Or save it directly:
  $XML-&gt;save('newfile.xml') ;
  
  ## Or send to a socket:
  print $socket $XML-&gt;data(length =&gt; 1) ;
</pre> <h2>BINARY DATA &amp; CDATA</h2>
<p>From version 1.2 <i>XML::Smart</i> can handle binary data and CDATA blocks automatically.</p>
<p><b>When parsing</b>, binary data will be detected as:</p>

<pre>  &lt;code dt:dt=&quot;binary.base64&quot;&gt;f1NPTUUgQklOQVJZIERBVEE=&lt;/code&gt;
</pre>
<p><i>Since this is the oficial automatically format for binary data at XML.com &lt;http://www.xml.com/pub/a/98/07/binary/binary.html&gt;.</i> The content will be decoded from base64 and saved in the object tree.</p>
<p>CDATA will be parsed as any other content, since CDATA is only a block that won't be parsed.</p>
<p><b>When creating XML data</b>, like at $XML-&gt;<b>data()</b>, the binary format and CDATA are detected using these rules:</p>

<pre>  BINARY:
  - If your data has characters that can't be in XML.
  * Characters accepted:
    
    \s \w \d
    !&quot;#$%&amp;'()*+,-./:;&lt;=&gt;?@[\]^`{|}~
    0x82, 0x83, 0x84, 0x85, 0x86, 0x87, 0x88, 0x89, 0x8a, 0x8b, 0x8c, 0x8e, 0x91, 0x92, 0x93, 0x94, 0x95, 0x96, 
    0x97, 0x98, 0x99, 0x9a, 0x9b, 0x9c, 0x9e, 0x9f, 0xa1, 0xa2, 0xa3, 0xa4, 0xa5, 0xa6, 0xa7, 0xa8, 0xa9, 0xaa, 
    0xab, 0xac, 0xad, 0xae, 0xaf, 0xb0, 0xb1, 0xb2, 0xb3, 0xb4, 0xb5, 0xb6, 0xb7, 0xb8, 0xb9, 0xba, 0xbb, 0xbc, 
    0xbd, 0xbe, 0xbf, 0xc0, 0xc1, 0xc2, 0xc3, 0xc4, 0xc5, 0xc6, 0xc7, 0xc8, 0xc9, 0xca, 0xcb, 0xcc, 0xcd, 0xce, 
    0xcf, 0xd0, 0xd1, 0xd2, 0xd3, 0xd4, 0xd5, 0xd6, 0xd7, 0xd8, 0xd9, 0xda, 0xdb, 0xdc, 0xdd, 0xde, 0xdf, 0xe0, 
    0xe1, 0xe2, 0xe3, 0xe4, 0xe5, 0xe6, 0xe7, 0xe8, 0xe9, 0xea, 0xeb, 0xec, 0xed, 0xee, 0xef, 0xf0, 0xf1, 0xf2, 
    0xf3, 0xf4, 0xf5, 0xf6, 0xf7, 0xf8, 0xf9, 0xfa, 0xfb, 0xfc, 0xfd, 0xfe, 0xff, 0x20
  TODO: 0x80, 0x81, 0x8d, 0x8f, 0x90, 0xa0 
  
  CDATA:
  - If have tags: &lt;...&gt;
  
  CONTENT: (&lt;tag&gt;content&lt;/tag&gt;)
  - If have \r\n\t, or ' and &quot; at the same time.
</pre>
<p>So, this will be a CDATA content:</p>

<pre>  &lt;code&gt;&lt;![CDATA[
    line1
    &lt;tag_not_parsed&gt;
    line2
  ]]&gt;&lt;/code&gt;
</pre>
<p>If binary content is detected, it will be converted to <b>base64</b> and a <b>dt:dt</b> attribute added in the tag to tell the format.</p>

<pre>  &lt;code dt:dt=&quot;binary.base64&quot;&gt;f1NPTUUgQklOQVJZIERBVEE=&lt;/code&gt;
</pre>
<p><b>NOTE:</b> As of VERSION 1.73 there are three different base64 encodings that are used. They are picked based on which of them support the data provided. If you want to retrieve data using the 'data' function the resultant xml will have dt:dt=&quot;binary.based&quot; contained within it. To retrieve the decoded data use: $XML-&gt;data( decode =&gt; 1 )</p> <h2>UNICODE and ASCII-extended (ISO-8859-1)</h2>
<p><i>XML::Smart</i> support only thse 2 encode types, Unicode (UTF-8) and ASCII-extended (ISO-8859-1), and must be enough. (<b>Note that UTF-8 is only supported on Perl-5.8+</b>).</p>
<p>When creating XML data, if any UTF-8 character is detected the <i>encoding</i> attribute in the &lt;?xml ...?&gt; header will be set to UTF-8:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;utf-8&quot; ?&gt;
  &lt;data&gt;0x82, 0x83&lt;/data&gt;
</pre>
<p>If not, the <i>iso-8859-1</i> is used:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;iso-8859-1&quot; ?&gt;
  &lt;data&gt;0x82&lt;/data&gt;
</pre>
<p>When loading XML data with UTF-8, Perl (5.8+) should make all the work internally.</p> <h2>PARSING HTML as XML, or BAD XML formats</h2>
<p>You can use the special parser <b>XML::Smart::HTMLParser</b> to &quot;use&quot; HTML as XML or not well-formed XML data.</p>
<p>The differences between an normal XML parser and <i>XML::Smart::HTMLParser</i> are:</p>

<pre>  - Accept values without quotes:
    &lt;foo bar=x&gt;
    
  - Accept any data in the values, including &lt;&gt; and &amp;:
    &lt;root&gt;&lt;echo sample=&quot;echo \&quot;Hello!\&quot;&gt;out.txt&quot;&gt;&lt;/root&gt;
    
  - Accpet URI values without quotes:
    &lt;link url=http://www.foo.com/dir/file?query?q=v&amp;x=y target=#_blank&gt;
  
  - Don't need to close the tags adding the '/' before '&gt;':
    &lt;root&gt;&lt;foo bar=&quot;1&quot;&gt;&lt;/root&gt;
    
    ** Note that the parse will try hard to detect the nodes, and where
       auto-close or not.
  
  - Don't need to have only one root:
    &lt;foo&gt;data&lt;/foo&gt;&lt;bar&gt;data&lt;/bar&gt;
</pre>
<p>So, <i>XML::Smart::HTMLParser</i> is a willd way to load markuped data (like HTML), or if you don't want to care with quotes, end tags, etc... when writing by hand your XML data. So, you can write by hand a bad XML file, load it with <i>XML::Smart::HTMLParser</i>, and <b>rewrite well</b> saving it again! ;-P</p>
<p>** Note that &lt;SCRIPT&gt; tags will only parse right if the content is inside comments &lt;!--...--&gt;, since they can have tags:</p>

<pre>  &lt;SCRIPT LANGUAGE=&quot;JavaScript&quot;&gt;&lt;!--
  document.writeln(&quot;some &lt;tag&gt; in the string&quot;);
  --&gt;&lt;/SCRIPT&gt;
</pre> <h2>ENTITIES</h2>
<p>Entities (ENTITY) are handled by the parser. So, if you use XML::Parser it will do all the job fine. But If you use <i>XML::Smart::Parser</i> or <i>XML::Smart::HMLParser</i>, only the basic entities (defaults) will be parsed:</p>

<pre>  &amp;lt;   =&gt; The less than sign (&lt;).
  &amp;gt;   =&gt; The greater than sign (&gt;).
  &amp;amp;  =&gt; The ampersand (&amp;).
  &amp;apos; =&gt; The single quote or apostrophe (').
  &amp;quot; =&gt; The double quote (&quot;).
  
  &amp;#ddd;  =&gt; An ASCII character or an Unicode character (&gt;255). Where ddd is a decimal.
  &amp;#xHHH; =&gt; An Unicode character. Where HHH is in hexadecimal.
</pre>
<p><b>When creating XML data</b>, already existent Entities won't be changed, and the characters '&lt;', '&amp;' and '&gt;' will be converted to the appropriated entity.</p>
<p>** Note that if a content have a &lt;tag&gt;, the characters '&lt;' and '&gt;' won't be converted to entities, and this content will be inside a CDATA block.</p> <h2>WHY AND HOW IT WORKS</h2>
<p>Every one that have tried to use Perl HASH and ARRAY to access XML data, like in XML::Simple, have some problems to add new nodes, or to access the node when the user doesn't know if it's inside an ARRAY, a HASH or a HASH key. <i>XML::Smart</i> create around it a very dynamic way to access the data, since at the same time any node/point in the tree can be a HASH and an ARRAY. You also have other extra resources, like a search for nodes by attribute:</p>

<pre>  my $server = $XML-&gt;{server}('type','eq','suse') ; ## This syntax is not wrong! ;-)
  ## Instead of:
  my $server = $XML-&gt;{server}[1] ;
  
  __DATA__
  &lt;hosts&gt;
    &lt;server os=&quot;linux&quot; type=&quot;redhat&quot; version=&quot;8.0&quot;&gt;
    &lt;server os=&quot;linux&quot; type=&quot;suse&quot; version=&quot;7.0&quot;&gt;
  &lt;/hosts&gt;
</pre>
<p>The idea for this module, came from the problem that exists to access a complex struture in XML. You just need to know how is this structure, something that is generally made looking the XML file (what is wrong). But at the same time is hard to always check (by code) the struture, before access it. XML is a good and easy format to declare your data, but to extrac it in a tree way, at least in my opinion, isn't easy. To fix that, came to my mind a way to access the data with some query language, like SQL. The first idea was to access using something like:</p>

<pre>  XML.foo.bar.baz{arg1}
  X = XML.foo.bar*
  X.baz{arg1}
  
  XML.hosts.server[0]{argx}
</pre>
<p>And saw that this is very similar to Hashes and Arrays in Perl:</p>

<pre>  $XML-&gt;{foo}{bar}{baz}{arg1} ;
  
  $X = $XML-&gt;{foo}{bar} ;
  $X-&gt;{baz}{arg1} ;
  
  $XML-&gt;{hosts}{server}[0]{argx} ;
</pre>
<p>But the problem of Hash and Array, is not knowing when you have an Array reference or not. For example, in XML::Simple:</p>

<pre>  ## This is very diffenrent
  $XML-&gt;{server}{address} ;
  ## ... of this:
  $XML-&gt;{server}{address}[0] ;
</pre>
<p>So, why don't make both ways work? Because you need to make something crazy!</p>
<p>To create <i>XML::Smart</i>, first I have created the module Object::MultiType. With it you can have an object that works at the same time as a HASH, ARRAY, SCALAR, CODE &amp; GLOB. So you can do things like this with the same object:</p>

<pre>  $obj = Object::MultiType-&gt;new() ;
  
  $obj-&gt;{key} ;
  $obj-&gt;[0] ;
  $obj-&gt;method ;  
  
  @l = @{$obj} ;
  %h = %{$obj} ;
  
  &amp;$obj(args) ;
  
  print $obj &quot;send data\n&quot; ;
</pre>
<p>Seems to be crazy, and can be more if you use <b>tie()</b> inside it, and this is what <i>XML::Smart</i> does.</p>
<p>For <i>XML::Smart</i>, the access in the Hash and Array way paste through <b>tie()</b>. In other words, you have a tied HASH and tied ARRAY inside it. This tied Hash and Array work together, soo <b>you can access a Hash key</b> <b>as the index 0 of an Array, or access an index 0 as the Hash key</b>:</p>

<pre>  %hash = (
  key =&gt; ['a','b','c']
  ) ;
  
  $hash-&gt;{key}    ## return $hash{key}[0]
  $hash-&gt;{key}[0] ## return $hash{key}[0]  
  $hash-&gt;{key}[1] ## return $hash{key}[1]
  
  ## Inverse:
  
  %hash = ( key =&gt; 'a' ) ;
  
  $hash-&gt;{key}    ## return $hash{key}
  $hash-&gt;{key}[0] ## return $hash{key}
  $hash-&gt;{key}[1] ## return undef
</pre>
<p>The best thing of this new resource is to avoid wrong access to the data and warnings when you try to access a Hash having an Array (and the inverse). Thing that generally make the script <b>die()</b>.</p>
<p>Once having an easy access to the data, you can use the same resource to <b>create</b> data! For example:</p>

<pre>  ## Previous data:
  &lt;hosts&gt;
    &lt;server address=&quot;192.168.2.100&quot; os=&quot;linux&quot; type=&quot;conectiva&quot; version=&quot;9.0&quot;/&gt;
  &lt;/hosts&gt;
  
  ## Now you have {address} as a normal key with a string inside:
  $XML-&gt;{hosts}{server}{address}
  
  ## And to add a new address, the key {address} need to be an ARRAY ref!
  ## So, XML::Smart make the convertion: ;-P
  $XML-&gt;{hosts}{server}{address}[1] = '192.168.2.101' ;
  
  ## Adding to a list that you don't know the size:
  push(@{$XML-&gt;{hosts}{server}{address}} , '192.168.2.102') ;
  
  ## The data now:
  &lt;hosts&gt;
    &lt;server os=&quot;linux&quot; type=&quot;conectiva&quot; version=&quot;9.0&quot;/&gt;
      &lt;address&gt;192.168.2.100&lt;/address&gt;
      &lt;address&gt;192.168.2.101&lt;/address&gt;
      &lt;address&gt;192.168.2.102&lt;/address&gt;
    &lt;/server&gt;
  &lt;/hosts&gt;
</pre>
<p>Than after changing your XML tree using the Hash and Array resources you just get the data remade (through the Hash tree inside the object):</p>

<pre>  my $xmldata = $XML-&gt;data ;
</pre>
<p><b>But note that </b><b><i>XML::Smart</i></b><b> always return an object</b>! Even when you get a final key. So this actually returns another object, pointhing (inside it) to the key:</p>

<pre>  $addr = $XML-&gt;{hosts}{server}{address}[0] ;
  
  ## Since $addr is an object you can TRY to access more data:
  $addr-&gt;{foo}{bar} ; ## This doens't make warnings! just return UNDEF.
  ## But you can use it like a normal SCALAR too:
  print &quot;$addr\n&quot; ;
  $addr .= ':80' ; ## After this $addr isn't an object any more, just a SCALAR!
</pre> <h2>TODO</h2>
<pre>  * Finish XPath implementation.
  * DTD - Handle &lt;!DOCTYPE&gt; gracefully.
  * Implement a better way to declare meta tags.
  * Add 0x80, 0x81, 0x8d, 0x8f, 0x90, 0xa0 ( multi byte characters to the list of accepted binary characters )
  * Ensure object copy holds more in state including: -&gt;data( wild =&gt; 1 )
</pre> <h2>SEE ALSO</h2>
<p>XML::Parser, XML::Parser::Lite, XML::XPath, XML.</p>
<p>Object::MultiType - This is the module that make everything possible, and was created specially for <i>XML::Smart</i>. ;-P</p>
<p>** See the test.pl script for examples of use.</p>
<p>XML.com &lt;http://www.xml.com&gt;</p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &quot;&lt;gm at virtuasites.com.br&gt;&quot;</p>
<p>I will appreciate any type of feedback (include your opinions and/or suggestions). ;-P</p>
<p>Enjoy and thanks for who are enjoying this tool and have sent e-mails! ;-P</p> <h2>CURRENT MAINTAINER</h2>
<p>Harish Madabushi, &quot;&lt;harish.tmh at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-xml-smart at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=XML-Smart&gt;. Both the author and the maintainer will be notified, and then you'll automatically be notified of progress on your bug as changes are made.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc XML::Smart
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-Smart&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/XML-Smart&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/XML-Smart&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/XML-Smart/&gt;</p> </li> <li>GitHub CPAN <p>&lt;https://github.com/harishmadabushi/XML-Smart&gt;</p> </li>
</ul> <h2>THANKS</h2>
<p>Thanks to Rusty Allen for the extensive tests of CDATA and BINARY handling of XML::Smart.</p>
<p>Thanks to Ted Haining to point a Perl-5.8.0 bug for tied keys of a HASH.</p>
<p>Thanks to everybody that have sent ideas, patches or pointed bugs.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2003 Graciliano M. P.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
