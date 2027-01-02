---
title: "Biblio::Citation::Parser::Jiao(3)"
name: "biblio-citation-parser-jiao"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-citation-parser-jiao/"
description: "Biblio::Citation::Parser::Jiao – citation parsing using Zhuoan Jiao's parsing module."
---

<p>Biblio::Citation::Parser::Jiao – citation parsing using Zhuoan Jiao's parsing module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Biblio::Citation::Parser::Jiao;
  # Parse a simple reference
  $parser = new Biblio::Citation::Parser::Jiao;
  $metadata = $parser-&gt;parse("M. Jewell (2002) Citation Parsing for Beginners. Journal of Madeup References 4(3).");
  print "The title of this article is ".$metadata-&gt;{atitle}."\n";</code></pre><h2>DESCRIPTION</h2>
<p>Biblio::Citation::Parser::Jiao uses a reference parsing module written by Zhuoan Jiao (zj@ecs.soton.ac.uk). This is a good module to use if titles are not required (if they are in double-quotes they will be picked up, however).</p>
<p>For more information see: http://arabica.ecs.soton.ac.uk/code/doc/ref/Parser/about_Citation_module.html</p>
<p>The module has been repackaged to comply with the ParaCite metadata style and uses the Citation parser interface to preserve interoperability with the other modules.</p> <h2>METHODS</h2>
<dl> 
<dt>$parser = Biblio::Citation::Parser::Jiao-&gt;<b>new()</b></dt> 
<dd>The <b>new()</b> method creates a new parser.</dd> 
<dt>$metadata = $parser-&gt;parse($reference, [$notrim]);</dt> 
<dd>This method provides a wrapper to the functions within the Jiao module that carry out the parsing. Simply pass a reference string, and a metadata hash is returned. Note that this is trimmed to comply to OpenURL standards (thus removing some information that you may wish to keep). To prevent this from occurring, ensure that $notrim is non-zero.</dd>
</dl> <h2>AUTHOR</h2>
<p>Original Author: Zhuoan Jiao &lt;zj@ecs.soton.ac.uk&gt;</p>
<p>Ported to Biblio interface by: Mike Jewell &lt;moj@ecs.soton.ac.uk&gt;</p>
