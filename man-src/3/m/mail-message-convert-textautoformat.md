---
title: "Mail::Message::Convert::TextAutoformat(3)"
name: "mail-message-convert-textautoformat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-convert-textautoformat/"
description: "Mail::Message::Convert::TextAutoformat – Reformat plain text messages"
---

<p>Mail::Message::Convert::TextAutoformat – Reformat plain text messages</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Convert::TextAutoformat
   is a Mail::Message::Convert
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Message::Convert::TextAutoformat;
  my $af = Mail::Message::Convert::TextAutoformat-&gt;new;
  my $beautified_body = $af-&gt;autoformatBody($body);</code></pre><h2>DESCRIPTION</h2>
<p>Play trics with plain text, for instance bodies with type &quot;text/plain&quot; using Damian Conway's Text::Autoformat.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Convert.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Convert.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option --Defined in            --Default
  fields   Mail::Message::Convert  &lt;see description&gt;
  options                          +{ all =&gt; 1 }
    </pre> </dd>
</dl> <dl> 
<dt>fields =&gt; $name|$regex|\@names|\@regexes</dt> 
 
<dt>options =&gt; \%af</dt> 
<dd>The %af options to pass to Text::Autoformat function autoformat().</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Convert.</p> <h3>Converting</h3>
<p>Extends &quot;Converting&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>autoformatBody</b>($body)</dt> 
<dd>Formats a single message body (a Mail::Message::Body object) into a new body object using Text::Autoformat. <p>The body should have content type &quot;text/plain&quot;, otherwise the output is probably weird.</p> </dd> 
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
