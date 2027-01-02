---
title: "Apache2::SiteControl::User(3)"
name: "apache2-sitecontrol-user"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sitecontrol-user/"
description: "Apache2::SiteControl::User – User representations"
---

<p>Apache2::SiteControl::User – User representations</p> <h3>SYNOPSIS</h3>
<pre>   my $user = Apache2::SiteControl-&gt;getCurrentUser($r);
   # $r is the apache request object
   # Checking out the user's name:
   if($user-&gt;getUsername eq 'sam') { ... }
   ...
   # Working with attributes (session persistent data)
   my $ssn = $user-&gt;getAttribute('ssn');
   $user-&gt;setAttribute($r, 'ssn', '333-555-6666');
   # Removing/invalidating session for the user
   $user-&gt;logout($r);
</pre> <h3>DESCRIPTION</h3>
<p>The SiteControl system has a base concept of a user which includes the user's name, persistent attributes (which are persistent via session), and support for user logout.</p>
<p>It is assumed that you will be working from mod_perl, and some of the methods require an Apache request object. The request object is used by some methods to coordinate access to the actual session information in the underlying system (for storing attributes and implementing logout).</p>
<p>User objects are created by a factory (by default Apache2::SiteControl::UserFactory), so if you subclass User, you must understand the complete interaction between the factory (which is responsible for interfacing with persistence), the SiteControl, etc.</p>
<p>The default implementation of User and UserFactory use AuthCookie to manage the sessions, and Apache::Session::File to store the various details about a user to disk.</p>
<p>If you are using Apache2::SiteControl::User and Apache::SiteControl::UserFactory (the default and recommended), then you should configure the following parameters in your apache configuration file:</p>

<pre>   # This is where the session data files will be stored
   SiteControlSessions directory_name
   # This is where the locks will be stored
   SiteControlLocks directory_name
</pre>
<p>These two directories should be different, and should be readable and writable by the apache daemon only. They must exist before trying to use SiteControl.</p> <h2>METHODS</h2>
<dl> 
<dt><b>getUsername</b> Get the name that the current user used to log in.</dt> 
 
<dt><b>getAttribute($name)</b> Get the value of a previously stored attribute. Returns undef is there is no value.</dt> 
 
<dt><b>setAttribute($request, </b><b>$name</b><b>, </b><b>$value</b><b>)</b> Add an attribute (scalar data only) to the current session. The current apache request object is required (in order to figure out the session). Future versions may support more complex storage in the session. This attribute will stay associated with this user until they log out.</dt> 
 
<dt><b>logout($request)</b> Log the user out. If you do not pass the current apache request, then this method will log an error to the apache error logs, and the user's session will continue to exist.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Apache2::SiteControl::UserFactory, Apache::SiteControl::ManagerFactory, Apache2::SiteControl::PermissionManager, Apache::SiteControl</p> <h2>AUTHOR</h2>
<p>This module was written by Tony Kay, &lt;tkay@uoregon.edu&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This modules is covered by the GNU public license.</p>
