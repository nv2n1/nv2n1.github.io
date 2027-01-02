---
title: "XML::Smart::Tutorial(3)"
name: "xml-smart-tutorial"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-smart-tutorial/"
description: "XML::Smart::Tutorial – Tutorial and examples for XML::Smart."
---

<p>XML::Smart::Tutorial – Tutorial and examples for XML::Smart.</p> <h2>SYNOPSIS</h2>
<pre><code>This document is a tutorial for XML::Smart and shows some examples of usual things.</code></pre><h2>Working with contents:</h2>
<p>In <i>XML::Smart</i> the key <i>CONTENT</i> is reserved and shouldn't be used directly, since <i>XML::Smart</i> will deal with the convertion of arguments to node contents, including multiple node contents autimatically.</p> <h3>What happens when you set a value:</h3>
<pre>  $xml-&gt;{root}{foo} = 'simple value' ;
</pre>
<p>Here foo will be a normal argument/attribute value, and will generate this XML data:</p>

<pre>  &lt;root foo=&quot;simple value&quot;/&gt;
</pre>
<p>But if you insert some tag or lines in the values by default <i>XML::Smart</i> will convert it to a node content:</p>

<pre>  $xml-&gt;{root}{foo} = &quot;line0\nlien1\nline2\n&quot; ;
</pre>
<p>And will generate that XML data:</p>

<pre>  &lt;root&gt;
  &lt;foo&gt;line0
  lien1
  line2
  &lt;/foo&gt;
  &lt;/root&gt;
</pre>
<p>But what you can do if you want to force some type, let's say, have a node content with a simple value:</p>

<pre>  $xml-&gt;{root}{foo} = 'simple value' ;
  $xml-&gt;{root}{foo}-&gt;set_node(1) ;
</pre>
<p>And will generate that XML data:</p>

<pre>  &lt;root&gt;
    &lt;foo&gt;simple value&lt;/foo&gt;
  &lt;/root&gt;
</pre> <h3>Multiple contents:</h3>
<p>When you have interpolated content/data you need to work in a different. Let's say that you load this XML data:</p>

<pre>  &lt;root&gt;
  content0
  &lt;tag1 arg=&quot;1&quot;/&gt;
  content1
  &lt;/root&gt;
</pre>
<p>If you access directly the root key as string you will get all the content parts grouped. So, this code:</p>

<pre>  my $xml = new XML::Smart(q`
  &lt;root&gt;
  content0
  &lt;tag1 arg=&quot;1&quot;/&gt;
  content1
  &lt;/root&gt;
  `,'smart') ;
  
  print &quot;#$xml-&gt;{root}#&quot; ;
</pre>
<p>Will print that:</p>

<pre>  #
  content0
  
  content1
  #
</pre>
<p><b>To access each part of the content independently you should use an array that receive the method </b><b><i></i></b><b><i>content()</i></b><b><i></i></b><b>:</b></p>

<pre>  my @content = $xml-&gt;{root}-&gt;content ;
  
  print &quot;#$content[0]#\n&quot; ;
</pre>
<p>And this will print that:</p>

<pre>  #
  content0
  #
</pre>
<p><b>Now to set the multiple content values you should use the method </b><b><i></i></b><b><i>content()</i></b><b><i></i></b><b> with 2 arguments:</b></p>

<pre>  $xml-&gt;{root}-&gt;content(0,'new content') ;
</pre>
<p>And now the XML data produced will be:</p>

<pre>  &lt;root&gt;new content&lt;tag1 arg=&quot;1&quot;/&gt;
  content1
  &lt;/root&gt;
</pre>
<p>If you use the method <i></i><b><i>content()</i></b><i></i> with only one argument it will remove all the multiple contents and will set the new value in the place of the 1st content.</p> <h2>Setting the XML Parser.</h2>
<p>By defaul <i>XML::Smart</i> will use XML::Parser or XML::Smart::Parser (in this order of preference) to load a XML data.</p>
<p>To force or define by your self the parser you can use the 2nd argument option when creating a <i>XML::Smart</i> object:</p>

<pre>  my $xml = new XML::Smart( 'some.xml' , 'XML::Parser' ) ;
  
  ## and
  
  my $xml = new XML::Smart( 'some.xml' , 'XML::Smart::Parser' ) ;
</pre>
<p><i>XML::Smart</i> also has an extra parser, <i>XML::Smart::HTMLParser</i>, that can be used to load HTML as XML, or to load wild XML data:</p>

<pre>  my $xml = new XML::Smart( 'some.xml' , 'XML::Smart::HTMLParser' ) ;
</pre>
<p>Aliases for the parser options:</p>

<pre>  SMART|REGEXP   =&gt; XML::Smart::Parser
  HTML           =&gt; XML::Smart::HTMLParser
</pre>
<p>So, you can use as:</p>

<pre>  my $xml = new XML::Smart( 'some.xml' , 'smart' ) ;
  my $xml = new XML::Smart( 'some.xml' , 'html' ) ;
</pre> <h2>Customizing the Parser.</h2>
<p>You can customize the way that the parser will treat the XML data:</p> <h3>Forcing nodes/tags and arguments/attributes to lowercase or upercase:</h3>
<pre>  ## For lower case:
  my $xml = new XML::Smart( 'some.xml' ,
  lowtag =&gt; 1 ,
  lowarg =&gt; 1 ,
  ) ;
  
  ## For uper case:
  
  my $xml = new XML::Smart( 'some.xml' ,
  upertag =&gt; 1 ,
  uperarg =&gt; 1 ,
  ) ;
</pre> <h3>Loading arguments without values (flags) as a TRUE boolean:</h3>
<p><i>** Note, this option will work only when the XML is parsed by XML::Smart::HTMLParser, since only it accept arguments without values!</i></p>

<pre>  my $xml = new XML::Smart(
  '&lt;root&gt;&lt;foo arg1=&quot;&quot; flag&gt;&lt;/root&gt;' ,
  'XML::Smart::HTMLParser' ,
  arg_single =&gt; 1 ,
  ) ;
</pre>
<p>Here's the tree of the example above:</p>

<pre>  'root' =&gt; {
              'foo' =&gt; {
                         'flag' =&gt; 1,
                         'arg1' =&gt; ''
                       },
            },
</pre> <h3>Customizing the parse events:</h3>
<p><i>XML::Smart</i> can redirect the parsing process to personalized functions:</p>

<pre>  my $xml = XML::Smart-&gt;new( 'some.xml' ,
  on_start =&gt; \&amp;on_start ,
  on_char  =&gt; \&amp;on_char ,
  on_end   =&gt; \&amp;on_end ,
  ) ;
  
  sub on_start {
    my ( $tag , $pointer , $pointer_back ) = @_ ;
    $pointer-&gt;{$tag}{type_user} = 1 if $tag =~ /(?:name|age)/ ;
  }
  sub on_char {
    my ( $tag , $pointer , $pointer_back , $content) = @_ ;
    $$content =~ s/\s+/ /gs ;
  }
  
  sub on_end {
    my ( $tag , $pointer , $pointer_back ) = @_ ;
    $pointer-&gt;{$tag}{type_extra} = 1 if $tag =~ /(?:more|tel|address)/ ;
  }
</pre> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt;</p>
<p>I will appreciate any type of feedback (include your opinions and/or suggestions). ;-P</p>
<p>Enjoy and thanks for who are enjoying this tool and have sent e-mails! ;-P</p> <h2>ePod</h2>
<p>This document was written in ePod (easy-POD), than converted to POD, and from here you know the way.</p>
