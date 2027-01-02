---
title: "Rose::DB::Object::MakeMethods::Pg(3)"
name: "rose-db-object-makemethods-pg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-makemethods-pg/"
description: "Rose::DB::Object::MakeMethods::Pg – Create PostgreSQL-specific object methods for Rose::DB::Object-derived objects."
---

<p>Rose::DB::Object::MakeMethods::Pg – Create PostgreSQL-specific object methods for Rose::DB::Object-derived objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyDBObject;
  our @ISA = qw(Rose::DB::Object);
  use Rose::DB::Object::MakeMethods::Pg
  (
    chkpass =&gt; 
    [
      'password',
      'secret' =&gt; 
      {
        encrypted_suffix =&gt; '_mangled',
        cmp_suffix       =&gt; '_equals',
      },
    ],
  );
  ...
  $o = MyDBObject-&gt;new(...);
  $o-&gt;password('foobar');
  # Something like: ":vOR7BujbRZSLM" (varies based on salt used)
  print $o-&gt;password_encrypted;
  print $o-&gt;password; # "foobar"
  print "ok" if($o-&gt;password_is('foobar'); # "ok"
  $o-&gt;secret('baz');
  # Something like: ":jqROBZMqtWGJE" (varies based on salt used)
  print $o-&gt;secret_mangled;
  print $o-&gt;secret; # "baz"
  print "ok" if($o-&gt;secret_equals('baz'); # "ok"</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Object::MakeMethods::Pg&quot; creates methods that deal with data types that are specific to the PostgreSQL database server. It inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below.</p>
<p>All method types defined by this module are designed to work with objects that are subclasses of (or otherwise conform to the interface of) Rose::DB::Object. In particular, the object is expected to have a &quot;db&quot; method that returns a Rose::DB-derived object. See the Rose::DB::Object documentation for more details.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>chkpass</b></dt> 
<dd>Create a family methods for handling PostgreSQL's &quot;CHKPASS&quot; data type. This data type is not installed by default, but is included in the standard PostgreSQL source code distribution (in the &quot;contrib&quot; directory). From the README file for CHKPASS: <p>&quot;Chkpass is a password type that is automatically checked and converted upon entry. It is stored encrypted. To compare, simply compare against a clear text password and the comparison function will encrypt it before comparing.</p> <p>If you precede the string with a colon, the encryption and checking are skipped so that you can enter existing passwords into the field.</p> <p>On output, a colon is prepended. This makes it possible to dump and reload passwords without re-encrypting them. If you want the password (encrypted) without the colon then use the <b>raw()</b> function. This allows you to use the type with things like Apache's Auth_PostgreSQL module.&quot;</p> <p>This data type is very handy for storing encrypted values such as passwords while still retaining the ability to perform SELECTs and such using unencrypted values in comparisons. For example, the query</p>  <pre>    SELECT * FROM users WHERE password = 'foobar'
    </pre> <p>will actually find all the users whose passwords are &quot;foobar&quot;, even though all the passwords are encrypted in the database.</p> </dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;cmp_suffix&quot;</dt> 
<dd>The string appended to the default method name to form the name of the comparison method. Defaults to &quot;_is&quot;.</dd> 
<dt>&quot;encrypted_suffix&quot;</dt> 
<dd>The string appended to the default method name to form the name of the get/set method that handles the encrypted version of the CHKPASS value. Defaults to &quot;_encrypted&quot;.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of the unencrypted value. Defaults to the name of the method. <p>The encrypted value is stored in a hash key with the same name, but with &quot;encrypted_suffix&quot; appended.</p> </dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a family of methods for handling PostgreSQL's &quot;CHKPASS&quot; data type. The methods are:</dd>
</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>The get/set method for the unencrypted value. (This method uses the default method name.) If called with no arguments, the unencrypted value is returned, if it is known. If not, undef is returned. <p>If passed an argument that begins with &quot;:&quot;, it is assumed to be an encrypted value and is stored as such. Undef is returned, since it is not feasible to determine the unencrypted value based on the encrypted value.</p> <p>If passed an argument that does not begin with &quot;:&quot;, it is taken as the unencrypted value. The value is encrypted using Perl's crypt() function paired with a randomly selected salt, and the unencrypted value is returned.</p> </dd> 
<dt>&quot;encrypted&quot;</dt> 
<dd>The get/set method for the encrypted value. The method name will be formed by concatenating the &quot;default&quot; method name (above) and the value of the &quot;encrypted_suffix&quot; option. <p>If called with no arguments, the encrypted value is returned, if it is known. If not, undef is returned.</p> <p>If passed an argument that begins with &quot;:&quot;, it is assumed to be an encrypted value and is stored as such. The unencrypted value is set to undef, since it is not feasible to determine the unencrypted value based on the encrypted value. The encrypted value is returned.</p> <p>If passed an argument that does not begin with &quot;:&quot;, it is taken as the unencrypted value. The value is encrypted using Perl's crypt() function paired with a randomly selected salt, and the encrypted value is returned.</p> </dd> 
<dt>&quot;comparison&quot;</dt> 
<dd>This method compares its argument to the unencrypted value and returns true if the two values are identical (string comparison), false if they are not, and undef if both the encrypted and unencrypted values are undefined.</dd>
</dl>  
<dl> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method for PostgreSQL's &quot;CHKPASS&quot; data type. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for PostgreSQL's &quot;CHKPASS&quot; data type. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed.</dd>
</dl> <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Pg
    (
      chkpass =&gt; 
      [
        'password',
        'get_password' =&gt; { interface =&gt; 'get', hash_key =&gt; 'password' },
        'set_password' =&gt; { interface =&gt; 'set', hash_key =&gt; 'password' },
        'secret' =&gt; 
        {
          encrypted_suffix =&gt; '_mangled',
          cmp_suffix       =&gt; '_equals',
        },
      ],
    );
    ...
    $o = MyDBObject-&gt;new(...);
    $o-&gt;set_password('blah');
    $o-&gt;password('foobar');
    # Something like: &quot;:vOR7BujbRZSLM&quot; (varies based on salt used)
    print $o-&gt;password_encrypted;
    print $o-&gt;get_password; # &quot;foobar&quot;
    print $o-&gt;password;     # &quot;foobar&quot;
    print &quot;ok&quot; if($o-&gt;password_is('foobar'); # &quot;ok&quot;
    $o-&gt;secret('baz');
    # Something like: &quot;:jqROBZMqtWGJE&quot; (varies based on salt used)
    print $o-&gt;secret_mangled;
    print $o-&gt;secret; # &quot;baz&quot;
    print &quot;ok&quot; if($o-&gt;secret_equals('baz'); # &quot;ok&quot;
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
