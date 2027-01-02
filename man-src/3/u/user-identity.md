---
title: "User::Identity(3)"
name: "user-identity"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity/"
description: "User::Identity – maintain info about a physical person"
---

<p>User::Identity – maintain info about a physical person</p> <h2>INHERITANCE</h2>
<pre> User::Identity
   is a User::Identity::Item
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity;
  my $me = User::Identity-&gt;new(
    'john',
    firstname =&gt; 'John',
    surname   =&gt; 'Doe'
   );
  print $me-&gt;fullName  # prints "John Doe"
  print $me;           # same</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;User-Identity&quot; distribution is created to maintain a set of informational objects which are related to one user. The &quot;User::Identity&quot; module tries to be smart providing defaults, conversions and often required combinations.</p>
<p><b>Be aware:</b> This module versions 4.0 and up is not fully compatible with older releases: mainly the exception handling has changed. When you need to upgrade, please read the wiki &lt;https://github.com/markov2/perl5-Mail-Box/wiki/&gt;. <b>Version 3 is still maintained</b> and may see new releases as well.</p>
<p>The identities are not implementing any kind of storage, and can therefore be created by any simple or complex Perl program. This way, it is more flexible than an XML file to store the data. For instance, you can decide to store the data with Data::Dumper, Storable, DBI, AddressBook or whatever. Extension to simplify this task are still to be developed.</p>
<p>If you need more kinds of user information, then please contact the module author.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Item.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>When an &quot;User::Identity&quot; is used as string, it is automatically translated into the <b>fullName()</b> of the user involved. <p>» example:</p>  <pre>  my $me = User::Identity-&gt;new(...)
  print $me;          # same as  print $me-&gt;fullName
  print &quot;I am $me\n&quot;; # also stringification
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Item.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Item.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>Create a new user identity, which will contain all data related to a single physical human being. Most user data can only be specified at object construction, because they should never change. A $name may be specified as first argument, but also as option, one way or the other is required.  <pre> -Option     --Defined in          --Default
  birth                              undef
  charset                            $ENV{LC_CTYPE}
  courtesy                           undef
  description  User::Identity::Item  undef
  firstname                          undef
  formal_name                        undef
  full_name                          undef
  gender                             undef
  initials                           undef
  language                           'en'
  name         User::Identity::Item  &lt;required&gt;
  nickname                           undef
  parent       User::Identity::Item  undef
  prefix                             undef
  surname                            undef
  titles                             undef
    </pre> </dd>
</dl> <dl> 
<dt>birth =&gt; DATE</dt> 
 
<dt>charset =&gt; STRING</dt> 
 
<dt>courtesy =&gt; STRING</dt> 
 
<dt>description =&gt; STRING</dt> 
 
<dt>firstname =&gt; STRING</dt> 
 
<dt>formal_name =&gt; STRING</dt> 
 
<dt>full_name =&gt; STRING</dt> 
 
<dt>gender =&gt; STRING</dt> 
 
<dt>initials =&gt; STRING</dt> 
 
<dt>language =&gt; STRING</dt> 
 
<dt>name =&gt; STRING</dt> 
 
<dt>nickname =&gt; STRING</dt> 
 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>prefix =&gt; STRING</dt> 
 
<dt>surname =&gt; STRING</dt> 
 
<dt>titles =&gt; STRING</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>age</b>()</dt> 
<dd>Calcuted from the datge of birth to the current moment, as integer. On the birthday, the number is incremented already.</dd> 
<dt>$obj-&gt;<b>birth</b>()</dt> 
<dd>Returns the date in standardized format: YYYYMMDD, easy to sort and select. This may return &quot;undef&quot;, even if the <b>dateOfBirth()</b> contains a value, simply because the format is not understood. Month or day may contain '00' to indicate that those values are not known.</dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>The user's preferred character set, which defaults to the value of LC_CTYPE environment variable.</dd> 
<dt>$obj-&gt;<b>courtesy</b>()</dt> 
<dd>The courtesy is used to address people in a very formal way. Values are like &quot;Mr.&quot;, &quot;Mrs.&quot;, &quot;Sir&quot;, &quot;Frau&quot;, &quot;Heer&quot;, &quot;de heer&quot;, &quot;mevrouw&quot;. This often provides a way to find the gender of someone addressed.</dd> 
<dt>$obj-&gt;<b>dateOfBirth</b>()</dt> 
<dd>Returns the date of birth, as specified during instantiation.</dd> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>firstname</b>()</dt> 
<dd>Returns the first name of the user. If it is not defined explicitly, it is derived from the nickname, and than capitalized if needed.</dd> 
<dt>$obj-&gt;<b>formalName</b>()</dt> 
<dd>Returns a formal name for the user. If not defined as instantiation parameter (see <b>new()</b>), it is constructed from other available information, which may result in an incorrect or an incomplete name. The result is built from &quot;courtesy initials prefix surname title&quot;.</dd> 
<dt>$obj-&gt;<b>fullName</b>()</dt> 
<dd>If this is not specified as value during object construction, it is guessed based on other known values like &quot;firstname prefix surname&quot;. If a surname is provided without firstname, the nickname is taken as firstname. When a firstname is provided without surname, the nickname is taken as surname. If both are not provided, then the nickname is used as fullname.</dd> 
<dt>$obj-&gt;<b>gender</b>()</dt> 
<dd>Returns the specified gender of the person, as specified during instantiation, which could be like 'Male', 'm', 'homme', 'man'. There is no smart behavior on this: the exact specified value is returned. Methods <b>isMale()</b>, <b>isFemale()</b>, and <b>courtesy()</b> are smart.</dd> 
<dt>$obj-&gt;<b>initials</b>()</dt> 
<dd>The initials, which may be derived from the first letters of the firstname.</dd> 
<dt>$obj-&gt;<b>isFemale</b>()</dt> 
<dd>See <b>isMale()</b>: return &quot;true&quot; if we are sure the user is a woman.</dd> 
<dt>$obj-&gt;<b>isMale</b>()</dt> 
<dd>Returns &quot;true&quot; if we are sure that the user is male. This is specified as gender at instantiation, or derived from the courtesy value. Methods isMale and isFemale are not complementatory: they can both return &quot;false&quot; for the same user, in which case the gender is undertermined.</dd> 
<dt>$obj-&gt;<b>language</b>()</dt> 
<dd>Can contain a list or a single language name, as defined by the RFC Examples are 'en', 'en-GB', 'nl-BE'. The default language is 'en' (English).</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>nickname</b>()</dt> 
<dd>Returns the user's nickname, which could be used as username, e-mail alias, or such. When no nickname was explicitly specified, the name is used.</dd> 
<dt>$obj-&gt;<b>prefix</b>()</dt> 
<dd>The words which are between the firstname (or initials) and the surname.</dd> 
<dt>$obj-&gt;<b>surname</b>()</dt> 
<dd>Returns the surname of person, or &quot;undef&quot; if that is not known.</dd> 
<dt>$obj-&gt;<b>titles</b>()</dt> 
<dd>The titles, degrees in education or of other kind. If these are complex, you may need to specify the formal name of the users as well, because smart formatting probably failes.</dd>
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
