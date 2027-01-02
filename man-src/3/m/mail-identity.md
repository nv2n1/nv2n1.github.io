---
title: "Mail::Identity(3)"
name: "mail-identity"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-identity/"
description: "Mail::Identity – an e-mail role"
---

<p>Mail::Identity – an e-mail role</p> <h2>INHERITANCE</h2>
<pre> Mail::Identity
   is a User::Identity::Item
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity;
  use Mail::Identity;
  my $me   = User::Identity-&gt;new(...);
  my $addr = Mail::Identity-&gt;new(address =&gt; 'x@y');
  $me-&gt;add(email =&gt; $addr);
  # Simpler
  use User::Identity;
  my $me   = User::Identity-&gt;new(...);
  my $addr = $me-&gt;add(email =&gt; 'x@y');
  my $addr = $me-&gt;add(email =&gt; 'home', address =&gt; 'x@y');
  # Conversion
  my $ma   = Mail::Address-&gt;new(...);
  my $mi   = Mail::Identity-&gt;coerce($ma);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Mail::Identity&quot; object contains the description of role played by a human when sending e-mail. Most people have more than one role these days: for instance, a private and a company role with different e-mail addresses.</p>
<p>An &quot;Mail::Identity&quot; object combines an e-mail address, user description (&quot;phrase&quot;), a signature, pgp-key, and so on. All fields are optional, and some fields are smart. One such set of data represents one role. &quot;Mail::Identity&quot; is therefore the smart cousine of the Mail::Address object.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Item.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Item.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Item.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>   <pre> -Option      --Defined in          --Default
  address                             &lt;usernameP&lt;@domain&gt; or name&gt;
  charset                             &lt;user's charset&gt;
  comment                             &lt;user's fullname if phrase is different&gt;
  description   User::Identity::Item  undef
  domain                              &lt;from email or localhost&gt;
  language                            &lt;from user&gt;
  location                            &lt;random user's location&gt;
  name          User::Identity::Item  &lt;phrase or user's fullName&gt;
  organization                        &lt;location's organization&gt;
  parent        User::Identity::Item  undef
  pgp_key                             undef
  phrase                              &lt;user's fullName&gt;
  signature                           undef
  username                            &lt;from address or user's nickname&gt;
    </pre> </dd>
</dl> <dl> 
<dt>address =&gt; STRING</dt> 
<dd>The e-mail address is constructed from the username/domain, but when both do not exist, the name is taken.</dd> 
<dt>charset =&gt; STRING</dt> 
 
<dt>comment =&gt; STRING</dt> 
 
<dt>description =&gt; STRING</dt> 
 
<dt>domain =&gt; STRING</dt> 
 
<dt>language =&gt; STRING</dt> 
 
<dt>location =&gt; $name|OBJECT</dt> 
<dd>The user's location which relates to this mail identity. This can be specified as location $name (which will be looked-up when needed), or as User::Identity::Location object.</dd> 
<dt>name =&gt; STRING</dt> 
 
<dt>organization =&gt; STRING</dt> 
<dd>Usually defined for e-mail addresses which are used by a company or other organization, but less common for personal addresses. This value will be used to fill the &quot;Organization&quot; header field of messages.</dd> 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>pgp_key =&gt; STRING|FILENAME</dt> 
 
<dt>phrase =&gt; STRING</dt> 
 
<dt>signature =&gt; STRING</dt> 
 
<dt>username =&gt; STRING</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>address</b>()</dt> 
<dd>Returns the e-mail address for this role. If none was specified, it will be constructed from the username and domain. If those are not present as well, then the <b>name()</b> is used when it contains a &quot;@&quot;, else the user's nickname is taken.</dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Returns the character set used in comment and phrase. When set to &quot;undef&quot;, the strings (are already encoded to) contain only ASCII characters. This defaults to the value of the user's charset, if a user is defined.</dd> 
<dt>$obj-&gt;<b>comment</b>( [STRING] )</dt> 
<dd>E-mail address -when included in message MIME headers- can contain a comment. The RFCs advice not to store useful information in these comments, but it you really want to, you can do it. The comment defaults to the user's fullname if the phrase is not the fullname and there is a user defined. <p>Comments will be enclosed in parenthesis when used. Parenthesis (matching) or non-matching) which are already in the string will carefully escaped when needed. You do not need to worry.</p> </dd> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>domain</b>()</dt> 
<dd>The domain is the part of the e-mail address after the &quot;@&quot;-sign. When this is not defined, it can be deducted from the email address (see <b>address()</b>). If nothing is known, &quot;localhost&quot; is returned.</dd> 
<dt>$obj-&gt;<b>language</b>()</dt> 
<dd>Returns the language which is used for the description fields of this e-mail address, which defaults to the user's language.</dd> 
<dt>$obj-&gt;<b>location</b>()</dt> 
<dd>Returns the object which describes to which location this mail address relates. The location may be used to find the name of the organization involved, or to create a signature. If no location is specified, but a user is defined which has locations, one of those is randomly chosen.</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>Returns the organization which relates to this e-mail identity. If not explicitly specified, it is tried to be found via the location.</dd> 
<dt>$obj-&gt;<b>phrase</b>()</dt> 
<dd>The phrase is used in an e-mail address to explain who is sending the message. This usually is the fullname (the user's fullname is used by default), description of your function (Webmaster), or any other text. <p>When an email string is produced, the phase will be quoted if needed. Quotes which are within the string will automatically be escaped, so you do no need to worry: input cannot break the outcome!</p> </dd> 
<dt>$obj-&gt;<b>username</b>()</dt> 
<dd>Returns the username of this e-mail address. If none is specified, first it is tried to extract it from the specified e-mail address. If there is also no username in the e-mail address, the user identity's nickname is taken.</dd>
</dl> <h3>Collections</h3>
<p>Extends &quot;Collections&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>($collection, $role)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>addCollection</b>( $object | &lt;[$type], %options&gt; )</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>collection</b>($name)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>parent</b>( [$parent] )</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>removeCollection</b>($object|$name)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$any-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>user</b>()</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd>
</dl> <h3>Searching</h3>
<p>Extends &quot;Searching&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>find</b>($collection, $role)</dt> 
<dd>Inherited, see &quot;Searching&quot; in User::Identity::Item</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: nvalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of User-Identity version 4.00, built on December 12, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2003-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
