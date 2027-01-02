---
title: "Mail::Message::Head::Subset(3)"
name: "mail-message-head-subset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-subset/"
description: "Mail::Message::Head::Subset – subset of header information of a message"
---

<p>Mail::Message::Head::Subset – subset of header information of a message</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::Subset realizes a Mail::Message::Head::Complete
 Mail::Message::Head::Subset
   is a Mail::Message::Head
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $subset = Mail::Message::Head::Subset-&gt;new(...)
  $subset-&gt;isa('Mail::Message::Head')  # true
  $subset-&gt;guessBodySize               # integer or undef
  $subset-&gt;isDelayed                   # true</code></pre><h2>DESCRIPTION</h2>
<p>Some types of folders contain an index file which lists a few lines of information per messages. Especially when it is costly to read header lines, the index speeds-up access considerably. For instance, the subjects of all messages are often wanted, but waiting for a thousand messages of the folder to be read may imply a thousand network reads (IMAP) or file openings (MH)</p>
<p>When you access header fields which are not in the header subset, the whole header has to be parsed (which may consume considerable time, depending on the type of folder).</p>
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
<dt>$obj-&gt;<b>count</b>($name)</dt> 
<dd>Count the number of fields with this $name. If the $name cannot be found, the full header get loaded. In case we find any $name field, it is decided we know all of them, and loading is not needed.</dd> 
<dt>$obj-&gt;<b>get</b>( $name, [$index] )</dt> 
<dd>Get the data which is related to the field with the $name. The case of the characters in $name does not matter. When a $name is used which is not known yet, realization will take place. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>study</b>( $name, [$index] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head</dd>
</dl> <h3>About the body</h3>
<p>Extends &quot;About the body&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>guessBodySize</b>()</dt> 
<dd>The body size is defined in the &quot;Content-Length&quot; field. However, this field may not be known. In that case, a guess is made based on the known &quot;Lines&quot; field. When also that field is not known yet, &quot;undef&quot; is returned. Improves base, see &quot;About the body&quot; in Mail::Message::Head</dd> 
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
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
