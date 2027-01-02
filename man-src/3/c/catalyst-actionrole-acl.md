---
title: "Catalyst::ActionRole::ACL(3)"
name: "catalyst-actionrole-acl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actionrole-acl/"
description: "Catalyst::ActionRole::ACL – User role-based authorization action class"
---

<p>Catalyst::ActionRole::ACL – User role-based authorization action class</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Controller::Foo;
 use Moose;
 use namespace::autoclean;
 BEGIN { extends 'Catalyst::Controller' }
 sub foo
 :Local
 :Does(ACL)
 :RequiresRole(admin)
 :ACLDetachTo(denied)
 {
     my ($self, $c) = @_;
     ...
 }
 sub denied :Private {
     my ($self, $c) = @_;
     $c-&gt;res-&gt;status('403');
     $c-&gt;res-&gt;body('Denied!');
 }</code></pre><h2>DESCRIPTION</h2>
<p>Provides a reusable action role for user role-based authorization. ACLs are applied via the assignment of attributes to application action subroutines.</p> <h2>REQUIRED ATTRIBUTES</h2>
<p>Failure to include the following required attributes will result in an exception when the ACL::Role action's constructor is called.</p> <h3>ACLDetachTo</h3>
<p>The name of an action to which the request should be detached if it is determined that ACLs are not satisfied for this user and the resource he is attempting to access.</p> <h3>RequiresRole and AllowedRole</h3>
<p>The action must include at least one of these attributes, otherwise the Role::ACL constructor will throw an exception.</p> <h2>Processing of ACLs</h2>
<p>One or more roles may be associated with an action.</p>
<p>User roles are fetched via the invocation of the context &quot;user&quot; object's &quot;roles&quot; method.</p>
<p>Roles specified with the RequiresRole attribute are checked before roles specified with the AllowedRole attribute.</p>
<p>The mandatory ACLDetachTo attribute specifies the name of the action to which execution will detach on access violation.</p>
<p>ACLs may be applied to chained actions so that different roles are required or allowed for each link in the chain (or no roles at all).</p>
<p>ACLDetachTo allows us to short-circuit traversal of an action chain as soon as access is denied to one of the actions in the chain by its ACL.</p> <h3>Examples</h3>
<pre> # this is an invalid action
 sub broken
 :Local
 :Does(ACL)
 {
     my ($self, $c) = @_;
     ...
 }
 This action will cause an exception because it's missing the ACLDetachTo attribute
 and has neither a RequiresRole nor an AllowedRole attribute. A Role::ACL action
 must include at least one RequiresRole or AllowedRole attribute.
 sub foo
 :Local
 :Does(ACL)
 :RequiresRole(admin)
 :ACLDetachTo(denied)
 {
     my ($self, $c) = @_;
     ...
 }
</pre>
<p>This action may only be executed by users with the 'admin' role.</p>

<pre> sub bar :Local
 :Does(ACL)
 :RequiresRole(admin)
 :AllowedRole(editor)
 :AllowedRole(writer)
 :ACLDetachTo(denied)
 {
     my ($self, $c) = @_;
     ...
 }
</pre>
<p>This action requires that the user has the 'admin' role and either the 'editor' or 'writer' role (or both).</p>

<pre> sub easy :Local
 :Does(ACL)
 :AllowedRole(admin)
 :AllowedRole(user)
 :ACLDetachTo(denied)
 {
     my ($self, $c) = @_;
     ...
 }
</pre>
<p>Any user with either the 'admin' or 'user' role may execute this action.</p> <h2>WRAPPED METHODS</h2> <h3>BUILD( $args )</h3>
<p>Throws an exception if parameters are missing or invalid.</p> <h3>&quot;execute( $controller, $c )&quot;</h3>
<p>Overrides &amp;Catalyst::Action::execute.</p>
<p>In order for delegation to occur, the context 'user' object must exist (authenticated user) and the &quot;can_visit&quot; method must return a true value.</p>
<p>See Catalyst::Action</p> <h3>can_visit( $c )</h3>
<p>Return true if the authenticated user can visit this action.</p>
<p>This method is useful for determining in advance if a user can execute a given action.</p> <h2>AUTHOR</h2>
<p>David P.C. Wollmann &lt;converter42@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Converted from an action class to an action role by Tomas Doran (t0m)</p> <h2>BUGS</h2>
<p>This is new code. Find the bugs and report them, please.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 by David P.C. Wollmann</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
