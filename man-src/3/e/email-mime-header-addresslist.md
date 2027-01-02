---
title: "Email::MIME::Header::AddressList(3)"
name: "email-mime-header-addresslist"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-header-addresslist/"
description: "Email::MIME::Header::AddressList – MIME support for list of Email::Address::XS objects"
---

<p>Email::MIME::Header::AddressList – MIME support for list of Email::Address::XS objects</p> <h2>VERSION</h2>
<p>version 1.954</p> <h2>SYNOPSIS</h2>
<pre><code>  my $address1 = Email::Address::XS-&gt;new('Name1' =&gt; 'address1@host.com');
  my $address2 = Email::Address::XS-&gt;new("Name2 \N{U+263A}" =&gt; 'address2@host.com');
  my $mime_address = Email::Address::XS-&gt;new('=?UTF-8?B?TmFtZTIg4pi6?=' =&gt; 'address2@host.com');
  my $list1 = Email::MIME::Header::AddressList-&gt;new($address1, $address2);
  $list1-&gt;append_groups('undisclosed-recipients' =&gt; []);
  $list1-&gt;first_address();
  # returns $address1
  $list1-&gt;groups();
  # returns (undef, [ $address1, $address2 ], 'undisclosed-recipients', [])
  $list1-&gt;as_string();
  # returns 'Name1 &lt;address1@host.com&gt;, "Name2 ☺" &lt;address2@host.com&gt;, undisclosed-recipients:;'
  $list1-&gt;as_mime_string();
  # returns 'Name1 &lt;address1@host.com&gt;, =?UTF-8?B?TmFtZTIg4pi6?= &lt;address2@host.com&gt;, undisclosed-recipients:;'
  my $list2 = Email::MIME::Header::AddressList-&gt;new_groups(Group =&gt; [ $address1, $address2 ]);
  $list2-&gt;append_addresses($address2);
  $list2-&gt;addresses();
  # returns ($address2, $address1, $address2)
  $list2-&gt;groups();
  # returns (undef, [ $address2 ], 'Group', [ $address1, $address2 ])
  my $list3 = Email::MIME::Header::AddressList-&gt;new_mime_groups('=?UTF-8?B?4pi6?=' =&gt; [ $mime_address ]);
  $list3-&gt;as_string();
  # returns '☺: "Name2 ☺" &lt;address2@host.com&gt;;'
  my $list4 = Email::MIME::Header::AddressList-&gt;from_string('Name1 &lt;address1@host.com&gt;, "Name2 ☺" &lt;address2@host.com&gt;, undisclosed-recipients:;');
  my $list5 = Email::MIME::Header::AddressList-&gt;from_string('Name1 &lt;address1@host.com&gt;', '"Name2 ☺" &lt;address2@host.com&gt;', 'undisclosed-recipients:;');
  my $list6 = Email::MIME::Header::AddressList-&gt;from_mime_string('Name1 &lt;address1@host.com&gt;, =?UTF-8?B?TmFtZTIg4pi6?= &lt;address2@host.com&gt;, undisclosed-recipients:;');
  my $list7 = Email::MIME::Header::AddressList-&gt;from_mime_string('Name1 &lt;address1@host.com&gt;', '=?UTF-8?B?TmFtZTIg4pi6?= &lt;address2@host.com&gt;', 'undisclosed-recipients:;');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements object representation for the list of the Email::Address::XS objects. It provides methods for RFC 2047 &lt;https://tools.ietf.org/html/rfc2047&gt; MIME encoding and decoding suitable for RFC 2822 &lt;https://tools.ietf.org/html/rfc2822&gt; address-list structure.</p> <h3>EXPORT</h3>
<p>None</p> <h3>Class Methods</h3>
<dl> 
<dt>new_empty</dt> 
<dd>Construct new empty &quot;Email::MIME::Header::AddressList&quot; object.</dd> 
<dt>new</dt> 
<dd>Construct new &quot;Email::MIME::Header::AddressList&quot; object from list of Email::Address::XS objects.</dd> 
<dt>new_groups</dt> 
<dd>Construct new &quot;Email::MIME::Header::AddressList&quot; object from named groups of Email::Address::XS objects.</dd> 
<dt>new_mime_groups</dt> 
<dd>Like &quot;new_groups&quot; but in this method group names and objects properties are expected to be already MIME encoded, thus ASCII strings.</dd> 
<dt>from_string</dt> 
<dd>Construct new &quot;Email::MIME::Header::AddressList&quot; object from input string arguments. Calls Email::Address::XS::parse_email_groups.</dd> 
<dt>from_mime_string</dt> 
<dd>Like &quot;from_string&quot; but input string arguments are expected to be already MIME encoded.</dd>
</dl> <h3>Object Methods</h3>
<dl> 
<dt>as_string</dt> 
<dd>Returns string representation of &quot;Email::MIME::Header::AddressList&quot; object. Calls Email::Address::XS::format_email_groups.</dd> 
<dt>as_mime_string</dt> 
<dd>Like &quot;as_string&quot; but output string will be properly and unambiguously MIME encoded. MIME encoding is done before calling Email::Address::XS::format_email_groups.</dd> 
<dt>first_address</dt> 
<dd>Returns first Email::Address::XS object.</dd> 
<dt>addresses</dt> 
<dd>Returns list of all Email::Address::XS objects.</dd> 
<dt>groups</dt> 
<dd>Like &quot;addresses&quot; but returns objects with named groups.</dd> 
<dt>append_addresses</dt> 
<dd>Append Email::Address::XS objects.</dd> 
<dt>append_groups</dt> 
<dd>Like &quot;append_addresses&quot; but arguments are pairs of name of group and array reference of Email::Address::XS objects.</dd>
</dl> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>RFC 2047 &lt;https://tools.ietf.org/html/rfc2047&gt;, RFC 2822 &lt;https://tools.ietf.org/html/rfc2822&gt;, Email::MIME, Email::Address::XS</p> <h2>AUTHOR</h2>
<p>Pali &lt;pali@cpan.org&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Casey West &lt;casey@geeknest.com&gt;</li> <li>Simon Cozens &lt;simon@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Simon Cozens and Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
