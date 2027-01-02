---
title: "Mail::Message::Head::FieldGroup(3)"
name: "mail-message-head-fieldgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-fieldgroup/"
description: "Mail::Message::Head::FieldGroup – a sub set of fields in a header"
---

<p>Mail::Message::Head::FieldGroup – a sub set of fields in a header</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::FieldGroup
   is a Mail::Reporter
 Mail::Message::Head::FieldGroup is extended by
   Mail::Message::Head::ListGroup
   Mail::Message::Head::ResentGroup
   Mail::Message::Head::SpamGroup
</pre> <h2>SYNOPSIS</h2>
<pre><code>Never instantiated directly.</code></pre><h2>DESCRIPTION</h2>
<p>Some fields have a combined meaning: a set of fields which represent one intermediate step during the transport of the message (a <i>resent group</i>, implemented in Mail::Message::Head::ResentGroup), fields added by mailing list software (implemented in Mail::Message::Head::ListGroup), or fields added by Spam detection related software (implemented by Mail::Message::Head::SpamGroup). Each set of fields can be extracted or added as group with objects which are based on the implementation in this class.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Make a copy of this object. The collected fieldnames are copied and the list type information. No deep copy is made for the header: this is only copied as reference.</dd> 
<dt>$obj-&gt;<b>from</b>($head|$message)</dt> 
<dd>Create a group of fields based on the specified $message or message $head. This may return one or more of the objects, which depends on the type of group. Mailing list fields are all stored in one object, where resent and spam groups can appear more than once.</dd> 
<dt>$any-&gt;<b>implementedTypes</b>()</dt> 
<dd>Returns a list of strings containing all possible return values for <b>type()</b>.</dd> 
<dt>$class-&gt;<b>new</b>(@fields, %options)</dt> 
<dd>Construct an object which maintains one set of header @fields. The @fields may be specified as &quot;Mail::Message::Field&quot; objects or as key-value pairs. The %options and @fields (as key-value pair) can be mixed: they are distinguished by their name, where the fields always start with a capital. The field objects must aways lead the %options. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option  --Default
  head      undef
  software  undef
  type      undef
  version   undef
    </pre> </dd>
</dl> <dl> 
<dt>head =&gt; $head</dt> 
<dd>The $head object is used to store the grouped fields in. If no header is specified, a Mail::Message::Head::Partial is created for you. If you wish to scan the existing fields in a header, then use the <b>from()</b> method.</dd> 
<dt>software =&gt; STRING</dt> 
<dd>Name of the software which produced the fields.</dd> 
<dt>type =&gt; STRING</dt> 
<dd>Group name for the fields. Often the same, or close to the same STRING, as the &quot;software&quot; option contains.</dd> 
<dt>version =&gt; STRING</dt> 
<dd>Version number for the software which produced the fields.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p> <h3>The header</h3>
<dl> 
<dt>$obj-&gt;<b>add</b>( &lt;$field, $value&gt; | $object )</dt> 
<dd>Add a field to the header, using the field group. When the field group is already attached to a real message header, it will appear in that one as well as being registered in this set. If no header is defined, the field only appears internally. <p>» example: adding a field to a detached list group</p>  <pre>  my $this = Mail::Message::Head::ListGroup-&gt;new(...);
  $this-&gt;add('List-Id' =&gt; 'mailbox');
  $msg-&gt;addListGroup($this);
  $msg-&gt;send;
    </pre> <p>» example: adding a field to an attached list group</p>  <pre>  my $lg = Mail::Message::Head::ListGroup-&gt;from($msg);
  $lg-&gt;add('List-Id' =&gt; 'mailbox');
    </pre> </dd> 
<dt>$obj-&gt;<b>addFields</b>( [$fieldnames] )</dt> 
<dd>Add some $fieldnames to the set.</dd> 
<dt>$obj-&gt;<b>attach</b>($head)</dt> 
<dd>Add a group of fields to a message $head. The fields will be cloned(!) into the header, so that the field group object can be used again. <p>» example: attaching a list group to a message</p>  <pre>  my $lg = Mail::Message::Head::ListGroup-&gt;new(...);
  $lg-&gt;attach($msg-&gt;head);
  $msg-&gt;head-&gt;addListGroup($lg);   # same
  $msg-&gt;head-&gt;addSpamGroup($sg);   # also implemented with attach
    </pre> </dd> 
<dt>$obj-&gt;<b>delete</b>()</dt> 
<dd>Remove all the header lines which are combined in this fields group, from the header.</dd> 
<dt>$obj-&gt;<b>fieldNames</b>()</dt> 
<dd>Return the names of the fields which are used in this group.</dd> 
<dt>$obj-&gt;<b>fields</b>()</dt> 
<dd>Return the fields which are defined for this group.</dd> 
<dt>$obj-&gt;<b>head</b>()</dt> 
<dd>Returns the header object, which includes these fields.</dd>
</dl> <h3>Access to the header</h3>
<dl> 
<dt>$obj-&gt;<b>software</b>()</dt> 
<dd>Returns the name of the software as is defined in the headers. The may be slightly different from the return value of <b>type()</b>, but usually not too different.</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Returns an abstract name for the field group; which software is controlling it. &quot;undef&quot; is returned in case the type is not known. Valid names are group type dependent: see the applicable manual pages. A list of all types can be retrieved with <b>implementedTypes()</b>.</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 
<dd>Returns the version number of the software used to produce the fields. Some kinds of software do leave such a trace, other cases will return &quot;undef&quot;</dd>
</dl> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>collectFields</b>( [$name] )</dt> 
<dd>Scan the header for fields which are usually contained in field group with the specified $name. For mailinglist groups, you can not specify a $name: only one set of headers will be found (all headers are considered to be produced by exactly one package of mailinglist software). <p>This method is automatically called when a field group is constructed via <b>from()</b> on an existing header or message.</p> <p>Returned are the names of the list header fields found, in scalar context the amount of fields. An empty list/zero indicates that there was no group to be found.</p> <p>Please warn the author of MailBox if you see that to few or too many fields are included.</p> </dd> 
<dt>$obj-&gt;<b>detected</b>($type, $software, $version)</dt> 
<dd>Sets the values for the field group type, software, and version, prossibly to &quot;undef&quot;.</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>details</b>()</dt> 
<dd>Produce information about the detected/created field group, which may be helpful during debugging. A nicely formatted string is returned.</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Print the group to the specified $fh. This is probably only useful for debugging purposed. The output defaults to the selected file handle.</dd>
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
