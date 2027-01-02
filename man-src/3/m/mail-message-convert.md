---
title: "Mail::Message::Convert(3)"
name: "mail-message-convert"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-convert/"
description: "Mail::Message::Convert – conversions between message types"
---

<p>Mail::Message::Convert – conversions between message types</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Convert
   is a Mail::Reporter
 Mail::Message::Convert is extended by
   Mail::Message::Convert::EmailSimple
   Mail::Message::Convert::Html
   Mail::Message::Convert::HtmlFormatPS
   Mail::Message::Convert::HtmlFormatText
   Mail::Message::Convert::MailInternet
   Mail::Message::Convert::MimeEntity
   Mail::Message::Convert::TextAutoformat
</pre> <h2>SYNOPSIS</h2>
<pre><code>Available methods are very converter-specific.</code></pre><h2>DESCRIPTION</h2>
<p>This class is the base for various message (and message parts) converters.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h3>Converters between message objects</h3>
<p>Internally, the <b>Mail::Message::coerce()</b> is called when foreign objects are used where message objects are expected. That method will automatically create the converting objects, and re-use them.</p>
<ul> <li>Mail::Message::Convert::MailInternet <p>Converts the simple Mail::Internet messages into Mail::Message objects.</p> </li> <li>Mail::Message::Convert::MimeEntity <p>Converts the more complicated MIME::Entity messages into Mail::Message objects.</p> </li> <li>Mail::Message::Convert::EmailSimple <p>Converts Email::Simple messages into Mail::Message objects.</p> </li>
</ul> <h3>Other converters</h3>
<ul> <li>Mail::Message::Convert::Html <p>Plays tricks with HTML/XMHTML without help of external modules.</p> </li> <li>Mail::Message::Convert::HtmlFormatText <p>Converts HTML body objects to plain text objects using the HTML::FormatText module.</p> </li> <li>Mail::Message::Convert::HtmlFormatPS <p>Converts HTML body objects to Postscript objects using the HTML::FormatPS module.</p> </li> <li>Mail::Message::Convert::TextAutoformat <p>Converts a text message into text using Text::Autoformat.</p> </li>
</ul> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option--Default
  fields  &lt;see description&gt;
    </pre> </dd>
</dl> <dl> 
<dt>fields =&gt; $name|$regex|\@names|\@regexes</dt> 
<dd>Select the fields of a header which are to be handled. Other fields will not be used. The value of this option is passed to <b>Mail::Message::Head::Complete::grepNames()</b> whenever converters feel a need for header line selection. By default, the &quot;To&quot;, &quot;From&quot;, &quot;Cc&quot;, &quot;Bcc&quot;, &quot;Date&quot;, &quot;Subject&quot;, and their &quot;Resent-&quot; counterparts will be selected. Specify an empty list to get all fields.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p> <h3>Converting</h3>
<dl> 
<dt>$obj-&gt;<b>selectedFields</b>($head)</dt> 
<dd>Returns a list of fields to be included in the format. The list is an ordered selection of the fields in the actual header, and filtered through the information as specified with new(fields).</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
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
