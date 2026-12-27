---
title: "User::pwent(3)"
name: "user-pwent"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-pwent/"
description: "User::pwent – by-name interface to Perl's built-in getpw*() functions"
---

<p>User::pwent – by-name interface to Perl's built-in getpw*() functions</p> <h2>SYNOPSIS</h2>
<pre><code> use User::pwent;
 my $pw = getpwnam('daemon')       || die "No daemon user";
 if ( $pw-&gt;uid == 1 &amp;&amp; $pw-&gt;dir =~ m#^/(bin|tmp)?\z#s ) {
     print "gid 1 on root dir";
 }
 my $real_shell = $pw-&gt;shell || '/bin/sh';
 for (my ($fullname, $office, $workphone, $homephone) =
        split /\s*,\s*/, $pw-&gt;gecos)
 {
    s/&amp;/ucfirst(lc($pw-&gt;name))/ge;
 }
 use User::pwent qw(:FIELDS);
 getpwnam('daemon')             || die "No daemon user";
 if ( $pw_uid == 1 &amp;&amp; $pw_dir =~ m#^/(bin|tmp)?\z#s ) {
     print "gid 1 on root dir";
 }
 my $pw = getpw($whoever);
 use User::pwent qw/:DEFAULT pw_has/;
 if (pw_has(qw[gecos expire quota])) { .... }
 if (pw_has("name uid gid passwd"))  { .... }
 print "Your struct pwd has: ", scalar pw_has(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>getpwent()</b>, <b>getpwuid()</b>, and <b>getpwnam()</b> functions, replacing them with versions that return &quot;User::pwent&quot; objects. This object has methods that return the similarly named structure field name from the C's passwd structure from <i>pwd.h</i>, stripped of their leading &quot;pw_&quot; parts, namely &quot;name&quot;, &quot;passwd&quot;, &quot;uid&quot;, &quot;gid&quot;, &quot;change&quot;, &quot;age&quot;, &quot;quota&quot;, &quot;comment&quot;, &quot;class&quot;, &quot;gecos&quot;, &quot;dir&quot;, &quot;shell&quot;, and &quot;expire&quot;. The &quot;passwd&quot;, &quot;gecos&quot;, and &quot;shell&quot; fields are tainted when running in taint mode.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your core functions.) Access these fields as variables named with a preceding &quot;pw_&quot; in front their method names. Thus, &quot;$passwd_obj-&gt;shell&quot; corresponds to $pw_shell if you import the fields.</p>
<p>The <b>getpw()</b> function is a simple front-end that forwards a numeric argument to <b>getpwuid()</b> and the rest to <b>getpwnam()</b>.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. The built-ins are always still available via the &quot;CORE::&quot; pseudo-package.</p> <h3>System Specifics</h3>
<p>Perl believes that no machine ever has more than one of &quot;change&quot;, &quot;age&quot;, or &quot;quota&quot; implemented, nor more than one of either &quot;comment&quot; or &quot;class&quot;. Some machines do not support &quot;expire&quot;, &quot;gecos&quot;, or allegedly, &quot;passwd&quot;. You may call these methods no matter what machine you're on, but they return &quot;undef&quot; if unimplemented.</p>
<p>You may ask whether one of these was implemented on the system Perl was built on by asking the importable &quot;pw_has&quot; function about them. This function returns true if all parameters are supported fields on the build platform, false if one or more were not, and raises an exception if you asked about a field that Perl never knows how to provide. Parameters may be in a space-separated string, or as separate arguments. If you pass no parameters, the function returns the list of &quot;struct pwd&quot; fields supported by your build platform's C library, as a list in list context, or a space-separated string in scalar context. Note that just because your C library had a field doesn't necessarily mean that it's fully implemented on that system.</p>
<p>Interpretation of the &quot;gecos&quot; field varies between systems, but traditionally holds 4 comma-separated fields containing the user's full name, office location, work phone number, and home phone number. An &quot;&amp;&quot; in the gecos field should be replaced by the user's properly capitalized login &quot;name&quot;. The &quot;shell&quot; field, if blank, must be assumed to be <i>/bin/sh</i>. Perl does not do this for you. The &quot;passwd&quot; is one-way hashed garble, not clear text, and may not be unhashed save by brute-force guessing. Secure systems use more a more secure hashing than DES. On systems supporting shadow password systems, Perl automatically returns the shadow password entry when called by a suitably empowered user, even if your underlying vendor-provided C library was too short-sighted to realize it should do this.</p>
<p>See <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) and <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3) for details.</p> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p> <h2>HISTORY</h2>
<dl> 
<dt>March 18th, 2000</dt> 
<dd>Reworked internals to support better interface to dodgey fields than normal Perl function provides. Added <b>pw_has()</b> field. Improved documentation.</dd>
</dl>
