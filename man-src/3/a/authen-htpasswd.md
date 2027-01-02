---
title: "Authen::Htpasswd(3)"
name: "authen-htpasswd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-htpasswd/"
description: "Authen::Htpasswd – interface to read and modify Apache .htpasswd files"
---

<p>Authen::Htpasswd – interface to read and modify Apache .htpasswd files</p> <h2>SYNOPSIS</h2>
<pre><code>    my $pwfile = Authen::Htpasswd-&gt;new('user.txt', { encrypt_hash =&gt; 'md5' });
    
    # authenticate a user (checks all hash methods by default)
    if ($pwfile-&gt;check_user_password('bob', 'foo')) { ... }
    
    # modify the file (writes immediately)
    $pwfile-&gt;update_user('bob', $password, $info);
    $pwfile-&gt;add_user('jim', $password);
    $pwfile-&gt;delete_user('jim');
    
    # get user objects tied to a file
    my $user = $pwfile-&gt;lookup_user('bob');
    if ($user-&gt;check_password('vroom', [qw/ md5 sha1 /])) { ... } # only use secure hashes
    $user-&gt;password('foo'); # writes to file
    $user-&gt;set(password =&gt; 'bar', extra_info =&gt; 'editor'); # change more than one thing at once
    
    # or manage the file yourself
    my $user = Authen::Htpasswd::User-&gt;new('bill', { hashed_password =&gt; 'iQ.IuWbUIhlPE' });
    my $user = Authen::Htpasswd::User-&gt;new('bill', 'bar', 'staff', { encrypt_hash =&gt; 'crypt' });
    print PASSWD $user-&gt;to_line, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a convenient, object-oriented interface to Apache-style <i>.htpasswd</i> files.</p>
<p>It supports passwords encrypted via MD5, SHA-1, and crypt, as well as plain (cleartext) passwords.</p>
<p>Additional fields after username and password, if present, are accessible via the &quot;extra_info&quot; array.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $pwfile = Authen::Htpasswd-&gt;new($filename, \%options);
</pre>
<p>Creates an object for a given <i>.htpasswd</i> file. Options:</p>
<dl> 
<dt>encrypt_hash</dt> 
<dd>How passwords should be encrypted if a user is added or changed. Valid values are &quot;md5&quot;, &quot;sha1&quot;, &quot;crypt&quot;, and &quot;plain&quot;. Default is &quot;crypt&quot;.</dd> 
<dt>check_hashes</dt> 
<dd>An array of hash methods to try when checking a password. The methods will be tried in the order given. Default is &quot;md5&quot;, &quot;sha1&quot;, &quot;crypt&quot;, &quot;plain&quot;.</dd>
</dl> <h3>lookup_user</h3>
<pre>    my $userobj = $pwfile-&gt;lookup_user($username);
</pre>
<p>Returns an Authen::Htpasswd::User object for the given user in the password file.</p> <h3>all_users</h3>
<pre>    my @users = $pwfile-&gt;all_users;
</pre> <h3>check_user_password</h3>
<pre>    $pwfile-&gt;check_user_password($username,$password);
</pre>
<p>Returns whether the password is valid. Shortcut for &quot;$pwfile-&gt;lookup_user($username)-&gt;check_password($password)&quot;.</p> <h3>update_user</h3>
<pre>    $pwfile-&gt;update_user($userobj);
    $pwfile-&gt;update_user($username, $password[, @extra_info], \%options);
</pre>
<p>Modifies the entry for a user saves it to the file. If the user entry does not exist, it is created. The options in the second form are passed to Authen::Htpasswd::User.</p> <h3>add_user</h3>
<pre>    $pwfile-&gt;add_user($userobj);
    $pwfile-&gt;add_user($username, $password[, @extra_info], \%options);
</pre>
<p>Adds a user entry to the file. If the user entry already exists, an exception is raised. The options in the second form are passed to Authen::Htpasswd::User.</p> <h3>delete_user</h3>
<pre>    $pwfile-&gt;delete_user($userobj);
    $pwfile-&gt;delete_user($username);
</pre>
<p>Removes a user entry from the file.</p> <h2>AUTHOR</h2>
<p>David Kamholz &quot;dkamholz@cpan.org&quot;</p>
<p>Yuval Kogman</p> <h2>SEE ALSO</h2>
<p>Apache::Htpasswd.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre>    Copyright (c) 2005 - 2007 the aforementioned authors.
        
    This program is free software; you can redistribute
    it and/or modify it under the same terms as Perl itself.
</pre>
