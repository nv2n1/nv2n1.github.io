---
title: "Mail::Box::IMAP4::Head(3)"
name: "mail-box-imap4-head"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-imap4-head/"
description: "Mail::Box::IMAP4::Head – header fields related IMAP interface"
---

<p>Mail::Box::IMAP4::Head – header fields related IMAP interface</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::IMAP4::Head
   is a Mail::Message::Head
   is a Mail::Reporter
</pre>  <h2>DESCRIPTION</h2>
<p>This class implements a pure IMAP4 protocol interface, where as little data is retrieved from the header as possible. This may look nice to you, but is not sufficient for many tasks. For instance, you cannot removed or modify fields this way.</p>
<p>Change Mail::Box::IMAP4::new(cache_head) to &quot;YES&quot; or &quot;DELAY&quot;, to get a message header which is capable of performing all possible games with headers. On the other hand: the other settings are not 100% safe...</p>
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
<dt>$class-&gt;<b>build</b>( [PAIR|$field]-LIST )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head  <pre> -Option      --Defined in         --Default
  cache_fields                       false
  field_type    Mail::Message::Head  Mail::Message::Field::Fast
  message       Mail::Message::Head  undef
  modified      Mail::Message::Head  false
    </pre> </dd>
</dl> <dl> 
<dt>cache_fields =&gt; BOOLEAN</dt> 
<dd>This is only a read-cache on fields, because this kind of header does not allow writing of fields. See Mail::Box::IMAP4::new(cache_head), this value is set to &quot;false&quot; for &quot;NO&quot; and &quot;true&quot; for &quot;PARTIAL&quot;..</dd> 
<dt>field_type =&gt; CLASS</dt> 
 
<dt>message =&gt; $message</dt> 
 
<dt>modified =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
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
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head</dd> 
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
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd>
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
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
