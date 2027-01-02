---
title: "Catalyst::Plugin::Authorization::Roles(3)"
name: "catalyst-plugin-authorization-roles"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-authorization-roles/"
description: "Catalyst::Plugin::Authorization::Roles – Role based authorization for Catalyst based on Catalyst::Plugin::Authentication"
---

<p>Catalyst::Plugin::Authorization::Roles – Role based authorization for Catalyst based on Catalyst::Plugin::Authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/
        Authentication
        Authorization::Roles
    /;
    sub delete : Local {
        my ( $self, $c ) = @_;
        $c-&gt;assert_user_roles( qw/admin/ ); # only admins can delete
        $c-&gt;model("Foo")-&gt;delete_it();
    }</code></pre><h2>DESCRIPTION</h2>
<p>Role based access control is very simple: every user has a list of roles, which that user is allowed to assume, and every restricted part of the app makes an assertion about the necessary roles.</p>
<p>With &quot;assert_user_roles&quot;, if the user is a member in <b>all</b> of the required roles access is granted. Otherwise, access is denied. With &quot;assert_any_user_role&quot; it is enough that the user is a member in <b>one</b> role.</p>
<p>There are alternative approaches to do this on a per action basis, see Catalyst::ActionRole::ACL.</p>
<p>For example, if you have a CRUD application, for every mutating action you probably want to check that the user is allowed to edit. To do this, create an editor role, and add that role to every user who is allowed to edit.</p>

<pre>    sub edit : Local {
        my ( $self, $c ) = @_;
        $c-&gt;assert_user_roles( qw/editor/ );
        $c-&gt;model(&quot;TheModel&quot;)-&gt;make_changes();
    }
</pre>
<p>When this plugin checks the roles of a user it will first see if the user supports the self check method.</p>
<p>When this is not supported the list of roles is extracted from the user using the &quot;roles&quot; method.</p>
<p>When this is supported, the &quot;check_roles&quot; method will be used to delegate the role check to the user class. Classes like the one provided with iCatalyst::Authentication::Store::DBIx::Class optimize the check this way.</p> <h2>METHODS</h2>
<dl> 
<dt>assert_user_roles [ $user ], @roles</dt> 
<dd>Checks that the user (as supplied by the first argument, or, if omitted, &quot;$c-&gt;user&quot;) has the specified roles. <p>If for any reason (&quot;$c-&gt;user&quot; is not defined, the user is missing a role, etc) the check fails, an error is thrown.</p> <p>You can either catch these errors with an eval, or clean them up in your &quot;end&quot; action.</p> </dd> 
<dt>check_user_roles [ $user ], @roles</dt> 
<dd>Takes the same args as &quot;assert_user_roles&quot;, and performs the same check, but instead of throwing errors returns a boolean value.</dd> 
<dt>assert_any_user_role [ $user ], @roles</dt> 
<dd>Checks that the user (as supplied by the first argument, or, if omitted, &quot;$c-&gt;user&quot;) has at least one of the specified roles. <p>Other than that, works like &quot;assert_user_roles&quot;.</p> </dd> 
<dt>check_any_user_role [ $user ], @roles</dt> 
<dd>Takes the same args as &quot;assert_any_user_role&quot;, and performs the same check, but instead of throwing errors returns a boolean value.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Catalyst::Plugin::Authentication</dt> 
 
<dt>Catalyst::ActionRole::ACL</dt> 
 
<dt>Catalyst::Manual::Tutorial::06_Authorization</dt> 

</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2005-2011 the Catalyst::Plugin::Authorization::Roles &quot;AUTHOR&quot; as listed above.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
