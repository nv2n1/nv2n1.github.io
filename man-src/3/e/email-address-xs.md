---
title: "Email::Address::XS(3)"
name: "email-address-xs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-address-xs/"
description: "Email::Address::XS – Parse and format RFC 5322 email addresses and groups"
---

<p>Email::Address::XS – Parse and format RFC 5322 email addresses and groups</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Address::XS;
  my $winstons_address = Email::Address::XS-&gt;new(phrase =&gt; 'Winston Smith', user =&gt; 'winston.smith', host =&gt; 'recdep.minitrue', comment =&gt; 'Records Department');
  print $winstons_address-&gt;address();
  # winston.smith@recdep.minitrue
  my $julias_address = Email::Address::XS-&gt;new('Julia', 'julia@ficdep.minitrue');
  print $julias_address-&gt;format();
  # Julia &lt;julia@ficdep.minitrue&gt;
  my $users_address = Email::Address::XS-&gt;parse('user &lt;user@oceania&gt;');
  print $users_address-&gt;host();
  # oceania
  my $goldsteins_address = Email::Address::XS-&gt;parse_bare_address('goldstein@brotherhood.oceania');
  print $goldsteins_address-&gt;user();
  # goldstein
  my @addresses = Email::Address::XS-&gt;parse('"Winston Smith" &lt;winston.smith@recdep.minitrue&gt; (Records Department), Julia &lt;julia@ficdep.minitrue&gt;');
  # ($winstons_address, $julias_address)
  use Email::Address::XS qw(format_email_addresses format_email_groups parse_email_addresses parse_email_groups);
  my $addresses_string = format_email_addresses($winstons_address, $julias_address, $users_address);
  # "Winston Smith" &lt;winston.smith@recdep.minitrue&gt; (Records Department), Julia &lt;julia@ficdep.minitrue&gt;, user &lt;user@oceania&gt;
  my @addresses = map { $_-&gt;address() } parse_email_addresses($addresses_string);
  # ('winston.smith@recdep.minitrue', 'julia@ficdep.minitrue', 'user@oceania')
  my $groups_string = format_email_groups('Brotherhood' =&gt; [ $winstons_address, $julias_address ], undef() =&gt; [ $users_address ]);
  # Brotherhood: "Winston Smith" &lt;winston.smith@recdep.minitrue&gt; (Records Department), Julia &lt;julia@ficdep.minitrue&gt;;, user &lt;user@oceania&gt;
  my @groups = parse_email_groups($groups_string);
  # ('Brotherhood' =&gt; [ $winstons_address, $julias_address ], undef() =&gt; [ $users_address ])
  use Email::Address::XS qw(compose_address split_address);
  my ($user, $host) = split_address('julia(outer party)@ficdep.minitrue');
  # ('julia', 'ficdep.minitrue')
  my $string = compose_address('charrington"@"shop', 'thought.police.oceania');
  # "charrington\"@\"shop"@thought.police.oceania</code></pre><h2>DESCRIPTION</h2>
<p>This module implements RFC 5322 &lt;https://tools.ietf.org/html/rfc5322&gt; parser and formatter of email addresses and groups. It parses an input string from email headers which contain a list of email addresses or a groups of email addresses (like From, To, Cc, Bcc, Reply-To, Sender, ...). Also it can generate a string value for those headers from a list of email addresses objects. Module is backward compatible with RFC 2822 &lt;https://tools.ietf.org/html/rfc2822&gt; and RFC 822 &lt;https://tools.ietf.org/html/rfc822&gt;.</p>
<p>Parser and formatter functionality is implemented in XS and uses shared code from Dovecot IMAP server.</p>
<p>It is a drop-in replacement for the Email::Address module which has several security issues. E.g. issue CVE-2015-7686 (Algorithmic complexity vulnerability) &lt;https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-7686&gt;, which allows remote attackers to cause denial of service, is still present in Email::Address version 1.908.</p>
<p>Email::Address::XS module was created to finally fix CVE-2015-7686.</p>
<p>Existing applications that use Email::Address module could be easily switched to Email::Address::XS module. In most cases only changing &quot;use Email::Address&quot; to &quot;use Email::Address::XS&quot; and replacing every &quot;Email::Address&quot; occurrence with &quot;Email::Address::XS&quot; is sufficient.</p>
<p>So unlike Email::Address, this module does not use regular expressions for parsing but instead native XS implementation parses input string sequentially according to RFC 5322 grammar.</p>
<p>Additionally it has support also for named groups and so can be use instead of the Email::Address::List module.</p>
<p>If you are looking for the module which provides object representation for the list of email addresses suitable for the MIME email headers, see Email::MIME::Header::AddressList.</p> <h3>EXPORT</h3>
<p>None by default. Exportable functions are: &quot;parse_email_addresses&quot;, &quot;parse_email_groups&quot;, &quot;format_email_addresses&quot;, &quot;format_email_groups&quot;, &quot;compose_address&quot;, &quot;split_address&quot;.</p> <h3>Exportable Functions</h3>
<dl> 
<dt>format_email_addresses</dt> 
<dd> <pre>  use Email::Address::XS qw(format_email_addresses);
  my $winstons_address = Email::Address::XS-&gt;new(phrase =&gt; 'Winston Smith', address =&gt; 'winston@recdep.minitrue');
  my $julias_address = Email::Address::XS-&gt;new(phrase =&gt; 'Julia', address =&gt; 'julia@ficdep.minitrue');
  my @addresses = ($winstons_address, $julias_address);
  my $string = format_email_addresses(@addresses);
  print $string;
  # &quot;Winston Smith&quot; &lt;winston@recdep.minitrue&gt;, Julia &lt;julia@ficdep.minitrue&gt;
    </pre> <p>Takes a list of email address objects and returns one formatted string of those email addresses.</p> </dd> 
<dt>format_email_groups</dt> 
<dd> <pre>  use Email::Address::XS qw(format_email_groups);
  my $winstons_address = Email::Address::XS-&gt;new(phrase =&gt; 'Winston Smith', user =&gt; 'winston.smith', host =&gt; 'recdep.minitrue');
  my $julias_address = Email::Address::XS-&gt;new('Julia', 'julia@ficdep.minitrue');
  my $users_address = Email::Address::XS-&gt;new(address =&gt; 'user@oceania');
  my $groups_string = format_email_groups('Brotherhood' =&gt; [ $winstons_address, $julias_address ], undef() =&gt; [ $users_address ]);
  print $groups_string;
  # Brotherhood: &quot;Winston Smith&quot; &lt;winston.smith@recdep.minitrue&gt;, Julia &lt;julia@ficdep.minitrue&gt;;, user@oceania
  my $undisclosed_string = format_email_groups('undisclosed-recipients' =&gt; []);
  print $undisclosed_string;
  # undisclosed-recipients:;
    </pre> <p>Like &quot;format_email_addresses&quot; but this method takes pairs which consist of a group display name and a reference to address list. If a group is not undef then address list is formatted inside named group.</p> </dd> 
<dt>parse_email_addresses</dt> 
<dd> <pre>  use Email::Address::XS qw(parse_email_addresses);
  my $string = '&quot;Winston Smith&quot; &lt;winston.smith@recdep.minitrue&gt;, Julia &lt;julia@ficdep.minitrue&gt;, user@oceania';
  my @addresses = parse_email_addresses($string);
  # @addresses now contains three Email::Address::XS objects, one for each address
    </pre> <p>Parses an input string and returns a list of Email::Address::XS objects. Optional second string argument specifies class name for blessing new objects.</p> </dd> 
<dt>parse_email_groups</dt> 
<dd> <pre>  use Email::Address::XS qw(parse_email_groups);
  my $string = 'Brotherhood: &quot;Winston Smith&quot; &lt;winston.smith@recdep.minitrue&gt;, Julia &lt;julia@ficdep.minitrue&gt;;, user@oceania, undisclosed-recipients:;';
  my @groups = parse_email_groups($string);
  # @groups now contains list ('Brotherhood' =&gt; [ $winstons_object, $julias_object ], undef() =&gt; [ $users_object ], 'undisclosed-recipients' =&gt; [])
    </pre> <p>Like &quot;parse_email_addresses&quot; but this function returns a list of pairs: a group display name and a reference to a list of addresses which belongs to that named group. An undef value for a group means that a following list of addresses is not inside any named group. An output is in a same format as a input for the function &quot;format_email_groups&quot;. This function preserves order of groups and does not do any de-duplication or merging.</p> </dd> 
<dt>compose_address</dt> 
<dd> <pre>  use Email::Address::XS qw(compose_address);
  my $string_address = compose_address($user, $host);
    </pre> <p>Takes an unescaped user part and unescaped host part of an address and returns escaped address.</p> <p>Available since version 1.01.</p> </dd> 
<dt>split_address</dt> 
<dd> <pre>  use Email::Address::XS qw(split_address);
  my ($user, $host) = split_address($string_address);
    </pre> <p>Takes an escaped address and split it into pair of unescaped user part and unescaped host part of address. If splitting input address into these two parts is not possible then this function returns pair of undefs.</p> <p>Available since version 1.01.</p> </dd>
</dl> <h3>Class Methods</h3>
<dl> 
<dt>new</dt> 
<dd> <pre>  my $empty_address = Email::Address::XS-&gt;new();
  my $winstons_address = Email::Address::XS-&gt;new(phrase =&gt; 'Winston Smith', user =&gt; 'winston.smith', host =&gt; 'recdep.minitrue', comment =&gt; 'Records Department');
  my $julias_address = Email::Address::XS-&gt;new('Julia', 'julia@ficdep.minitrue');
  my $users_address = Email::Address::XS-&gt;new(address =&gt; 'user@oceania');
  my $only_name = Email::Address::XS-&gt;new(phrase =&gt; 'Name');
  my $copy_of_winstons_address = Email::Address::XS-&gt;new(copy =&gt; $winstons_address);
    </pre> <p>Constructs and returns a new &quot;Email::Address::XS&quot; object. Takes named list of arguments: phrase, address, user, host, comment and copy. An argument address takes precedence over user and host.</p> <p>When an argument copy is specified then it is expected an Email::Address::XS object and a cloned copy of that object is returned. All other parameters are ignored.</p> <p>Old syntax from the Email::Address module is supported too. Takes one to four positional arguments: phrase, address comment, and original string. Passing an argument original is deprecated, ignored and throws a warning.</p> </dd> 
<dt>parse</dt> 
<dd> <pre>  my $winstons_address = Email::Address::XS-&gt;parse('&quot;Winston Smith&quot; &lt;winston.smith@recdep.minitrue&gt; (Records Department)');
  my @users_addresses = Email::Address::XS-&gt;parse('user1@oceania, user2@oceania');
    </pre> <p>Parses an input string and returns a list of an Email::Address::XS objects. Same as the function &quot;parse_email_addresses&quot; but this one is class method.</p> <p>In scalar context this function returns just first parsed object. If more then one object was parsed then &quot;is_valid&quot; method on returned object returns false. If no object was parsed then empty Email::Address::XS object is returned.</p> <p>Prior to version 1.01 return value in scalar context is undef when no object was parsed.</p> </dd> 
<dt>parse_bare_address</dt> 
<dd> <pre>  my $winstons_address = Email::Address::XS-&gt;parse_bare_address('winston.smith@recdep.minitrue');
    </pre> <p>Parses an input string as one bare email address (addr spec) which does not allow phrase part or angle brackets around email address and returns an Email::Address::XS object. It is just a wrapper around &quot;address&quot; method. Method &quot;is_valid&quot; can be used to check if parsing was successful.</p> <p>Available since version 1.01.</p> </dd>
</dl> <h3>Object Methods</h3>
<dl> 
<dt>format</dt> 
<dd> <pre>  my $string = $address-&gt;format();
    </pre> <p>Returns formatted Email::Address::XS object as a string. This method throws a warning when &quot;user&quot; or &quot;host&quot; part of the email address is invalid or empty string.</p> </dd> 
<dt>is_valid</dt> 
<dd> <pre>  my $is_valid = $address-&gt;is_valid();
    </pre> <p>Returns true if the parse function or method which created this Email::Address::XS object had not received any syntax error on input string and also that &quot;user&quot; and &quot;host&quot; part of the email address are not empty strings.</p> <p>Thus this function can be used for checking if Email::Address::XS object is valid before calling &quot;format&quot; method on it.</p> <p>Available since version 1.01.</p> </dd> 
<dt>phrase</dt> 
<dd> <pre>  my $phrase = $address-&gt;phrase();
  $address-&gt;phrase('Winston Smith');
    </pre> <p>Accessor and mutator for the phrase (display name).</p> </dd> 
<dt>user</dt> 
<dd> <pre>  my $user = $address-&gt;user();
  $address-&gt;user('winston.smith');
    </pre> <p>Accessor and mutator for the unescaped user (local/mailbox) part of an address.</p> </dd> 
<dt>host</dt> 
<dd> <pre>  my $host = $address-&gt;host();
  $address-&gt;host('recdep.minitrue');
    </pre> <p>Accessor and mutator for the unescaped host (domain) part of an address.</p> <p>Since version 1.03 this method checks if setting a new value is syntactically valid. If not undef is set and returned.</p> </dd> 
<dt>address</dt> 
<dd> <pre>  my $string_address = $address-&gt;address();
  $address-&gt;address('winston.smith@recdep.minitrue');
    </pre> <p>Accessor and mutator for the escaped address (addr spec).</p> <p>Internally this module stores a user and a host part of an address separately. Function &quot;compose_address&quot; is used for composing full address and function &quot;split_address&quot; for splitting into a user and a host parts. If splitting new address into these two parts is not possible then this method returns undef and sets both parts to undef.</p> </dd> 
<dt>comment</dt> 
<dd> <pre>  my $comment = $address-&gt;comment();
  $address-&gt;comment('Records Department');
    </pre> <p>Accessor and mutator for the comment which is formatted after an address. A comment can contain another nested comments in round brackets. When setting new comment this method check if brackets are balanced. If not undef is set and returned.</p> </dd> 
<dt>name</dt> 
<dd> <pre>  my $name = $address-&gt;name();
    </pre> <p>This method tries to return a name which belongs to the address. It returns either &quot;phrase&quot; or &quot;comment&quot; or &quot;user&quot; part of the address or empty string (first defined value in this order). But it never returns undef.</p> </dd> 
<dt>as_string</dt> 
<dd> <pre>  my $address = Email::Address::XS-&gt;new(phrase =&gt; 'Winston Smith', address =&gt; 'winston.smith@recdep.minitrue');
  my $stringified = $address-&gt;as_string();
    </pre> <p>This method is used for object stringification. It returns string representation of object. By default object is stringified to &quot;format&quot;.</p> <p>Available since version 1.01.</p> </dd> 
<dt>original</dt> 
<dd> <pre>  my $address = Email::Address::XS-&gt;parse('(Winston) &quot;Smith&quot;   &lt;winston.smith@recdep.minitrue&gt; (Minitrue)');
  my $original = $address-&gt;original();
  # (Winston) &quot;Smith&quot;   &lt;winston.smith@recdep.minitrue&gt; (Minitrue)
  my $format = $address-&gt;format();
  # Smith &lt;winston.smith@recdep.minitrue&gt; (Minitrue)
    </pre> <p>This method returns original part of the string which was used for parsing current Email::Address::XS object. If object was not created by parsing input string, then this method returns undef.</p> <p>Note that &quot;format&quot; method does not have to return same original string.</p> <p>Available since version 1.01.</p> </dd>
</dl> <h3>Overloaded Operators</h3>
<dl> 
<dt>stringify</dt> 
<dd> <pre>  my $address = Email::Address::XS-&gt;new(phrase =&gt; 'Winston Smith', address =&gt; 'winston.smith@recdep.minitrue');
  print &quot;Winston's address is $address.&quot;;
  # Winston's address is &quot;Winston Smith&quot; &lt;winston.smith@recdep.minitrue&gt;.
    </pre> <p>Stringification is done by method &quot;as_string&quot;.</p> </dd>
</dl> <h3>Deprecated Functions and Variables</h3>
<p>For compatibility with the Email::Address module there are defined some deprecated functions and variables. Do not use them in new code. Their usage throws warnings.</p>
<p>Altering deprecated variable $Email::Address::XS::STRINGIFY changes method which is called for objects stringification.</p>
<p>Deprecated cache functions &quot;purge_cache&quot;, &quot;disable_cache&quot; and &quot;enable_cache&quot; are noop and do nothing.</p> <h2>SEE ALSO</h2>
<p>RFC 822 &lt;https://tools.ietf.org/html/rfc822&gt;, RFC 2822 &lt;https://tools.ietf.org/html/rfc2822&gt;, RFC 5322 &lt;https://tools.ietf.org/html/rfc5322&gt;, Email::MIME::Header::AddressList, Email::Address, Email::Address::List, Email::AddressParser</p> <h2>AUTHOR</h2>
<p>Pali &lt;pali@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2018 by Pali &lt;pali@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.6.0 or, at your option, any later version of Perl 5 you may have available.</p>
<p>Dovecot parser is licensed under The MIT License and copyrighted by Dovecot authors.</p>
