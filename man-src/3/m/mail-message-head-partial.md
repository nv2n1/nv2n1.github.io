---
title: "Mail::Message::Head::Partial(3)"
name: "mail-message-head-partial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-partial/"
description: "Mail::Message::Head::Partial – subset of header information of a message"
---

<p>Mail::Message::Head::Partial – subset of header information of a message</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::Partial
   is a Mail::Message::Head::Complete
   is a Mail::Message::Head
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $partial = $head-&gt;strip;
  $partial-&gt;isa('Mail::Message::Head')  # true
  $partial-&gt;isDelayed                   # false
  $partial-&gt;isPartial                   # true
  $partial-&gt;removeFields( qr/^X-/ );
  $partial-&gt;removeFieldsExcept( qw/To From/ );
  $partial-&gt;removeResentGroups;
  $partial-&gt;removeListGroup;
  $partial-&gt;removeSpamGroups;</code></pre><h2>DESCRIPTION</h2>
<p>Header information consumes a considerable amount of memory. Most of this information is only useful during a short period of time in your program, or sometimes it is not used at all. You then can decide to remove most of the header information. However, be warned that it will be lost permanently: the header (and therefore the message) gets mutulated!</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Head::Complete.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Head::Complete.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringifaction</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Head</dd> 
<dt>overload: <b>bool</b> true/false</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Head</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Head::Complete.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Head::Complete.</p>
<dl> 
<dt>$class-&gt;<b>build</b>( [PAIR|$field], ... )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>clone</b>( [@names|ARRAY|Regexps] )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::Complete</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Head::Complete.</p> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message::Head::Complete.</p>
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
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>orderedFields</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>wrap</b>($integer)</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::Complete</dd>
</dl> <h3>Access to the header</h3>
<p>Extends &quot;Access to the header&quot; in Mail::Message::Head::Complete.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>( $field | $line | &lt;$name, $body, [$attrs]&gt; )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>addListGroup</b>($object)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>addResentGroup</b>($resent_group|$data)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>addSpamGroup</b>($object)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>cleanupOrderedFields</b>()</dt> 
<dd>The header maintains a list of fields which are ordered in sequence of definition. It is required to maintain the header order to keep the related fields of resent groups together. The fields are also included in a hash, sorted on their name for fast access. <p>The references to field objects in the hash are real, those in the ordered list are weak. So when field objects are removed from the hash, their references in the ordered list are automagically &quot;undef&quot;'d.</p> <p>When many fields are removed, for instance with <b>removeFields()</b> or <b>removeFieldsExcept()</b>, then it is useful to remove the list of undefs from the ordered list as well. In those cases, this method is called automatically, however you may have your own reasons to call this method.</p> </dd> 
<dt>$obj-&gt;<b>count</b>($name)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>delete</b>($name)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>get</b>( $name, [$index] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>grepNames</b>( [@names|ARRAY|Regexps] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>listGroup</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>names</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>printSelected</b>($fh, &lt;STRING|Regexp&gt;, ...)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>printUndisclosed</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeContentInfo</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeField</b>($field)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeFields</b>( &lt;STRING|Regexp&gt;, ... )</dt> 
<dd>Remove the fields from the header which are exactly named '&quot;STRING&quot;' (case insensitive) or match the regular expresssion. Do not forget to add the 'i' modifier to the regexp, because fields are case insensitive. <p>See also <b>removeField()</b> which is used to remove one field object from the header. The reverse specification can be made with removeFieldsExcept(). Improves base, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</p> <p>» example:</p>  <pre>  $head-&gt;removeFields('bcc', 'received');
  $head-&gt;removeFields( qr/^content-/i );
    </pre> </dd> 
<dt>$obj-&gt;<b>removeFieldsExcept</b>(STRING|Regexp, ...)</dt> 
<dd>Remove all fields from the header which are not equivalent to one of the specified STRINGs (case-insensitive) and which are not matching one of the REGular EXPressions. Do not forget to add the 'i' modifier to the Regexp, because fields are case insensitive. <p>See also <b>removeField()</b> which is used to remove one field object from the header. The reverse specification can be made with removeFields(). Improves base, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</p> <p>» example:</p>  <pre>  $head-&gt;removeFieldsExcept('subject', qr/^content-/i );
  $head-&gt;removeFieldsExcept( qw/subject to from sender cc/ );
    </pre> </dd> 
<dt>$obj-&gt;<b>removeListGroup</b>()</dt> 
<dd>Removes all header lines which are used to administer mailing lists. Which fields that are is explained in Mail::Message::Head::ListGroup. Returned is the number of removed lines. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeResentGroups</b>()</dt> 
<dd>Removes all header lines which are member of a <i>resent group</i>, which are explained in Mail::Message::Head::ResentGroup. Returned is the number of removed lines. <p>For removing single groups (for instance because you want to keep the last), use <b>Mail::Message::Head::FieldGroup::delete()</b>. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</p> </dd> 
<dt>$obj-&gt;<b>removeSpamGroups</b>()</dt> 
<dd>Removes all header lines which were produced by spam detection and spam-fighting software. Which fields that are is explained in Mail::Message::Head::SpamGroup. Returned is the number of removed lines. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>resentGroups</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>reset</b>($name, @fields)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>set</b>( $field | $line | &lt;$name, $body, [$attrs]&gt; )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>spamDetected</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>spamGroups</b>( [$names] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>study</b>( $name, [$index] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head</dd>
</dl> <h3>About the body</h3>
<p>Extends &quot;About the body&quot; in Mail::Message::Head::Complete.</p>
<dl> 
<dt>$obj-&gt;<b>guessBodySize</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>guessTimeStamp</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>recvstamp</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>timestamp</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head::Complete</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Head::Complete.</p>
<dl> 
<dt>$obj-&gt;<b>addNoRealize</b>($field)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>addOrderedFields</b>($fields)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>createFromLine</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>createMessageId</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>fileLocation</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>load</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$any-&gt;<b>messageIdPrefix</b>( [$prefix, [$hostname]|CODE] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>moveLocation</b>($distance)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>read</b>($parser)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>setNoRealize</b>($field)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Head::Complete.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Head::Complete.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Head::Complete.</p> <h3>Ordered header fields</h3>
<p>Extends &quot;Ordered header fields&quot; in Mail::Message::Head::Complete.</p> <h3>Head class implementation</h3>
<p>Extends &quot;Head class implementation&quot; in Mail::Message::Head::Complete.</p> <h3>Subsets of header fields</h3>
<p>Extends &quot;Subsets of header fields&quot; in Mail::Message::Head::Complete.</p> <h3>Reducing the header size</h3>
<p>A message header is very large in memory and quite large on disk, and therefore a good candidate for size reduction. One way to reduce the size is by simply eliminating superfluous header fields. Each field requires at least 100 bytes of run-time memory, so this may help!</p>
<p>Before you start playing around with <b>removeFields()</b> and <b>removeFieldsExcept()</b>, you may take a look at two large groups of fields which can be removes as sets: the resent headers and the mailinglist headers.</p>
<p>Resent headers describe the intermediate steps in the transmission process for the messages. After successful delivery, they are rarely useful.</p>
<p>When you are archiving a mailinglist, it is hardly ever useful to store a the list administration lines for each message as well.</p>
<p>» see examples/reduce.pl in distribution</p>

<pre>  foreach my $msg ($folder-&gt;messages)
  {  $msg-&gt;head-&gt;removeResentGroups;
     $msg-&gt;head-&gt;removeResentList;
  }
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: cannot remove field $name from header: not found.</dt> 
<dd>You ask to remove a field which is not known in the header. Using <b>delete()</b>, <b>reset()</b>, or <b>set()</b> to do the job will not result in warnings: those methods check the existence of the field first. Cast by removeField()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: field objects have an implied name ($name)</dt> 
<dd>Cast by build()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
