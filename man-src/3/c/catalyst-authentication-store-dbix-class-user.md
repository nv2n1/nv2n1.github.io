---
title: "Catalyst::Authentication::Store::DBIx::Class::User(3)"
name: "catalyst-authentication-store-dbix-class-user"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store-dbix-class-user/"
description: "Catalyst::Authentication::Store::DBIx::Class::User – The backing user class for the Catalyst::Authentication::Store::DBIx::Class storage module."
---

<p>Catalyst::Authentication::Store::DBIx::Class::User – The backing user class for the Catalyst::Authentication::Store::DBIx::Class storage module.</p> <h2>VERSION</h2>
<p>This documentation refers to version 0.1506.</p> <h2>SYNOPSIS</h2>
<p>Internal - not used directly, please see Catalyst::Authentication::Store::DBIx::Class for details on how to use this module. If you need more information than is present there, read the source.</p><h2>DESCRIPTION</h2>
<p>The Catalyst::Authentication::Store::DBIx::Class::User class implements user storage connected to an underlying DBIx::Class schema object.</p> <h2>SUBROUTINES / METHODS</h2> <h3>new</h3>
<p>Constructor.</p> <h3>load ( $authinfo, $c )</h3>
<p>Retrieves a user from storage using the information provided in $authinfo.</p> <h3>supported_features</h3>
<p>Indicates the features supported by this class. These are currently Roles and Session.</p> <h3>roles</h3>
<p>Returns an array of roles associated with this user, if roles are configured for this user class.</p> <h3>for_session</h3>
<p>Returns a serialized user for storage in the session.</p> <h3>from_session</h3>
<p>Revives a serialized user from storage in the session.</p> <h3>get ( $fieldname )</h3>
<p>Returns the value of $fieldname for the user in question. Roughly translates to a call to the DBIx::Class::Row's get_column( $fieldname ) routine.</p> <h3>get_object</h3>
<p>Retrieves the DBIx::Class object that corresponds to this user</p> <h3>obj (method)</h3>
<p>Synonym for get_object</p> <h3>auto_create</h3>
<p>This is called when the auto_create_user option is turned on in Catalyst::Plugin::Authentication and a user matching the authinfo provided is not found. By default, this will call the &quot;auto_create()&quot; method of the resultset associated with this object. It is up to you to implement that method.</p> <h3>auto_update</h3>
<p>This is called when the auto_update_user option is turned on in Catalyst::Plugin::Authentication. Note that by default the DBIx::Class store uses every field in the authinfo hash to match the user. This means any information you provide with the intent to update must be ignored during the user search process. Otherwise the information will most likely cause the user record to not be found. To ignore fields in the search process, you have to add the fields you wish to update to the 'ignore_fields_in_find' authinfo element. Alternately, you can use one of the advanced row retrieval methods (searchargs or resultset).</p>
<p>By default, auto_update will call the &quot;auto_update()&quot; method of the DBIx::Class::Row object associated with the user. It is up to you to implement that method (probably in your schema file)</p> <h3>AUTOLOAD</h3>
<p>Delegates method calls to the underlying user row.</p> <h3>can</h3>
<p>Delegates handling of the &quot;can&quot; method to the underlying user row.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None known currently, please email the author if you find any.</p> <h2>AUTHOR</h2>
<p>Jason Kuri (jayk@cpan.org)</p> <h2>CONTRIBUTORS</h2>
<p>Matt S Trout (mst) &lt;mst@shadowcat.co.uk&gt;</p>
<p>(fixes wrt can/AUTOLOAD sponsored by &lt;http://reask.com/&gt;)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2007-2010 the aforementioned authors. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
