---
title: "Mail::Message::Head::Delayed(3)"
name: "mail-message-head-delayed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-delayed/"
description: "Mail::Message::Head::Delayed – a not-read header of a Mail::Message"
---

<p>Mail::Message::Head::Delayed – a not-read header of a Mail::Message</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::Delayed realizes a Mail::Message::Head::Complete
 Mail::Message::Head::Delayed
   is a Mail::Message::Head
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $delayed = Mail::Message::Head::Delayed-&gt;new(...)
  $delayed-&gt;isa('Mail::Message::Head')  # true
  $delayed-&gt;guessBodySize               # undef
  $delayed-&gt;isDelayed                   # true</code></pre><h2>DESCRIPTION</h2>
<p>This object is used as place-holder, to be replaced by a Mail::Message::Head when someone accesses the header of a message.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Head.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Head.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringifaction</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Head</dd> 
<dt>overload: <b>bool</b> true/false</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Head</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Head.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$class-&gt;<b>build</b>($fields)</dt> 
<dd>You cannot create a delayed header with fields. Improves base, see &quot;Constructors&quot; in Mail::Message::Head</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Head.</p> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>isEmpty</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>knownNames</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>message</b>( [$message] )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>orderedFields</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd>
</dl> <h3>Access to the header</h3>
<p>Extends &quot;Access to the header&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>get</b>( $name, [$index] )</dt> 
<dd>Get the information about the header line $name. Realization will take place. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>study</b>( $name, [$index] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head</dd>
</dl> <h3>About the body</h3>
<p>Extends &quot;About the body&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>guessBodySize</b>()</dt> 
<dd>On a delayed head, this returns &quot;undef&quot;, because when there is no header there is also no body. <p>For messages in directory or network organized folders, <b>Mail::Message::size()</b> usually will give a figure for the whole message without much cost. Subtract a few hundred bytes for the header, and you will get a good estimate. Improves base, see &quot;About the body&quot; in Mail::Message::Head</p> </dd> 
<dt>$obj-&gt;<b>guessTimeStamp</b>()</dt> 
<dd>Make a guess about when the message was originally posted. On a delayed head, this returns &quot;undef&quot;. For messages in directory or network organized folders, <b>Mail::Message::timestamp()</b> usually will give a figure without much cost.</dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>addNoRealize</b>($field)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>addOrderedFields</b>($fields)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>fileLocation</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>load</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>moveLocation</b>($distance)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>read</b>($parser)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>setNoRealize</b>($field)</dt> 
<dd>Not possible. Improves base, see &quot;Internals&quot; in Mail::Message::Head</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Head.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: attempt to set field on a delayed header.</dt> 
<dd>Cast by setNoRealize()</dd> 
<dt>Error: cannot <b>build()</b> a delayed header.</dt> 
<dd>A delayed message header cannot contain any information, so cannot be build. You can construct complete or subset headers. Cast by build()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
