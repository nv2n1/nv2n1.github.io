---
title: "XML::DT(3)"
name: "xml-dt"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dt/"
description: "XML::DT – a package for down translation of XML files"
---

<p>XML::DT – a package for down translation of XML files</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::DT;
 %xml=( 'music'    =&gt; sub{"Music from: $c\n"},
        'lyrics'   =&gt; sub{"Lyrics from: $v{name}\n"},
        'title'    =&gt; sub{ uc($c) },
        '-userdata =&gt; { something =&gt; 'I like' },
        '-default' =&gt; sub{"$q:$c"} );
 print dt($filename,%xml);</code></pre><h2>ABSTRACT</h2>
<p>This module is a XML down processor. It maps tag (element) names to functions to process that element and respective contents.</p> <h2>DESCRIPTION</h2>
<p>This module processes XML files with an approach similar to OMNIMARK. As XML parser it uses XML::LibXML module in an independent way.</p>
<p>You can parse HTML files as if they were XML files. For this, you must supply an extra option to the hash:</p>

<pre> %hander = ( -html =&gt; 1,
             ...
           );
</pre>
<p>You can also ask the parser to recover from XML errors:</p>

<pre> %hander = ( -recover =&gt; 1,
             ...
           );
</pre> <h2>Functions</h2> <h3>dt</h3>
<p>Down translation function &quot;dt&quot; receives a filename and a set of expressions (functions) defining the processing and associated values for each element.</p> <h3>dtstring</h3>
<p>&quot;dtstring&quot; works in a similar way with &quot;dt&quot; but takes input from a string instead of a file.</p> <h3>dturl</h3>
<p>&quot;dturl&quot; works in a similar way with &quot;dt&quot; but takes input from an Internet url instead of a file.</p> <h3>pathdt</h3>
<p>The &quot;pathdt&quot; function is a &quot;dt&quot; function which can handle a subset of XPath on handler keys. Example:</p>

<pre> %handler = (
   &quot;article/title&quot;        =&gt; sub{ toxml(&quot;h1&quot;,{},$c) },
   &quot;section/title&quot;        =&gt; sub{ toxml(&quot;h2&quot;,{},$c) },
   &quot;title&quot;                =&gt; sub{ $c },
   &quot;//image[@type='jpg']&quot; =&gt; sub{ &quot;JPEG: &lt;img src=\&quot;$c\&quot;&gt;&quot; },
   &quot;//image[@type='bmp']&quot; =&gt; sub{ &quot;BMP: sorry, no bitmaps on the web&quot; },
 );
 pathdt($filename, %handler);
</pre>
<p>Here are some examples of valid XPath expressions under XML::DT:</p>

<pre> /aaa
 /aaa/bbb
 //ccc                           - ccc somewhere (same as &quot;ccc&quot;)
 /*/aaa/*
 //*                             - same as &quot;-default&quot;
 /aaa[@id]                       - aaa with an attribute id
 /*[@*]                          - root with an attribute
 /aaa[not(@name)]                - aaa with no attribute &quot;name&quot;
 //bbb[@name='foo']              - ... attribute &quot;name&quot; = &quot;foo&quot;
 /ccc[normalize-space(@name)='bbb']
 //*[name()='bbb']               - complex way of saying &quot;//bbb&quot;
 //*[starts-with(name(),'aa')]   - an element named &quot;aa.*&quot;
 //*[contains(name(),'c')]       - an element       &quot;.*c.*&quot;
 //aaa[string-length(name())=4]                     &quot;....&quot;
 //aaa[string-length(name())&amp;lt;4]                  &quot;.{1,4}&quot;
 //aaa[string-length(name())&amp;gt;5]                  &quot;.{5,}&quot;
</pre>
<p>Note that not all XPath is currently handled by XML::DT. A lot of XPath will never be added to XML::DT because is not in accordance with the down translation model. For more documentation about XPath check the specification at http://www.w3c.org or some tutorials under http://www.zvon.org</p> <h3>pathdtstring</h3>
<p>Like the &quot;dtstring&quot; function but supporting XPath.</p> <h3>pathdturl</h3>
<p>Like the &quot;dturl&quot; function but supporting XPath.</p> <h3>ctxt</h3>
<p>Returns the context element of the currently being processed element. So, if you call ctxt(1) you will get your father element, and so on.</p> <h3>inpath</h3>
<p>&quot;inpath(pattern)&quot; is true if the actual element path matches the provided pattern. This function is meant to be used in the element functions in order to achieve context dependent processing.</p> <h3>inctxt</h3>
<p>&quot;inctxt(pattern)&quot; is true if the actual element father matches the provided pattern.</p> <h3>toxml</h3>
<p>This is the default &quot;-default&quot; function. It can be used to generate XML based on $c $q and %v variables. Example: add a new attribute to element &quot;ele1&quot; without changing it:</p>

<pre>   %handler=( ...
     ele1 =&gt; sub { $v{at1} = &quot;v1&quot;; toxml(); },
   )
</pre>
<p>&quot;toxml&quot; can also be used with 3 arguments: tag, attributes and contents</p>

<pre>   toxml(&quot;a&quot;,{href=&gt; &quot;http://local/f.html&quot;}, &quot;example&quot;)
</pre>
<p>returns:</p>

<pre> &lt;a href='http://local/f.html'&gt;example&lt;/a&gt;
</pre>
<p>Empty tags are written as empty tags. If you want an empty tag with opening and closing tags, then use the &quot;tohtml&quot;.</p> <h3>tohtml</h3>
<p>See &quot;toxml&quot;.</p> <h3>xmltree</h3>
<p>This simple function just makes a HASH reference:</p>

<pre> { -c =&gt; $c, -q =&gt; $q, all_the_other_attributes }
</pre>
<p>The function &quot;toxml&quot; understands this structure and makes XML with it.</p> <h3>mkdtskel</h3>
<p>Used by the mkdtskel script to generate automatically a XML::DT perl script file based on an XML file. Check &quot;mkdtskel&quot; manpage for details.</p> <h3>mkdtskel_fromDTD</h3>
<p>Used by the mkdtskel script to generate automatically a XML::DT perl script file based on an DTD file. Check &quot;mkdtskel&quot; manpage for details.</p> <h3>mkdtdskel</h3>
<p>Used by the mkdtskel script to generate automatically a XML::DT perl script file based on a DTD file. Check &quot;mkdtdskel&quot; manpage for details.</p> <h2>Accessing parents</h2>
<p>With XML::DT you can access an element parent (or grand-parent) attributes, till the root of the XML document.</p>
<p>If you use c&lt;$dtattributes[1]{foo} = 'bar'&gt; on a processing function, you are defining the attribute &quot;foo&quot; for that element parent.</p>
<p>In the same way, you can use $dtattributes[2] to access the grand-parent. $dtattributes[-1] is, as expected, the XML document root element.</p>
<p>There are some shortcuts:</p>
<dl> 
<dt>&quot;father&quot;</dt> 
 
<dt>&quot;gfather&quot;</dt> 
 
<dt>&quot;ggfather&quot;</dt> 
<dd>You can use these functions to access to your &quot;father&quot;, grand-father (&quot;gfather&quot;) or great-grand-father (&quot;ggfather&quot;):  <pre>   father(&quot;x&quot;); # returns value for attribute &quot;x&quot; on father element
   father(&quot;x&quot;, &quot;value&quot;); # sets value for attribute &quot;x&quot; on father
                                 # element
    </pre> <p>You can also use it directly as a reference to @dtattributes:</p>  <pre>   father-&gt;{&quot;x&quot;};           # gets the attribute
   father-&gt;{&quot;x&quot;} = &quot;value&quot;; # sets the attribute
   $attributes = father;            # gets all attributes reference
    </pre> </dd> 
<dt>&quot;root&quot;</dt> 
<dd>You can use it as a function to access to your tree root element.  <pre>   root(&quot;x&quot;);          # gets attribute C&lt;x&gt; on root element
   root(&quot;x&quot;, &quot;value&quot;); # sets value for attribute C&lt;x&gt; on root
    </pre> <p>You can also use it directly as a reference to $dtattributes[-1]:</p>  <pre>   root-&gt;{&quot;x&quot;};           # gets the attribute x
   root-&gt;{&quot;x&quot;} = &quot;value&quot;; # sets the attribute x
   $attributes = root;    # gets all attributes reference
    </pre> </dd>
</dl> <h2>User provided element processing functions</h2>
<p>The user must provide an HASH with a function for each element, that computes element output. Functions can use the element name $q, the element content $c and the attribute values hash %v.</p>
<p>All those global variables are defined in $CALLER::.</p>
<p>Each time an element is find the associated function is called.</p>
<p>Content is calculated by concatenation of element contents strings and interior elements return values.</p> <h3>&quot;-default&quot; function</h3>
<p>When a element has no associated function, the function associated with &quot;-default&quot; called. If no &quot;-default&quot; function is defined the default function returns a XML like string for the element.</p>
<p>When you use &quot;/-type&quot; definitions, you often need do set &quot;-default&quot; function to return just the contents: &quot;sub{$c}&quot;.</p> <h3>&quot;-outputenc&quot; option</h3>
<p>&quot;-outputenc&quot; defines the output encoding (default is Unicode UTF8).</p> <h3>&quot;-inputenc&quot; option</h3>
<p>&quot;-inputenc&quot; forces a input encoding type. Whenever that is possible, define the input encoding in the XML file:</p>

<pre> &lt;?xml version='1.0' encoding='ISO-8859-1'?&gt;
</pre> <h3>&quot;-pcdata&quot; function</h3>
<p>&quot;-pcdata&quot; function is used to define transformation over the contents. Typically this function should look at context (see &quot;inctxt&quot; function)</p>
<p>The default &quot;-pcdata&quot; function is the identity</p> <h3>&quot;-cdata&quot; function</h3>
<p>You can process &quot;&lt;CDATA&quot;&gt; in a way different from pcdata. If you define a &quot;-cdata&quot; method, it will be used. Otherwise, the &quot;-pcdata&quot; method is called.</p> <h3>&quot;-begin&quot; function</h3>
<p>Function to be executed before processing XML file.</p>
<p>Example of use: initialization of side-effect variables</p> <h3>&quot;-end&quot; function</h3>
<p>Function to be executed after processing XML file. I can use $c content value. The value returned by &quot;-end&quot; will be the &quot;dt&quot; return value.</p>
<p>Example of use: post-processing of returned contents</p> <h3>&quot;-recover&quot; option</h3>
<p>If set, the parser will try to recover in XML errors.</p> <h3>&quot;-html&quot; option</h3>
<p>If set, the parser will try to recover in errors. Note that this differs from the previous one in the sense it uses some knowledge of the HTML structure for the recovery.</p> <h3>&quot;-userdata&quot; option</h3>
<p>Use this to pass any information you like to your handlers. The data structure you pass in this option will be available as $u in your code. -- New in 0.62.</p> <h2>Elements with values other than strings (&quot;-type&quot;)</h2>
<p>By default all elements return strings, and contents ($c) is the concatenation of the strings returned by the sub-elements.</p>
<p>In some situations the XML text contains values that are better processed as a structured type.</p>
<p>The following types (functors) are available:</p>
<dl> 
<dt>THE_CHILD</dt> 
<dd>Return the result of processing the only child of the element.</dd> 
<dt>LAST_CHILD</dt> 
<dd>Returns the result of processing the last child of the element.</dd> 
<dt>STR</dt> 
<dd>concatenates all the sub-elements returned values (DEFAULT) all the sub-element should return strings to be concatenated;</dd> 
<dt>SEQ</dt> 
<dd>makes an ARRAY with all the sub elements contents; attributes are ignored (they should be processed in the sub-element). (returns a ref) If you have different types of sub-elements, you should use SEQH</dd> 
<dt>SEQH</dt> 
<dd>makes an ARRAY of HASH with all the sub elements (returns a ref); for each sub-element:  <pre> -q  =&gt; element name
 -c  =&gt; contents
 at1 =&gt; at value1    for each attribute
    </pre> </dd> 
<dt>MAP</dt> 
<dd>makes an HASH with the sub elements; keys are the sub-element names, values are their contents. Attributes are ignored. (they should be processed in the sub-element) (returns a ref)</dd> 
<dt>MULTIMAP</dt> 
<dd>makes an HASH of ARRAY; keys are the sub-element names; values are lists of contents; attributes are ignored (they should be processed in the sub-element); (returns a ref)</dd> 
<dt>MMAPON(element-list)</dt> 
<dd>makes an HASH with the sub-elements; keys are the sub-element names, values are their contents; attributes are ignored (they should be processed in the sub-element); for all the elements contained in the element-list, it is created an ARRAY with their contents. (returns a ref)</dd> 
<dt>XML</dt> 
<dd>return a reference to an HASH with:  <pre> -q  =&gt; element name
 -c  =&gt; contents
 at1 =&gt; at value1    for each attribute
    </pre> </dd> 
<dt>ZERO</dt> 
<dd>don't process the sub-elements; return &quot;&quot;</dd>
</dl>
<p>When you use &quot;/-type&quot; definitions, you often need do set &quot;-default&quot; function returning just the contents &quot;sub{$id}&quot;.</p> <h3>An example:</h3>
<pre> use XML::DT;
 %handler = ( contacts =&gt; sub{ [ split(&quot;;&quot;,$c)] },
              -default =&gt; sub{$c},
              -type    =&gt; { institution =&gt; 'MAP',
                            degrees     =&gt;  MMAPON('name')
                            tels        =&gt; 'SEQ' }
            );
 $a = dt (&quot;f.xml&quot;, %handler);
</pre>
<p>with the following f.xml</p>

<pre> &lt;degrees&gt;
    &lt;institution&gt;
       &lt;id&gt;U.M.&lt;/id&gt;
       &lt;name&gt;University of Minho&lt;/name&gt;
       &lt;tels&gt;
          &lt;item&gt;1111&lt;/item&gt;
          &lt;item&gt;1112&lt;/item&gt;
          &lt;item&gt;1113&lt;/item&gt;
       &lt;/tels&gt;
       &lt;where&gt;Portugal&lt;/where&gt;
       &lt;contacts&gt;J.Joao; J.Rocha; J.Ramalho&lt;/contacts&gt;
    &lt;/institution&gt;
    &lt;name&gt;Computer science&lt;/name&gt;
    &lt;name&gt;Informatica &lt;/name&gt;
    &lt;name&gt; history &lt;/name&gt;
 &lt;/degrees&gt;
</pre>
<p>would make $a</p>

<pre> { 'name' =&gt; [ 'Computer science',
               'Informatica ',
               ' history ' ],
   'institution' =&gt; { 'tels' =&gt; [ 1111, 1112, 1113 ],
                      'name' =&gt; 'University of Minho',
                      'where' =&gt; 'Portugal',
                      'id' =&gt; 'U.M.',
                      'contacts' =&gt; [ 'J.Joao',
                               ' J.Rocha',
                               ' J.Ramalho' ] } };
</pre> <h2>DT Skeleton generation</h2>
<p>It is possible to build an initial processor program based on an example</p>
<p>To do this use the function &quot;mkdtskel(filename)&quot;.</p>
<p>Example:</p>

<pre> perl -MXML::DT -e 'mkdtskel &quot;f.xml&quot;' &gt; f.pl
</pre> <h2>DTD skeleton generation</h2>
<p>It makes a naive DTD based on an example(s).</p>
<p>To do this use the function &quot;mkdtdskel(filename*)&quot;.</p>
<p>Example:</p>

<pre> perl -MXML::DT -e 'mkdtdskel &quot;f.xml&quot;' &gt; f.dtd
</pre> <h2>SEE ALSO</h2>
<p><b>mkdtskel</b>(1) and <b>mkdtdskel</b>(1)</p> <h2>AUTHORS</h2>
<p>Home for XML::DT;</p>
<p>http://natura.di.uminho.pt/~jj/perl/XML/</p>
<p>Jose Joao Almeida, &lt;jj@di.uminho.pt&gt;</p>
<p>Alberto Manuel Simões, &lt;albie@alfarrabio.di.uminho.pt&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Michel Rodriguez &lt;mrodrigu@ieee.org&gt;</p>
<p>José Carlos Ramalho &lt;jcr@di.uminho.pt&gt;</p>
<p>Mark A. Hillebrand</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2012 Project Natura.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
