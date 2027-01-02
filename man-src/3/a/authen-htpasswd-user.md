---
title: "Authen::Htpasswd::User(3)"
name: "authen-htpasswd-user"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-htpasswd-user/"
description: "Authen::Htpasswd::User – represents a user line in a .htpasswd file"
---

<p>Authen::Htpasswd::User – represents a user line in a .htpasswd file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $user = Authen::Htpasswd::User-&gt;new($username, $password[, @extra_info], \%options);
    my $user = $pwfile-&gt;lookup_user($username); # from Authen::Htpasswd object
    
    if ($user-&gt;check_password($password)) { ... }
    if ($user-&gt;hashed_password eq $foo) { ... }
    
    # these are written immediately if the user was looked up from an Authen::Htpasswd object
    $user-&gt;username('bill');
    $user-&gt;password('bar');
    $user-&gt;hashed_password('tIYAwma5mxexA');
    $user-&gt;extra_info('root', 'joe@site.com', 'Joe Sysadmin');
    $user-&gt;set(username =&gt; 'bill', password =&gt; 'foo'); # set several at once
    
    print $user-&gt;to_line, "\n";</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre>    my $userobj = Authen::Htpasswd::User-&gt;new($username, $password[, @extra_info], \%options);
</pre>
<p>Creates a user object. You may also specify the arguments and options together in a hash: &quot;{ username =&gt; $foo, password =&gt; $bar, extra_info =&gt; [$email, $name], ... }&quot;.</p>
<dl> 
<dt>encrypt_hash</dt> 
 
<dt>check_hashes</dt> 
<dd>See Authen::Htpasswd.</dd> 
<dt>hashed_password</dt> 
<dd>Explicitly sets the value of the hashed password, rather than generating it with &quot;password&quot;.</dd>
</dl> <h3>check_password</h3>
<pre>    $userobj-&gt;check_password($password,\@check_hashes);
</pre>
<p>Returns whether the password matches. &quot;check_hashes&quot; is the same as for Authen::Htpasswd.</p> <h3>username</h3> <h3>hashed_password</h3> <h3>extra_info(@fields)</h3>
<p>Get and set the fields of the user line. These methods, as well as &quot;password&quot; and &quot;set&quot; below, write any changes immediately if the user was lookup up from an Authen::Htpasswd object. If the username is changed, the old entry is <i>not</i> preserved.</p> <h3>password</h3>
<pre>    $userobj-&gt;password($newpass);
</pre>
<p>Encrypts a new password. Dies if $newpass is not provided.</p> <h3>set</h3>
<pre>    $userobj-&gt;set(item =&gt; $value, ...);
</pre>
<p>Sets any of the four preceding values at once. Only writes the file once if it is going to be written.</p> <h3>to_line</h3>
<pre>    $userobj-&gt;to_line;
</pre>
<p>Returns a line for the user, suitable for printing to a &quot;.htpasswd&quot; file. There is no newline at the end.</p> <h2>AUTHOR</h2>
<p>David Kamholz &quot;dkamholz@cpan.org&quot;</p>
<p>Yuval Kogman</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre>    Copyright (c) 2005 - 2007 the aforementioned authors.
    
    This program is free software; you can redistribute
    it and/or modify it under the same terms as Perl itself.
</pre>
