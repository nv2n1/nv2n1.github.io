---
title: "Mail::Message::Head(3)"
name: "mail-message-head"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head/"
description: "Mail::Message::Head – the header of one message"
---

<p>Mail::Message::Head – the header of one message</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head
   is a Mail::Reporter
 Mail::Message::Head is extended by
   Mail::Box::IMAP4::Head
   Mail::Message::Head::Complete
   Mail::Message::Head::Delayed
   Mail::Message::Head::Subset
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $head = Mail::Message::Head-&gt;new;
  $head-&gt;add('From: me@localhost');
  $head-&gt;add(From =&gt; 'me@localhost');
  $head-&gt;add(Mail::Message::Field-&gt;new(From =&gt; 'me'));
  my $subject = $head-&gt;get('subject');
  my @rec = $head-&gt;get('received');
  $head-&gt;delete('From');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Mail::Message::Head&quot; MIME headers are part of Mail::Message messages, which are grouped in Mail::Box folders.</p>
<p>A long list of standard MIME header fields with definitions can be found in RFC4021 (&lt;https://www.rfc-editor.org/rfc/rfc4021.html&gt;) and its updates RFC5322 and RFC6854.</p>
<p><b>ATTENTION!!!</b> most functionality about e-mail headers is described in Mail::Message::Head::Complete, which is a matured header object. Other kinds of headers will be translated to that type when time comes.</p>
<p>On this page, the general methods which are available on any header are described. Read about differences in the sub-class specific pages.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringifaction</dt> 
<dd>The header, when used as string, will format as if <b>Mail::Message::Head::Complete::string()</b> was called, so return a nicely folder full header. An exception is made for Carp, which will get a simplified string to avoid unreadible messages from &quot;croak&quot; and &quot;confess&quot;. <p>» example: using a header object as string</p>  <pre>  print $head;     # implicit stringification by print
  $head-&gt;print;    # the same
  print &quot;$head&quot;;   # explicit stringication
    </pre> </dd> 
<dt>overload: <b>bool</b> true/false</dt> 
<dd>When the header does not contain any lines (which is illegal, according to the RFCs), &quot;false&quot; is returned. In all other cases, a &quot;true&quot; value is produced.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>build</b>( [PAIR|$field]-LIST )</dt> 
<dd>A fast way to construct a header with many lines. The PAIRs are &quot;(name, content)&quot; pairs of the header, but it is also possible to pass Mail::Message::Field objects. A Mail::Message::Head::Complete header is created by simply calling <b>Mail::Message::Head::Complete::build()</b>, and then each field is added. Double field names are permitted. <p>» example:</p>  <pre>  my $subject = Mail::Message::Field-&gt;new(Subject =&gt; 'xyz');
  my $head = Mail::Message::Head-&gt;build(
    From     =&gt; 'me@example.com',
    To       =&gt; 'you@anywhere.aq',
    $subject,
    Received =&gt; 'one',
    Received =&gt; 'two',
  );
  print ref $head;
   # --&gt;  Mail::Message::Head::Complete
    </pre> </dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new message header object. The object will store all the fields of a header. When you get information from the header, it will be returned to you as Mail::Message::Field objects, although the fields may be stored differently internally. <p>If you try to instantiate a Mail::Message::Head, you will automatically be upgraded to a Mail::Message::Head::Complete --a full head. Improves base, see &quot;Constructors&quot; in Mail::Reporter</p>  <pre> -Option    --Default
  field_type  Mail::Message::Field::Fast
  message     undef
  modified    false
    </pre> </dd>
</dl> <dl> 
<dt>field_type =&gt; CLASS</dt> 
<dd>The type of objects that all the fields will have. This must be an extension of Mail::Message::Field.</dd> 
<dt>message =&gt; $message</dt> 
<dd>The $message where this header belongs to. Usually, this is not known at creation of the header, but sometimes it is. If not, call the <b>message()</b> method later to set it.</dd> 
<dt>modified =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p> <h3>The header</h3>
<dl> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Headers may only be partially read, in which case they are called delayed. This method returns &quot;true&quot; if some header information still needs to be read. Returns &quot;false&quot; if all header data has been read. Will never trigger completion.</dd> 
<dt>$obj-&gt;<b>isEmpty</b>()</dt> 
<dd>Are there any fields defined in the current header? Be warned that the header will not be loaded for this: delayed headers will return &quot;true&quot; in any case.</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Returns whether the header has been modified after being read. <p>» example:</p>  <pre>  if($head-&gt;isModified) { ... }
    </pre> </dd> 
<dt>$obj-&gt;<b>knownNames</b>()</dt> 
<dd>Like <b>Mail::Message::Head::Complete::names()</b>, but only returns the known header fields, which may be less than &quot;names&quot; for header types which are partial. names() will trigger completion, where knownNames() does not.</dd> 
<dt>$obj-&gt;<b>message</b>( [$message] )</dt> 
<dd>Get (after setting) the message where this header belongs to. This does not trigger completion.</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Sets the modified flag to &quot;BOOLEAN&quot;. Without value, the current setting is returned, but in that case you can better use <b>isModified()</b>. Changing this flag will not trigger header completion. <p>» example:</p>  <pre>  $head-&gt;modified(1);
  if($head-&gt;modified) { ... }
  if($head-&gt;isModified) { ... }
    </pre> </dd> 
<dt>$obj-&gt;<b>orderedFields</b>()</dt> 
<dd>Returns the fields ordered the way they were read or added.</dd>
</dl> <h3>Access to the header</h3>
<dl> 
<dt>$obj-&gt;<b>get</b>( $name, [$index] )</dt> 
<dd>Get the data which is related to the field with the $name. The case of the characters in $name does not matter. <p>If there is only one data element defined for the $name, or if there is an $index specified as the second argument, only the specified element will be returned. If the field $name matches more than one header the return value depends on the context. In LIST context, all values will be returned in the order they are read. In SCALAR context, only the last value will be returned.</p> <p>» example:</p>  <pre>  my $head = Mail::Message::Head-&gt;new;
  $head-&gt;add('Received: abc');
  $head-&gt;add('Received: xyz');
  $head-&gt;add('Subject: greetings');
  my @rec_list   = $head-&gt;get('Received');
  my $rec_scalar = $head-&gt;get('Received');
  print &quot;,@rec_list,$rec_scalar,&quot;     # ,abc xyz, xyz,
  print $head-&gt;get('Received', 0);    # abc
  my @sub_list   = $head-&gt;get('Subject');
  my $sub_scalar = $head-&gt;get('Subject');
  print &quot;,@sub_list,$sub_scalar,&quot;     # ,greetings, greetings,
    </pre> </dd> 
<dt>$obj-&gt;<b>study</b>( $name, [$index] )</dt> 
<dd>Like <b>get()</b>, but puts more effort in understanding the contents of the field. <b>Mail::Message::Field::study()</b> will be called for the field with the specified FIELDNAME, which returns Mail::Message::Field::Full objects. In scalar context only the last field with that name is returned. When an $index is specified, that element is returned.</dd>
</dl> <h3>About the body</h3>
<dl> 
<dt>$obj-&gt;<b>guessBodySize</b>()</dt> 
<dd>Try to estimate the size of the body of this message, but without parsing the header or body. The result might be &quot;undef&quot; or a few percent of the real size. It may even be very far of the real value, that's why this is a guess.</dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Returns whether the body of the related message is a multipart body. May trigger completion, when the &quot;Content-Type&quot; field is not defined.</dd>
</dl> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>addNoRealize</b>($field)</dt> 
<dd>Add a field, like <b>Mail::Message::Head::Complete::add()</b> does, but avoid the loading of a possibly partial header. This method does not test the validity of the argument, nor flag the header as changed. This does not trigger completion.</dd> 
<dt>$obj-&gt;<b>addOrderedFields</b>($fields)</dt> 
 
<dt>$obj-&gt;<b>fileLocation</b>()</dt> 
<dd>Returns the location of the header in the file, as a pair begin and end. The begin is the first byte of the header. The end is the first byte after the header.</dd> 
<dt>$obj-&gt;<b>load</b>()</dt> 
<dd>Be sure that the header is loaded. This returns the loaded header object.</dd> 
<dt>$obj-&gt;<b>moveLocation</b>($distance)</dt> 
<dd>Move the registration of the header in the file.</dd> 
<dt>$obj-&gt;<b>read</b>($parser)</dt> 
<dd>Read the header information of one message into this header structure. This method is called by the folder object (some Mail::Box sub-class), which passes the $parser as an argument.</dd> 
<dt>$obj-&gt;<b>setNoRealize</b>($field)</dt> 
<dd>Set a field, but avoid the loading of a possibly partial header as <b>set()</b> does. This method does not test the validity of the argument, nor flag the header as changed. This does not trigger completion.</dd>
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
</dl> <h2>DETAILS</h2> <h3>Ordered header fields</h3>
<p>Many Perl implementations make a big mistake by disturbing the order of header fields. For some fields (especially the <i>resent groups</i>, see Mail::Message::Head::ResentGroup) the order shall be maintained.</p>
<p>MailBox will keep the order of the fields as they were found in the source. When your add a new field, it will be added at the end. If your replace a field with a new value, it will stay in the original order.</p> <h3>Head class implementation</h3>
<p>The header of a MIME message object contains a set of lines, which are called <i>fields</i> (by default represented by Mail::Message::Field objects). Dependent on the situation, the knowledge about the fields can be in one of three situations, each represented by a sub-class of this module:</p>
<ul> <li>Mail::Message::Head::Complete <p>In this case, it is sure that all knowledge about the header is available. When you <b>get()</b> information from the header and it is not there, it will never be there.</p> </li> <li>Mail::Message::Head::Subset <p>There is no certainty whether all header lines are known (probably not). This may be caused as result of reading a fast index file, as described in Mail::Box::MH::Index. The object is automatically transformed into a Mail::Message::Head::Complete when all header lines must be known.</p> </li> <li>Mail::Message::Head::Partial <p>A partial header is like a subset header: probably the header is incomplete. The means that you are not sure whether a <b>get()</b> for a field fails because the field is not a part of the message or that it fails because it is not yet known to the program. Where the subset header knows where to get the other fields, the partial header does not know it. It cannot hide its imperfection.</p> </li> <li>Mail::Message::Head::Delayed <p>In this case, there is no single field known. Access to this header will always trigger the loading of the full header.</p> </li>
</ul> <h3>Subsets of header fields</h3>
<p>Message headers can be quite large, and therefore MailBox provides simplified access to some subsets of information. You can grab these sets of fields together, create and delete them as group.</p>
<p>On the moment, the following sets are defined:</p>
<ul> <li>Mail::Message::Head::ResentGroup <p>A <i>resent group</i> is a set of fields which is used to log one step in the transmission of the message from the original sender to the destination.</p> <p>Each step adds a set of headers to indicate when the message was received and how it was forwarded (without modification). These fields are best created using <b>Mail::Message::bounce()</b>.</p> </li> <li>Mail::Message::Head::ListGroup <p>Fields which are used to administer and log mailing list activity. Mailing list software has to play trics with the original message to be able to get the reply on that message back to the mailing list. Usually a large number of lines are added.</p> </li> <li>Mail::Message::Head::SpamGroup <p>A set of fields which contains header fields which are produced by spam detection software. You may want to remove these fields when you store a message for a longer period of time.</p> </li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
