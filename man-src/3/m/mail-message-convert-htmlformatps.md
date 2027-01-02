---
title: "Mail::Message::Convert::HtmlFormatPS(3)"
name: "mail-message-convert-htmlformatps"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-convert-htmlformatps/"
description: "Mail::Message::Convert::HtmlFormatPS – Convert HTML into PostScript"
---

<p>Mail::Message::Convert::HtmlFormatPS – Convert HTML into PostScript</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Convert::HtmlFormatPS
   is a Mail::Message::Convert
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Message::Convert::HtmlFormatPS;
  my $af = Mail::Message::Convert::HtmlFormatPS-&gt;new;
  my $postscript = $af-&gt;format($body);</code></pre><h2>DESCRIPTION</h2>
<p>Translate an HTML/XHTML message body into a postscript body using HTML::FormatPS.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Convert.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Convert.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>%options which start with capitals are blindly passed to HTML::FormatPS. As of this writing, that package defines BottomMargin, FontFamily, FontScale, HorizontalMargin, Leading, LeftMargin, PageNo, PaperHeight, PaperSize, PaperWidth, RightMargin, TopMargin, and VerticalMargin. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option--Defined in            --Default
  fields  Mail::Message::Convert  &lt;not used&gt;
    </pre> </dd>
</dl> <dl> 
<dt>fields =&gt; $name|$regex|\@names|\@regexes</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Convert.</p> <h3>Converting</h3>
<p>Extends &quot;Converting&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>format</b>($body)</dt> 
<dd>Pass an html or xhtml encoded body, and a plain text body is returned. Characters are translated into Latin1.</dd> 
<dt>$obj-&gt;<b>selectedFields</b>($head)</dt> 
<dd>Inherited, see &quot;Converting&quot; in Mail::Message::Convert</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
