---
title: "Mail::Message::Body::Delayed(3)"
name: "mail-message-body-delayed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-body-delayed/"
description: "Mail::Message::Body::Delayed – body of a Mail::Message but not read yet."
---

<p>Mail::Message::Body::Delayed – body of a Mail::Message but not read yet.</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Body::Delayed realizes a Mail::Message::Body
 Mail::Message::Body::Delayed
   is a Mail::Reporter
 Mail::Message::Body::Delayed
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  See Mail::Message::Body</code></pre><h2>DESCRIPTION</h2>
<p>Message bodies of this type will be replaced by another type the moment you access the content. In this documentation you will find the description of how a message body gets delay loaded.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Returns the body as string --which will trigger completion-- unless called to produce a string for &quot;Carp&quot;. The latter to avoid deep recursions. <p>» example: stringification of delayed body</p>  <pre>  print $msg-&gt;body;   # implicit by print
  my $body = $msg-&gt;body;
  my $x    = &quot;$body&quot;; # explicit by interpolation
    </pre> </dd> 
<dt>overload: <b>@{}</b> access as ARRAY</dt> 
<dd>When a body object is used as being an array reference, the lines of the body are returned. This is the same as using the &quot;lines&quot; method.</dd> 
<dt>overload: <b>bool</b> existence</dt> 
<dd>Always returns a &quot;true&quot; value, which is needed to have overloaded objects to be used as in if($body). Otherwise, &quot;if(defined $body)&quot; would be needed to avoid a runtime error.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option --Default
  message  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>message =&gt; MESSAGE</dt> 
<dd>The MESSAGE object which contains this delayed body.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p> <h3>Error handling</h3>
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
</dl> <h3>The body</h3>
<dl> 
<dt>$obj-&gt;<b>message</b>()</dt> 

</dl> <h3>About to the payload</h3>
<dl> 
<dt>$obj-&gt;<b>guessSize</b>()</dt> 
 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
 
<dt>$obj-&gt;<b>modified</b>()</dt> 
 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 

</dl> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>fileLocation</b>( [$begin, $end] )</dt> 
 
<dt>$obj-&gt;<b>load</b>()</dt> 
<dd>Returns the loaded version of this body.</dd> 
<dt>$obj-&gt;<b>moveLocation</b>($distance)</dt> 
 
<dt>$obj-&gt;<b>read</b>($parser, $head, $bodytype)</dt> 

</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: a message must be specified to a delayed body.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
