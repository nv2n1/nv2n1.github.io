---
title: "Mail::Address(3)"
name: "mail-address"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-address/"
description: "Mail::Address – parse mail addresses"
---

<p>Mail::Address – parse mail addresses</p> <h2>SYNOPSIS</h2>
<pre><code> use Mail::Address;
 my @addrs = Mail::Address-&gt;parse($line);
 foreach $addr (@addrs) {
     print $addr-&gt;format,"\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Mail::Address&quot; extracts and manipulates email addresses from a message header. It cannot be used to extract addresses from some random text. You can use this module to create RFC822 compliant fields.</p>
<p>Although &quot;Mail::Address&quot; is a very popular subject for books, and is used in many applications, it does a very poor job on the more complex message fields. It does only handle simple address formats (which covers about 95% of what can be found). Problems are with</p>
<ul> <li>no support for address groups, even not with the semi-colon as separator between addresses;</li> <li>limited support for escapes in phrases and comments. There are cases where it can get wrong; and</li> <li>you have to take care of most escaping when you create an address yourself: &quot;Mail::Address&quot; does not do that for you.</li>
</ul>
<p>Often requests are made to the maintainers of this code improve this situation, but this is not a good idea, where it will break zillions of existing applications. If you wish for a fully RFC2822 compliant implementation you may take a look at Mail::Message::Field::Full, part of MailBox.</p>
<p><b>. Example</b></p>

<pre>  my $s = Mail::Message::Field::Full-&gt;new($from_header);
  # ref $s isa Mail::Message::Field::Addresses;
  my @g = $s-&gt;groups;          # all groups, at least one
  # ref $g[0] isa Mail::Message::Field::AddrGroup;
  my $ga = $g[0]-&gt;addresses;   # group addresses
  my @a = $s-&gt;addresses;       # all addresses
  # ref $a[0] isa Mail::Message::Field::Address;
</pre> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Mail::Address-&gt;<b>new</b>( $phrase, $address, [ $comment ] )</dt> 
<dd>Create a new &quot;Mail::Address&quot; object which represents an address with the elements given. In a message these 3 elements would be seen like:  <pre> PHRASE &lt;ADDRESS&gt; (COMMENT)
 ADDRESS (COMMENT)
    </pre> <p>example:</p>  <pre> Mail::Address-&gt;new(&quot;Perl5 Porters&quot;, &quot;perl5-porters@africa.nicoh.com&quot;);
    </pre> </dd> 
<dt>$obj-&gt;<b>parse</b>($line)</dt> 
<dd>Parse the given line a return a list of extracted &quot;Mail::Address&quot; objects. The line would normally be one taken from a To,Cc or Bcc line in a message <p>example:</p>  <pre> my @addr = Mail::Address-&gt;parse($line);
    </pre> </dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>address</b>()</dt> 
<dd>Return the address part of the object.</dd> 
<dt>$obj-&gt;<b>comment</b>()</dt> 
<dd>Return the comment part of the object</dd> 
<dt>$obj-&gt;<b>format</b>(@addresses)</dt> 
<dd>Return a string representing the address in a suitable form to be placed on a &quot;To&quot;, &quot;Cc&quot;, or &quot;Bcc&quot; line of a message. This method is called on the first address to be used; other specified addresses will be appended, separated by commas.</dd> 
<dt>$obj-&gt;<b>phrase</b>()</dt> 
<dd>Return the phrase part of the object.</dd>
</dl> <h3>Smart accessors</h3>
<dl> 
<dt>$obj-&gt;<b>host</b>()</dt> 
<dd>Return the address excluding the user id and '@'</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Using the information contained within the object attempt to identify what the person or groups name is. <p><b>Note:</b> This function tries to be smart with the &quot;phrase&quot; of the email address, which is probably a very bad idea. Consider to use <b>phrase()</b> itself.</p> </dd> 
<dt>$obj-&gt;<b>user</b>()</dt> 
<dd>Return the address excluding the '@' and the mail domain</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
