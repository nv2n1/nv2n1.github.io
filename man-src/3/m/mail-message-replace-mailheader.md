---
title: "Mail::Message::Replace::MailHeader(3)"
name: "mail-message-replace-mailheader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-replace-mailheader/"
description: "Mail::Message::Replace::MailHeader – fake Mail::Header"
---

<p>Mail::Message::Replace::MailHeader – fake Mail::Header</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Replace::MailHeader
   is a Mail::Message::Head::Complete
   is a Mail::Message::Head
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # change
  use Mail::Internet;
  use Mail::Header;
  # into
  use Mail::Message::Replace::MailInternet;
  # in existing code, and the code should still work, but
  # with the Mail::Message features.</code></pre><h2>DESCRIPTION</h2>
<p>This module is a wrapper around a Mail::Message::Head::Complete, which simulates a Mail::Header object. The name-space of that module is hijacked and many methods are added.</p>
<p>Most methods will work without any change, but you should test your software again. Small changes have been made to <b>fold_length()</b>, <b>header_hashref()</b>.</p>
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
<dt>$class-&gt;<b>new</b>( [$arg], %options )</dt> 
<dd>The $arg is an array with header lines. Improves base, see &quot;Constructors&quot; in Mail::Message::Head  <pre> -Option    --Defined in         --Default
  FoldLength                       79
  MailFrom                         'KEEP'
  Modify                           false
  field_type  Mail::Message::Head  Mail::Message::Field::Fast
  message     Mail::Message::Head  undef
  modified    Mail::Message::Head  false
    </pre> </dd>
</dl> <dl> 
<dt>FoldLength =&gt; $octets</dt> 
 
<dt>MailFrom =&gt; 'IGNORE'|'ERROR'|'COERCE'|'KEEP'</dt> 
<dd>How to handle the &quot;From &quot; lines. See <b>mail_from()</b>.</dd> 
<dt>Modify =&gt; BOOLEAN</dt> 
<dd>Reformat all header lines when they come in: change the folding.</dd> 
<dt>field_type =&gt; CLASS</dt> 
 
<dt>message =&gt; $message</dt> 
 
<dt>modified =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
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
<dt>$obj-&gt;<b>add</b>( $line, [$index] )</dt> 
<dd>Add a header line, which simply calls Mail::Message::Head::add() on the header for the specified $line. The $index is ignored, the unfolded body of the field is returned. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>addListGroup</b>($object)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>addResentGroup</b>($resent_group|$data)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>addSpamGroup</b>($object)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>count</b>($name)</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>delete</b>( $tag, [$index] )</dt> 
<dd>Delete the fields with the specified $tag. The deleted fields are returned. If no index is given, then all are removed. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>get</b>( $name, [$index] )</dt> 
<dd>Get all the header fields with the specified $name. In scalar context, only the first fitting $name is returned. Even when only one $name is specified, multiple lines may be returned in list context: some fields appear more than once in a header. Improves base, see &quot;Access to the header&quot; in Mail::Message::Head</dd> 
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
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeFieldsExcept</b>( &lt;STRING|Regexp&gt;, ... )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeListGroup</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeResentGroups</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>removeSpamGroups</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::Complete</dd> 
<dt>$obj-&gt;<b>replace</b>( $tag, $line, [$index] )</dt> 
<dd>Replace the field named $tag. from place $index (by default the first) by the $line. When $tag is &quot;undef&quot;, it will be extracted from the $line first. This calls <b>Mail::Message::Head::Complete::reset()</b> on the message's head.</dd> 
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
</dl> <h3>Access to the header</h3> <h3>Simulating Mail::Header</h3>
<dl> 
<dt>$obj-&gt;<b>as_string</b>()</dt> 
<dd>Returns the whole header as one big scalar. Calls <b>Mail::Message::Head::Complete::string()</b>.</dd> 
<dt>$obj-&gt;<b>cleanup</b>()</dt> 
<dd>Cleanup memory usage. Not needed here.</dd> 
<dt>$obj-&gt;<b>combine</b>( $tag, [$with] )</dt> 
<dd>I do not see any valid reason for this command, so did not implement it.</dd> 
<dt>$obj-&gt;<b>dup</b>()</dt> 
<dd>Duplicate the header, which is simply <b>clone()</b>.</dd> 
<dt>$obj-&gt;<b>empty</b>()</dt> 
<dd>Clean-out the whole hash. Better not use this (simply create another header object), although it should work.</dd> 
<dt>$obj-&gt;<b>exists</b>()</dt> 
<dd>Returns whether there are any fields.</dd> 
<dt>$obj-&gt;<b>extract</b>(\@lines)</dt> 
<dd>Extract (and remove) header fields from the array.</dd> 
<dt>$obj-&gt;<b>fold</b>( [$length] )</dt> 
<dd>Refold all fields in the header, to $length or whatever <b>fold_length()</b> returns.</dd> 
<dt>$obj-&gt;<b>fold_length</b>( [[$tag], $length] )</dt> 
<dd>Returns the line wrap, optionally after setting it to $length. The old value is returned. The $tag argument is ignored, because it is silly to have different lines fold in different ways. This method cannot be called statically anymore.</dd> 
<dt>$obj-&gt;<b>header</b>( [ARRAY] )</dt> 
<dd>Extract the fields from the &quot;ARRAY&quot;, if specified, and then fold the fields. Returned is an array with all fields, produced via <b>orderedFields()</b>.</dd> 
<dt>$obj-&gt;<b>header_hashref</b>(HASH)</dt> 
<dd>If you are using this method, you must be stupid... anyway: I do not want to support it for now: use <b>add()</b> and friends.</dd> 
<dt>$obj-&gt;<b>mail_from</b>( ['IGNORE'|'ERROR'|'COERCE'|'KEEP'] )</dt> 
<dd>What to do when a header line in the form `From ' is encountered. Valid values are &quot;IGNORE&quot; - ignore and discard the header, &quot;ERROR&quot; - invoke an error (die), &quot;COERCE&quot; - rename them as Mail-From and &quot;KEEP&quot; - keep them.</dd> 
<dt>$obj-&gt;<b>modify</b>( [BOOLEAN] )</dt> 
<dd>Refold the headers when they are added.</dd> 
<dt>$obj-&gt;<b>read</b>($file)</dt> 
<dd>Read the header from the $file. Improves base, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>tags</b>()</dt> 
<dd>Returns all the names of fields, implemented by <b>Mail::Message::Head::Complete::names()</b>.</dd> 
<dt>$obj-&gt;<b>unfold</b>( [$tag] )</dt> 
<dd>Remove the folding for all instances of $tag, or all fields at once.</dd>
</dl> <h3>The nasty bits</h3>
<dl> 
<dt>$any-&gt;<b>isa</b>($class)</dt> 
<dd>Of course, the isa() class inheritance check should not see our nasty trick.</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Head::Complete.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: bad Mail-From choice: '$pick'.</dt> 
<dd>Cast by mail_from()</dd> 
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
