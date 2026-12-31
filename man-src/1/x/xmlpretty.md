---

title: "xmlpretty(1)"
name: "xmlpretty"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlpretty/"
description: "xmlpretty – XML pretty printer"
---

<p>xmlpretty – XML pretty printer</p> <h2>SYNOPSIS</h2>
<pre><code>  xmlpretty [--options] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlpretty</b> is the commandline interface to XML::Handler::YAWriter, acting as a tool to add and remove pretty printing to XML files.</p>
<p><b>xmlpretty</b> has several methods to add human readablitiy.</p>
<p>If you want to add readablity without adding so-called <i>ignorable</i> <i>whitespace</i>, use it in the following way :</p>

<pre>  $ xmlpretty --AddHiddenNewline \
              --AddHiddenAttrTab \
          --CatchEmptyElement \
          uglyfile.xml &gt; prettyfile.xml
</pre>
<p>If you do <b>not</b> want to process the file further, but only want it human readable, add visible whitespace to the file as follows :</p>

<pre>  $ xmlpretty --PrettyWhiteNewline \
              --PrettyWhiteIndent \
          --CatchEmptyElement \
          uglyfile.xml &gt; prettyfile.xml
</pre>
<p>You may use YAWriter to clean whitespace from XML documents. This may work in 99% of the cases where you want to get rid of ignorable whitespace caused by the various forms of pretty printing.</p>

<pre>  $ xmlpretty --NoWhiteSpace \
              --NoComments \
              --AddHiddenNewline \
          --AddHiddenAttrTab \
          --CatchEmptyElement \
          prettyfile.xml &gt; cleanfile.xml
</pre> <h3>Options</h3>
<p>Options are given in a gnu like --option idiom.</p>
<dl> 
<dt>AddHiddenNewline boolean</dt> 
<dd>Add hidden newline before &quot;&gt;&quot;</dd> 
<dt>AddHiddenAttrTab boolean</dt> 
<dd>Add hidden tabulation for attributes</dd> 
<dt>CatchEmptyElement boolean</dt> 
<dd>Catch empty Elements, apply &quot;/&gt;&quot; compression</dd> 
<dt>CatchWhiteSpace boolean</dt> 
<dd>Catch whitespace with comments</dd> 
<dt>IsSGML boolean</dt> 
<dd>This option will cause start_document, processing_instruction and doctype_decl to appear as SGML. The SGML is still well-formed of course, if your SAX events are well-formed.</dd> 
<dt>NoComments boolean</dt> 
<dd>Supress Comments</dd> 
<dt>NoDTD boolean</dt> 
<dd>Supress DTD</dd> 
<dt>NoPI boolean</dt> 
<dd>Supress Processing Instructions</dd> 
<dt>NoProlog boolean</dt> 
<dd>Supress &lt;?xml ... ?&gt; Prolog</dd> 
<dt>NoWhiteSpace boolean</dt> 
<dd>Supress WhiteSpace to clean documents from prior pretty printing.</dd> 
<dt>PrettyWhiteIndent boolean</dt> 
<dd>Add visible indent before any eventstring</dd> 
<dt>PrettyWhiteNewline boolean</dt> 
<dd>Add visible newlines before any eventstring</dd> 
<dt>SAX1 boolean (not yet implemented)</dt> 
<dd>Output only SAX1 compilant eventstrings</dd>
</dl> <h3>Bugs:</h3>
<p>Automatic recoding between 8bit and 16bit does not yet work correctly !</p>
<p>I have Perl-5.6 at home and here I can specify &quot;use utf8;&quot; in the right places to make recoding work. But I dislike saying &quot;use 5.00555;&quot; because many systems run 5.00503.</p> <h2>AUTHOR</h2>
<p>Michael Koehne, Kraehe@Copyleft.De</p> <h2>Thanks</h2>
<p>&quot;Derksen, Eduard (Enno), CSCIO&quot; &lt;enno@att.com&gt; helped me with the Escape hash and gave quite a lot of useful comments.</p> <h2>SEE ALSO</h2>
<p>perl and XML::Parser::PerlSAX</p>
