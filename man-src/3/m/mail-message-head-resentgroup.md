---
title: "Mail::Message::Head::ResentGroup(3)"
name: "mail-message-head-resentgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-resentgroup/"
description: "Mail::Message::Head::ResentGroup – header fields tracking message delivery"
---

<p>Mail::Message::Head::ResentGroup – header fields tracking message delivery</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::ResentGroup
   is a Mail::Message::Head::FieldGroup
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Message::Head::ResentGroup;
  my $rg = Mail::Message::Head::ResentGroup-&gt;new(head =&gt; $head,
               From =&gt; 'me@home.nl', To =&gt; 'You@tux.aq');
  $head-&gt;addResentGroup($rg);
  my $rg = $head-&gt;addResentGroup(From =&gt; 'me');
  my @from = $rg-&gt;From;
  my @rgs = $head-&gt;resentGroups;
  $rg[2]-&gt;delete if @rgs &gt; 2;</code></pre><h2>DESCRIPTION</h2>
<p>A <i>resent group</i> is a set of header fields which describe one intermediate step in the message transport. Resent groups <b>have NOTHING to do</b> with user activety; there is no relation to the &quot;user's&quot; sense of creating reply, forward, or bounce messages at all!</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Head::FieldGroup.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Head::FieldGroup.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>from</b>( [&lt;$head|$message&gt;, %options] )</dt> 
<dd>WARNING: this method has two very different purposes. For backward compatibility reasons, without arguments <b>resentFrom()</b> is called to return the &quot;From&quot; field of this resent group. <p>With any arguments, a list of &quot;Mail::Message::Head::ResentGroup&quot; objects is returned, taken from the specified $message or message $head. Improves base, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</p> </dd> 
<dt>$any-&gt;<b>implementedTypes</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$class-&gt;<b>new</b>( [@fields], %options )</dt> 
<dd>Create an object which maintains one set of resent headers. The @fields are Mail::Message::Field objects from the same header. <p>All %options which start with capitals will be used to construct additional fields. These option names are prepended with &quot;Resent-*&quot;, keeping the capitization of what is specified. Improves base, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</p>  <pre> -Option      --Defined in                     --Default
  Bcc                                            undef
  Cc                                             undef
  Date                                           &lt;now&gt;
  Delivered-To                                   undef
  From                                           &lt;required&gt;
  Message-ID                                     &lt;uniquely created&gt;
  Received                                       &lt;created&gt;
  Return-Path                                    undef
  Sender                                         undef
  To                                             undef
  head                                           &lt;created automatically&gt;
  message_head                                   undef
  software      Mail::Message::Head::FieldGroup  undef
  type          Mail::Message::Head::FieldGroup  undef
  version       Mail::Message::Head::FieldGroup  undef
    </pre> </dd>
</dl> <dl> 
<dt>Bcc =&gt; $text|$field|\@fields</dt> 
 
<dt>Cc =&gt; $text|$field|\@fields</dt> 
 
<dt>Date =&gt; $date</dt> 
<dd>When this resent-group is dispatched by the resender of the message. Like the &quot;Date&quot; field, it is not the date and time that the message was actually transported.</dd> 
<dt>Delivered-To =&gt; $text|$field</dt> 
 
<dt>From =&gt; $text|$field|\@fields</dt> 
 
<dt>Message-ID =&gt; $text|$field</dt> 
<dd>The &quot;Resent-Message-ID&quot; which identifies this resent group. The $field must contain a message id.</dd> 
<dt>Received =&gt; $text</dt> 
<dd>The &quot;Received&quot; field is the starting line for a resent group of header lines. If it is not defined, one is created using <b>createReceived()</b>.</dd> 
<dt>Return-Path =&gt; $text|$field</dt> 
 
<dt>Sender =&gt; $text|$field</dt> 
<dd>Only permitted when more than one from address is specified. In this case, it selects one of these addresses as the main originator of the message.</dd> 
<dt>To =&gt; $text|$field|\@fields</dt> 
 
<dt>head =&gt; $head</dt> 
<dd>The $head object where the data is stored in. By default a Mail::Message::Head::Partial is created for you.</dd> 
<dt>message_head =&gt; $head</dt> 
<dd>The real $head of the message where this resent group is part of. The &quot;head&quot; used in this class is only a container for a subset of fields.</dd> 
<dt>software =&gt; STRING</dt> 
 
<dt>type =&gt; STRING</dt> 
 
<dt>version =&gt; STRING</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Head::FieldGroup.</p> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>( &lt;$field, $value&gt; | $object )</dt> 
<dd>All fields appear only once, so add() behaves as <b>set()</b>. Improves base, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>addFields</b>( [$fieldnames] )</dt> 
<dd>Not applicable to resent-groups: the same name can appear in more than one group. Therefore, a FIELDNAME is sufficiently distinctive. Improves base, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>attach</b>($head)</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>delete</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>fieldNames</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>fields</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>head</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>messageHead</b>( [$head] )</dt> 
<dd>Returns (optionally after setting) the real header where this resent group belongs to. This may be &quot;undef&quot; at creation, and then later filled in when <b>Mail::Message::Head::Complete::addResentGroup()</b> is called.</dd> 
<dt>$obj-&gt;<b>orderedFields</b>()</dt> 
<dd>Returns the fields in the order as should appear in header according to rfc2822. For the &quot;Resent-*&quot; fields of the group, the order is not that important, but the &quot;Return-Path&quot;, &quot;Delivered-To&quot;, and &quot;Received&quot; must come first. Only fields mentioned in the RFC are returned.</dd> 
<dt>$obj-&gt;<b>set</b>( &lt;$field, $value&gt; | $object )</dt> 
<dd>Set a $field to a (new) $value. The $field names which do not start with 'Resent-*' but need it will have that added. It is also an option to specify a fully prepared message field $object. In any case, a field $object is returned. <p>» example:</p>  <pre>  my $rg = Mail::Message::Head::ResentGroup-&gt;new;
  $rg-&gt;set(To =&gt; 'fish@tux.aq');
  $msg-&gt;addResentGroup($rg);
  $msg-&gt;send;
  $msg-&gt;bounce(To =&gt; 'fish@tux.aq')-&gt;send;   # the same
  my $rg = Mail::Message::Head::ResentGroup-&gt;new(To =&gt; 'fish@tux.aq');
    </pre> </dd>
</dl> <h3>Access to the header</h3>
<p>Extends &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>bcc</b>()</dt> 
<dd>In scalar context, the &quot;Resent-Bcc&quot; field is returned. In list context, the addresses as specified within the bcc field are returned as Mail::Address objects. Bcc fields are not transmitted (hidden for external parties).</dd> 
<dt>$obj-&gt;<b>cc</b>()</dt> 
<dd>In scalar context, the &quot;Resent-Cc&quot; field is returned. In list context, the addresses as specified within the cc field are returned as Mail::Address objects.</dd> 
<dt>$obj-&gt;<b>date</b>()</dt> 
<dd>Returns the &quot;Resent-Date&quot; field, or &quot;undef&quot; if it was not defined.</dd> 
<dt>$obj-&gt;<b>dateTimestamp</b>()</dt> 
<dd>The timestamp as stored within the &quot;Resent-Date&quot; field converted to local system time.</dd> 
<dt>$obj-&gt;<b>deliveredTo</b>()</dt> 
<dd>The field which describes the &quot;Delivered-To&quot; of this resent group.</dd> 
<dt>$obj-&gt;<b>destinations</b>()</dt> 
<dd>Returns a list of all addresses specified in the &quot;Resent-To&quot;, &quot;-Cc&quot;, and &quot;-Bcc&quot; fields of this resent group.</dd> 
<dt>$any-&gt;<b>isResentGroupFieldName</b>($name)</dt> 
 
<dt>$obj-&gt;<b>messageId</b>()</dt> 
<dd>Returns the message-ID used for this group of resent lines.</dd> 
<dt>$obj-&gt;<b>received</b>()</dt> 
<dd>The field which describes the &quot;Received&quot; data of this resent group.</dd> 
<dt>$obj-&gt;<b>receivedTimestamp</b>()</dt> 
<dd>The timestamp as stored within the &quot;Received&quot; field converted to local system time.</dd> 
<dt>$obj-&gt;<b>resentFrom</b>()</dt> 
<dd>In scalar context, the &quot;Resent-From&quot; field is returned. In list context, the addresses as specified within the from field are returned as Mail::Address objects. <p>For reasons of backward compatibility and consistency, the <b>from()</b> method will return the same as this method.</p> </dd> 
<dt>$obj-&gt;<b>returnPath</b>()</dt> 
<dd>The field which describes the &quot;Return-Path&quot; of this resent group.</dd> 
<dt>$obj-&gt;<b>sender</b>()</dt> 
<dd>In scalar context, the &quot;Resent-Sender&quot; field is returned. In list context, the addresses as specified within the from field are returned as Mail::Address objects.</dd> 
<dt>$obj-&gt;<b>software</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>to</b>()</dt> 
<dd>In scalar context, the &quot;Resent-To&quot; field is returned. In list context, the addresses as specified within the to field are returned as Mail::Address objects.</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>collectFields</b>( [$name] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>createReceived</b>( [$domain] )</dt> 
<dd>Create a received field for this resent group. This is automatically called if none was specified during creation of this resent group object. <p>The content of this field is described in RFC2821 section 4.4. It could use some improvement.</p> </dd> 
<dt>$obj-&gt;<b>detected</b>($type, $software, $version)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>details</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Head::FieldGroup.</p>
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
