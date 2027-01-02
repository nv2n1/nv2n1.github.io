---
title: "User::Simple(3)"
name: "user-simple"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-simple/"
description: "User::Simple – Simple user sessions management"
---

<p>User::Simple – Simple user sessions management</p> <h2>SYNOPSIS</h2>
<pre><code>  $usr = User::Simple-&gt;new(db =&gt; $db,
                           [tbl =&gt; $user_table],
                           [durat =&gt; $duration],
                           [debug =&gt; $debug]);
  $ok = $usr-&gt;ck_session($session);
  $ok = $usr-&gt;ck_login($login, $passwd, [$no_sess]);
  $ok = $usr-&gt;set_passwd($new_pass);
  $usr-&gt;end_session;
  $id = $usr-&gt;id;
  $session = $usr-&gt;session;
  $otherattrib = $user-&gt;otherattrib
  $ok = $user-&gt;set_otherattrib($value);</code></pre><h2>DESCRIPTION</h2>
<p>User::Simple provides a very simple framework for validating users, managing their sessions and storing a minimal set of information (this is, a meaningful user login/password pair, and privilege level) via a database, while providing a transparent way to access any other attributes you might define. The sessions can be used as identifiers for i.e. cookies on a Web system. The passwords are stored as MD5 hashes (this means, the password is never stored in clear text).</p>
<p>User::Simple was originally developed with a PostgreSQL database in mind, but should work with any real DBMS. Sadly, this rules out DBD::CSV, DBD::XBase, DBD::Excel and many other implementations based on SQL::Statement - The user table requires the driver to implement primary keys and NOT NULL/UNIQUE constraints.</p>
<p>The functionality is split into two modules, User::Simple and User::Simple::Admin. This module provides the functionality your system will need for any interaction started by the user - Authentication, session management, querying the user's data, changing the password and changing any attributes you define not beginning with &quot;adm_&quot;. Note that you cannot directly modify a user's login, session or session expiry from within this module - Just as a general principle, avoid changing logins. If you absolutely must, use User::Simple::Admin instead ;-)</p> <h3>CONSTRUCTOR</h3>
<p>In order to create a User::Simple object, call the new argument with an active DBI (database connection) object as its only argument:</p>

<pre>  $usr = User::Simple-&gt;new(db =&gt; $db, [tbl =&gt; $table], [durat =&gt; $duration],
                           [debug =&gt; $debug]);
</pre>
<p>Of course, the database must have the right structure in it - please check User::Simple::Admin for more information.</p>
<p>The &quot;tbl&quot; parameter is the name of the table where the user information is stored. If not specified, it defaults to 'user_simple'.</p>
<p>&quot;durat&quot; is the number of minutes a user's session should last. Its default is of 30 minutes.</p>
<p>&quot;debug&quot; is the verbosity level of the debugging messages - The default is 2, it accepts integers between 0 and 5 (higher means more messages). Messages of high relevance (i.e. the database failing to reflect any changes we request it to make) are shown if debug is &gt;= 1, regular failure messages are shown if debug &gt;= 3, absolutely everything is shown if debug == 5. Be warned that when debug is set to 5, information such as cleartext passwords will be logged as well!</p> <h3>SESSION CREATION/DELETION</h3>
<p>Once the object is created, we can ask it to verify that a given user is valid, either by checking against a session string or against a login/password pair:</p>

<pre>  $ok = $usr-&gt;ck_session($session);
  $ok = $usr-&gt;ck_login($login, $passwd, [$no_sess]);
</pre>
<p>The optional $no_sess argument should be used if we do not want to modify the current session (or to create a new session), we want only to verify the password matches (i.e. when asking for the current password as a confirmation in order to change a user's password). It will almost always be left false.</p>
<p>To end a session:</p>

<pre>  $ok = $usr-&gt;end_session;
</pre>
<p>To verify whether we have successfully validated a user:</p>

<pre>  $ok = $usr-&gt;is_valid;
</pre> <h3>QUERYING THE CURRENT USER'S DATA</h3>
<p>To check the user's core attributes (login and ID):</p>

<pre>  $login = $usr-&gt;login;
  $id = $usr-&gt;id;
</pre>
<p>You might add extra columns to the User::Simple table in your database - You will still be able to query for them in the same way:</p>

<pre>  $otherattrib = $user-&gt;otherattrib;
</pre>
<p>i.e.:</p>

<pre>  $name = $user-&gt;name
  $login = $usr-&gt;login;
</pre>
<p>Note that 'name' and 'level' were core attributes until User::Simple version 1.0 - In order to keep User::Simple as simple and extensible as possible, they became extended attributes. You should not have to modify your code using &quot;User::Simple&quot; anyway, as changes are transparent. Some minor API changes do happen in &quot;User::Simple::Admin&quot;, though.</p>
<p>Extended attributes are not checked in any way by User::Simple, they are just stored in the database just as they are received - Some DBDs might not even verify they are of the correct data type. As always, if you want to ensure consistence, use a real RDBMS.</p>
<p>Of course, beware: if the field does not exist, User::Simple will raise an error and die just as if an unknown method had been called.</p>
<p>To change the user's password:</p>

<pre>  $ok = $usr-&gt;set_passwd($new_pass);
</pre>
<p>Note that an empty password will not be accepted.</p>
<p>To change any attribute defined by you and not labeled as for administrative use (this is, its name does not start with &quot;adm_&quot;):</p>

<pre>  $ok = $usr-&gt;set_otherattrib($new_value);
</pre> <h2>DEPENDS ON</h2>
<p>Date::Calc</p>
<p>Digest::MD5</p>
<p>DBI (and a suitable DBD backend)</p> <h2>SEE ALSO</h2>
<p>User::Simple::Admin for administrative routines</p> <h2>AUTHOR</h2>
<p>Gunnar Wolf &lt;gwolf@gwolf.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2009 Gunnar Wolf / Instituto de Investigaciones Economicas UNAM</p>
<p>This module is Free Software; it can be redistributed under the same terms as Perl.</p>
