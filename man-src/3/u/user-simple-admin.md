---
title: "User::Simple::Admin(3)"
name: "user-simple-admin"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-simple-admin/"
description: "User::Simple::Admin – User::Simple user administration"
---

<p>User::Simple::Admin – User::Simple user administration</p> <h2>SYNOPSIS</h2>
<pre><code>  $ua = User::Simple::Admin-&gt;new($db, $user_table);
  $ua = User::Simple::Admin-&gt;create_rdbms_db_structure($db, $user_table,
      [$extra_sql]);
  $ua = User::Simple::Admin-&gt;create_plain_db_structure($db, $user_table,
      [$extra_sql]);
  $ok = User::Simple::Admin-&gt;has_db_structure($db, $user_table);
  %users = $ua-&gt;dump_users;
  $id = $ua-&gt;id($login);
  $login = $ua-&gt;login($id);
  $otherattrib = $user-&gt;otherattrib($id);
  $ok = $usr-&gt;set_login($id, $login);
  $ok = $usr-&gt;set_passwd($id, $passwd);
  $ok = $usr-&gt;set_otherattrib($id, $value);
  $ok = $usr-&gt;clear_session($id);
  $id = $ua-&gt;new_user(login =&gt; $login, passwd =&gt; $passwd, 
        [otherattribute =&gt; $otherattribute]);
  $ok = $ua-&gt;remove_user($id);</code></pre><h2>DESCRIPTION</h2>
<p>User::Simple::Admin manages the administrative part of the User::Simple modules - Please check User::Simple for a general overview of these modules and an explanation on what-goes-where.</p>
<p>User::Simple::Admin works as a regular administrator would: The module should be instantiated only once for all of your users' administration, if possible, and not instantiated once for each user (in contraposition to User::Simple, as it works from each of the users' perspective in independent instantiations).</p>
<p>Note also that User::Simple::Admin does b&lt;not&gt; perform the administrative user checks - It is meant to be integrated to your system, and it is your system which should carry out all of the needed authentication checks.</p> <h3>CONSTRUCTOR</h3>
<p>Administrative actions for User::Simple modules are handled through this Admin object. To instantiate it:</p>

<pre>  $ua = User::Simple::Admin-&gt;new($db, $user_table);
</pre>
<p>$db is an open connection to the database where the user data is stored.</p>
<p>$user_table is the name of the table that holds the users' data.</p>
<p>If we do not yet have the needed DB structure to store the user information, we can use this class method as a constructor as well:</p>

<pre>  $ua = User::Simple::Admin-&gt;create_rdbms_db_structure($db, $user_table,
      [$extra_sql]);
  $ua = User::Simple::Admin-&gt;create_plain_db_structure($db, $user_table,
      [$extra_sql]);
</pre>
<p>The first one should be used if your DBI handle ($db) points to a real RDBMS, such as PostgreSQL or MySQL. In case you are using a file-based DBD (such as DBD::XBase, DBD::DBM, DBD::CVS or any other which does not use a real RDBMS for storage), use &quot;User::Simple::Admin-&gt;create_plain_db_structure&quot; instead. What is the difference? In the first case, we will create a table that has internal consistency checks - Some fields are declared NOT NULL, some fields are declared UNIQUE, and the user ID is used as a PRIMARY KEY. This cannot, of course, be achieved using file-based structures, so the integrity can only be maintained from within our scripts.</p>
<p>This module does not provide the functionality to modify the created tables by adding columns to it, although methods do exist to access and modify the values stored in those columns (see the &quot;CREATING, QUERYING AND MODIFYING USERS&quot; section below), as many DBDs do not implement the ALTER TABLE SQL commands. It does, however, allow you to specify extra fields in the tables at creation time - If you specify a third extra parameter, it will be included as part of the table creation - i.e., you can create a User::Simple table with fields for the user's first and family names and a UNIQUE constraint over them this way:</p>

<pre>  $ua = User::Simple::Admin-&gt;create_rdbms_db_structure($db, $user_table,
      'firstname varchar(30) NOT NULL, famname varchar(30) NOT NULL,
       UNIQUE (firstname,famname)');
</pre>
<p>Keep in mind that the internal fields are &quot;id&quot;, &quot;login&quot;, &quot;passwd&quot;, &quot;session&quot; and &quot;session_exp&quot;. Don't mess with them ;-) Avoid adding any fields starting with &quot;set_&quot; or called as any method defined here, as they will become unreachable. And, of course, keep in mind what SQL construct does your DBD support.</p>
<p>If you add any fields with names starting with &quot;adm_&quot;, they will be visible but not modifiable from within User::Simple - You will only be able to modify them from User::Simple::Admin.</p> <h3>QUERYING FOR DATABASE READINESS</h3>
<p>In order to check if the database is ready to be used by this module with the specified table name, use the &quot;has_db_structure&quot; class method:</p>

<pre>  $ok = User::Simple::Admin-&gt;has_db_structure($db, $user_table);
</pre> <h3>RETRIEVING THE SET OF USERS</h3>
<pre>  %users = $ua-&gt;dump_users;
</pre>
<p>Will return a hash with the data regarding the registered users with all of the existing DB fields, in the following form:</p>

<pre>  ( $id1 =&gt; { login=&gt;$login1, firstname=&gt;$firstname1, famname=&gt;$famname1 },
    $id2 =&gt; { login=&gt;$login2, firstname=&gt;$firstname2, famname=&gt;$famname2 },
    (...) )
</pre>
<p>Of course, with the appropriate attributes. The internal attributes &quot;id&quot;, &quot;session&quot; and &quot;session_exp&quot; will not be included in the resulting hashes (you have the &quot;id&quot; as the hash keys).</p> <h3>CREATING, QUERYING AND MODIFYING USERS</h3>
<pre>  $id = $ua-&gt;new_user(login =&gt; $login, passwd =&gt; $passwd, 
        [otherattribute =&gt; $otherattribute]);
</pre>
<p>Creates a new user with the specified data. Returns the new user's ID. Only the login is mandatory (as it uniquely identifies the user), unless you have specified extra NOT NULL fields or constraints in the DB. If no password is supplied, the account will be created, but no login will be allowed until one is supplied.</p>

<pre>  $ok = $ua-&gt;remove_user($id);
</pre>
<p>Removes the user specified by the ID.</p>

<pre>  $id = $ua-&gt;id($login);
  $login = $ua-&gt;login($id);
  $otherattrib = $user-&gt;otherattrib($id);
</pre>
<p>Get the value of each of the mentioned attributes. Note that in order to get the ID you can supply the login, every other method answers only to the ID. In case you have the login and want to get the firstname, you can use &quot;$ua-&quot;firstname($ua-&gt;id($login));&gt;</p>
<p>Of course, beware: if you request for a field which does not exist in your table, User::Simple will raise an error and die just as if an unknown method had been called.</p>

<pre>  $ok = $usr-&gt;set_login($id, $login);
  $ok = $usr-&gt;set_passwd($id, $passwd);
</pre>
<p>Modifies the requested attribute of the specified user, setting it to the new value. Except for the login, they can all be set to null values - If the password is set to a null or empty value, the account will be locked (that is, no password will be accepted). The internal attributes &quot;id&quot;, &quot;session&quot; and &quot;session_exp&quot; cannot be directly modified (you have the &quot;id&quot; as the hash keys).</p>
<p>Just as with the accessors, if you have extra columns, you can modify them the same way:</p>

<pre>  $ok = $usr-&gt;set_otherattrib($id, $value);
</pre>
<p>i.e.</p>

<pre>  $ok = $usr-&gt;set_name($id, $name);
</pre> <h3>SESSIONS</h3>
<pre>  $ok = $usr-&gt;clear_session($id);
</pre>
<p>Removes the session which the current user had open, if any.</p>
<p>Note that you cannot create a new session through this module - The only way of creating a session is through the &quot;ck_login&quot; method of User::Simple.</p> <h2>DEPENDS ON</h2>
<p>Digest::MD5</p> <h2>SEE ALSO</h2>
<p>User::Simple for the regular user authentication routines (that is, to use the functionality this module adimisters)</p> <h2>AUTHOR</h2>
<p>Gunnar Wolf &lt;gwolf@gwolf.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2009 Gunnar Wolf / Instituto de Investigaciones Economicas UNAM</p>
<p>This module is Free Software; it can be redistributed under the same terms as Perl.</p>
