---
title: "XML::Smart::FAQ(3)"
name: "xml-smart-faq"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-smart-faq/"
description: "XML::Smart::FAQ – Frequently Asked Questions about XML::Smart."
---

<p>XML::Smart::FAQ – Frequently Asked Questions about XML::Smart.</p> <h2>SYNOPSIS</h2>
<pre><code>This is the Frequently Asked Questions list for XML::Smart.</code></pre><h2>QUESTIONS</h2>
<p><b>For new questions send an e-mail to the author, but please, read first all the F.A.Q.</b></p> <h3>Do I need to install XML::Parser to can use XML::Smart?</h3>
<p>No! XML::Smart already comes with 2 independent parsers, XML::Smart::Parser and XML::Smart::HTMLParser.</p>
<p>If XML::Parser is found XML::Smart will use it by default, and the 2nd options will be XML::Smart::Parser.</p>
<p>Note that for complex parsing XML::Parser is recommended, but XML::Smart::Parser will work fine too.</p> <h3>What is the best version of XML::Smart to install?</h3>
<p>Is always the last! Always take a look for new versions before aks for help on XML::Smart.</p>
<p>Note that internally XML::Smart is complex, since the main idea of it is to remove the complexity from the hand of the programmer. Actually the idea is to enable the Perl programmer to use and create XML data without really know the XML format.</p> <h3>Where can I learn about XML?</h3>
<p>http://www.xml.com</p> <h3>How to apply a DTD to a XML::Smart object tree?</h3>
<p>Take a look in the method <i></i><b><i>apply_dtd()</i></b><i></i>. Example of use:</p>

<pre>  $xml-&gt;apply_dtd(q`
  &lt;!DOCTYPE cds [
  &lt;!ELEMENT cds (album+)&gt;
  &lt;!ATTLIST cds
            creator  CDATA
            date     CDATA #REQUIRED
  &gt;
  &lt;!ELEMENT album (artist , tracks+)&gt;
  &lt;!ELEMENT artist (#PCDATA)&gt;
  &lt;!ELEMENT tracks (#PCDATA)&gt;
  ]&gt;
  `);
</pre>
<p>This will format automatically elements, attributes, etc...</p> <h3>How XML::Smart works?</h3>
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
</pre> <h3>When I generate the XML data new lines (\n) are added to the content!</h3>
<p>You should use the options for the method <b>data()</b> and <b>save()</b> to not add identation to the generated data:</p>

<pre>  $XML-&gt;data( noident =&gt; 1 ) ;
  ## or better:
  $XML-&gt;data( nospace =&gt; 1 ) ;
</pre> <h3>Your question is not here?</h3>
<p>Just send me an e-mail. ;-P</p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt;</p>
<p>I will appreciate any type of feedback (include your opinions and/or suggestions). ;-P</p>
<p>Enjoy and thanks for who are enjoying this tool and have sent e-mails! ;-P</p> <h2>ePod</h2>
<p>This document was written in ePod (easy-POD), than converted to POD, and from here you know the way.</p>
