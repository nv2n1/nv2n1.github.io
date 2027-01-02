---
title: "Mail::Message::Head::ListGroup(3)"
name: "mail-message-head-listgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-listgroup/"
description: "Mail::Message::Head::ListGroup – mailinglist related header fields"
---

<p>Mail::Message::Head::ListGroup – mailinglist related header fields</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::ListGroup
   is a Mail::Message::Head::FieldGroup
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $lg = Mail::Message::Head::ListGroup-&gt;new(head =&gt; $head, ...);
  $head-&gt;addListGroup($lg);
  my $lg = $head-&gt;addListGroup(...);
  $lg-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>A <i>list group</i> is a set of header fields which are added by mailing-list managing software. This class knowns various details about that software.</p>
<p>The knowledge and test messages which are used to initially implement this module is taken from Mail::ListDetector, written by Michael Stevens <i>mailto:michael@etla.org</i>. The logic is redesigned to add flexibility and use the powerful MailBox features.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Head::FieldGroup.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Head::FieldGroup.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>address</b>()</dt> 
<dd>Returns a Mail::Message::Field::Address object (or &quot;undef&quot;) which defines the posting address of the mailing list.</dd> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>from</b>($head|$message)</dt> 
<dd>Create a &quot;Mail::Message::Head::ListGroup&quot; based in the specified $message or message $head. Improves base, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$any-&gt;<b>implementedTypes</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>listname</b>()</dt> 
<dd>Returns the name of the mailing list, which is usually a part of the e-mail address which is used to post the messages to.</dd> 
<dt>$class-&gt;<b>new</b>($fields, %options)</dt> 
<dd>Construct an object which maintains one set of mailing list headers Improves base, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup  <pre> -Option  --Defined in                     --Default
  address                                    undef
  head      Mail::Message::Head::FieldGroup  undef
  listname                                   &lt;derived from address&gt;
  rfc                                        undef
  software  Mail::Message::Head::FieldGroup  undef
  type      Mail::Message::Head::FieldGroup  undef
  version   Mail::Message::Head::FieldGroup  undef
    </pre> </dd>
</dl> <dl> 
<dt>address =&gt; STRING|OBJECT</dt> 
<dd>Address of the mailing list, which may be specified as STRING or e-mail containing object (a Mail::Address or Mail::Identity. In any case, the data is converted into a Mail::Identity.</dd> 
<dt>head =&gt; $head</dt> 
 
<dt>listname =&gt; STRING</dt> 
<dd>A short textual representation of the mailing-list.</dd> 
<dt>rfc =&gt; 'rfc2919'|'rfc2369'</dt> 
<dd>Defines the mailing list software follows an rfc.</dd> 
<dt>software =&gt; STRING</dt> 
 
<dt>type =&gt; STRING</dt> 
 
<dt>version =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>rfc</b>()</dt> 
<dd>When the mailing list software follows the guidelines of one of the dedicated RFCs, then this will be returned otherwise &quot;undef&quot;. The return values can be &quot;rfc2919&quot;, &quot;rfc2369&quot;, or &quot;undef&quot;.</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Head::FieldGroup.</p> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>( &lt;$field, $value&gt; | $object )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>addFields</b>( [$fieldnames] )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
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
</dl> <h3>Access to the header</h3>
<p>Extends &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$any-&gt;<b>isListGroupFieldName</b>($name)</dt> 
 
<dt>$obj-&gt;<b>software</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>collectFields</b>()</dt> 
<dd>Scan the header for fields which are usually contained in mailing list software. This method is automatically called when a list group is constructed <b>from()</b> an existing header or message. <p>Returned are the names of the list header fields found, in scalar context the amount. An empty list/zero indicates that this is not a mailing list message.</p> <p>Please warn the author of MailBox if you see that to few or too many fields are included. Improves base, see &quot;Internals&quot; in Mail::Message::Head::FieldGroup</p> </dd> 
<dt>$obj-&gt;<b>detected</b>($type, $software, $version)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>details</b>()</dt> 
<dd>Produce information about the detected/create list group, which may be helpful during debugging, by default to the selected file handle. Improves base, see &quot;Error handling&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2> <h3>Mailing list fields</h3>
<p><i>Detected lists</i></p>
<p>The Mail::Message::Head::ListGroup class can detect many different mailing lists, some of which are very popular and some of which are rare.</p>
<p>Numerous fields in a header are added when the message is passed through a mailing list server. Each list software has defined its own fields, sometimes woth conflicting definitions. There are also two RFCs about mailing list: &quot;rfc2919&quot; and &quot;rfc2369&quot;.</p>
<p>The following lists are currently detected. Between parenthesis is the string returned by <b>type()</b> when that differs from the software name.</p>
<ul> <li>CommuniGate <p>Legacy commercial MacOS implementation by Stalker Software Inc. &lt;https://www.stalker.com/mac/default.html&gt;</p> </li> <li>CommuniGate Pro (CommuniGatePro) <p>Commercial rfc2919 compliant implementation by Stalker Software Inc. &lt;https://www.stalker.com&gt;</p> </li> <li>Ecartis <p>Commercial mailing list manager, formerly known as Listar. Produced by NodeRunner Computing. See &lt;https://www.ecartis.com&gt;.</p> </li> <li>Ezmlm <p>Open Source mailing list manager, available from &lt;https://www.ezmlm.org&gt;.</p> </li> <li>FML <p>Open Source mailing list manager, see &lt;https://www.fml.org&gt;.</p> </li> <li>Listar <p>Old name for Ecartis.</p> </li> <li>Listbox <p>Mailing lists defined at &lt;https://listbox.com&gt;.</p> </li> <li>Mailman <p>GNU's mailing list manager, available from &lt;https://www.list.org&gt;.</p> </li> <li>Majordomo <p>Free (licenced) mailing list manager by Great Circle Associates, available from &lt;https://www.greatcircle.com/majordomo/&gt;</p> </li> <li>Smartlist <p>Related to procmail, as expressed by their shared main page at &lt;https://www.procmail.org/&gt;.</p> </li> <li>Yahoo! Groups (YahooGroups) <p>Mailing lists defined at &lt;https://groups.yahoo.com&gt;.</p> </li> <li>Listserv <p>Commercial mailing list manager, produced by L-Soft. See &lt;https://www.lsoft.com/&gt;.</p> </li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot convert &quot;$string&quot; into an address object.</dt> 
<dd>The new(address) is coerced into a Mail::Message::Field::Address, which fails. Have a look at <b>Mail::Message::Field::Address::coerce()</b> to see what valid arguments are. Cast by new()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
