---
title: "Mail::Field::AddrList(3)"
name: "mail-field-addrlist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-field-addrlist/"
description: "Mail::Field::AddrList – object representation of e-mail address lists"
---

<p>Mail::Field::AddrList – object representation of e-mail address lists</p> <h2>INHERITANCE</h2>
<pre> Mail::Field::AddrList
   is a Mail::Field
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Field::AddrList;
  $to   = Mail::Field-&gt;new('To');
  $from = Mail::Field-&gt;new('From', 'poe@daimi.aau.dk (Peter Orbaek)');
  
  $from-&gt;create('foo@bar.com' =&gt; 'Mr. Foo', poe =&gt; 'Peter');
  $from-&gt;parse('foo@bar.com (Mr Foo), Peter Orbaek &lt;poe&gt;');
  # make a RFC822 header string
  print $from-&gt;stringify(),"\n";
  # extract e-mail addresses and names
  @addresses = $from-&gt;addresses(); # strings
  @names     = $from-&gt;names();     # strings
  @addr      = $from-&gt;addr_list(); # Mail::Address objects (v2.00)
  # adjoin a new address to the list
  $from-&gt;set_address('foo@bar.com', 'Mr. Foo');</code></pre><h2>DESCRIPTION</h2>
<p>Defines parsing and formatting of address field, for the following fields: &quot;To&quot;, &quot;From&quot;, &quot;Cc&quot;, &quot;Reply-To&quot;, and &quot;Sender&quot;.</p>
<p>All the normally used features of the address field specification of RFC2822 are implemented, but some complex (and therefore hardly ever used) constructs will not be understood. Use Mail::Message::Field::Full in MailBox if you need full RFC compliance.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Field.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Field.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Field.</p>
<dl> 
<dt>Mail::Field::AddrList-&gt;<b>combine</b>($fields)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Field</dd> 
<dt>Mail::Field::AddrList-&gt;<b>extract</b>( $tag, $head [, $index ] )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Field</dd> 
<dt>Mail::Field::AddrList-&gt;<b>new</b>( $tag [, STRING | %options] )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Field</dd>
</dl> <h3>&quot;Fake&quot; constructors</h3>
<p>Extends &quot;&quot;Fake&quot; constructors&quot; in Mail::Field.</p>
<dl> 
<dt>$obj-&gt;<b>create</b>(%options)</dt> 
<dd>Inherited, see &quot;&quot;Fake&quot; constructors&quot; in Mail::Field</dd> 
<dt>$obj-&gt;<b>parse</b>()</dt> 
<dd>Inherited, see &quot;&quot;Fake&quot; constructors&quot; in Mail::Field</dd>
</dl> <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Mail::Field.</p>
<dl> 
<dt>$obj-&gt;<b>set</b>(%options)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Mail::Field</dd> 
<dt>$obj-&gt;<b>stringify</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Mail::Field</dd> 
<dt>$obj-&gt;<b>tag</b>()</dt> 
 
<dt>Mail::Field::AddrList-&gt;<b>tag</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Mail::Field</dd>
</dl> <h3>Smart accessors</h3>
<p>Extends &quot;Smart accessors&quot; in Mail::Field.</p>
<dl> 
<dt>$obj-&gt;<b>addr_list</b>()</dt> 
<dd>Returns the collected Mail::Address objects.</dd> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Returns a list if email addresses, found in the field content.</dd> 
<dt>$obj-&gt;<b>names</b>()</dt> 
<dd>Returns a list of nicely formatted named, for each of the addresses found in the content.</dd> 
<dt>$obj-&gt;<b>set_address</b>($email, $name)</dt> 
<dd>Add/replace an $email address to the field.</dd> 
<dt>$obj-&gt;<b>text</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Smart accessors&quot; in Mail::Field</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Field.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Undefined subroutine &lt;method&gt; called</dt> 
<dd>Mail::Field objects use autoloading to compile new functionality. Apparently, the method called is not implemented for the specific class of the field object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
