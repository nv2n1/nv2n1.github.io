---
title: "Catalyst::Plugin::Authorization::ACL(3)"
name: "catalyst-plugin-authorization-acl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-authorization-acl/"
description: "Catalyst::Plugin::Authorization::ACL – ACL support for Catalyst applications."
---

<p>Catalyst::Plugin::Authorization::ACL – ACL support for Catalyst applications.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Catalyst qw/
                Authentication
                Authorization::Roles
                Authorization::ACL
        /;
        __PACKAGE__-&gt;setup;
        __PACKAGE__-&gt;deny_access_unless(
                "/foo/bar",
                [qw/nice_role/],
        );
        __PACKAGE__-&gt;allow_access_if(
                "/foo/bar/gorch",
                sub { return $boolean },
        );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Access Control List style path protection, with arbitrary rules for Catalyst applications. It operates only on the Catalyst private namespace, at least at the moment.</p>
<p>The two hierarchies of actions and controllers in Catalyst are:</p>
<dl> 
<dt>Private Namespace</dt> 
<dd>Every action has its own private path. This path reflects the Perl namespaces the actions were born in, and the namespaces of their controllers.</dd> 
<dt>External Namespace</dt> 
<dd>Some actions are also directly accessible from the outside, via a URL. <p>The private and external paths will be the same, if you are using Local actions. Alternatively you can use &quot;Path&quot;, &quot;Regex&quot;, or &quot;Global&quot; to specify a different external path for your action.</p> </dd>
</dl>
<p>The ACL module currently only knows to exploit the private namespace. In the future extensions may be made to support external namespaces as well.</p>
<p>Various types of rules are supported, see the list under &quot;RULES&quot;.</p>
<p>When a path is visited, rules are tested one after the other, with the most exact rule fitting the path first, and continuing up the path. Testing continues until a rule explcitly allows or denies access.</p> <h2>METHODS</h2> <h3>allow_access_if</h3>
<p>Arguments: $path, $rule</p>
<p>Check the rule condition and allow access to the actions under $path if the rule returns true.</p>
<p>This is normally useful to allow acces only to a specific part of a tree whose parent has a &quot;deny_access_unless&quot; clause attached to it.</p>
<p>If the rule test returns false access is not denied or allowed. Instead the next rule in the chain will be checked - in this sense the combinatory behavior of these rules is like logical <b>OR</b>.</p> <h3>allow_access_if_any</h3>
<p>Arguments: $path, \@roles</p>
<p>Same as above for any role in the list.</p> <h3>deny_access_unless</h3>
<p>Arguments: $path, $rule</p>
<p>Check the rule condition and disallow access if the rule returns false.</p>
<p>This is normally useful to restrict access to any portion of the application unless a certain condition can be met.</p>
<p>If the rule test returns true access is not allowed or denied. Instead the next rule in the chain will be checked - in this sense the combinatory behavior of these rules is like logical <b>AND</b>.</p> <h3>deny_access_unless_any</h3>
<p>Arguments: $path, \@roles</p>
<p>Same as above for any role in the list.</p> <h3>allow_access</h3> <h3>deny_access</h3>
<p>Arguments: $path</p>
<p>Unconditionally allow or deny access to a path.</p> <h3>acl_add_rule</h3>
<p>Arguments: $path, $rule, [ $filter ]</p>
<p>Manually add a rule to all the actions under $path using the more flexible (but more verbose) method:</p>

<pre>    __PACKAGE__-&gt;acl_add_rule(
        &quot;/foo&quot;,
        sub { ... }, # see FLEXIBLE RULES below
        sub {
            my $action = shift;
            # return a true value if you want to apply the rule to this action
            # called for all the actions under &quot;/foo&quot;
        }
    };
</pre>
<p>In this case the rule must be a sub reference (or method name) to be invoked on $c.</p>
<p>The default filter will skip all actions starting with an underscore, namely &quot;_DISPATCH&quot;, &quot;_AUTO&quot;, etc (but not &quot;auto&quot;, &quot;begin&quot;, et al).</p> <h3>acl_access_denied</h3>
<p>Arguments: $c, $class, $action, $err</p> <h3>acl_access_allowed</h3>
<p>Arguments: $c, $class, $action</p>
<p>The default event handlers for access denied or allowed conditions. See below on handling access violations.</p> <h3>acl_allow_root_internals</h3>
<p>Adds rules that permit access to the root controller (YourApp.pm) &quot;auto&quot;, &quot;begin&quot; and &quot;end&quot; unconditionally.</p> <h2>EXTENDED METHODS</h2> <h3>execute</h3>
<p>The hook for rule evaluation</p> <h3>setup_actions</h3> <h2>RULE EVALUATION</h2>
<p>When a rule is attached to an action the &quot;distance&quot; from the path it was specified in is recorded. The closer the path is to the rule, the earlier it will be checked.</p>
<p>Any rule can either explicitly deny or explicitly allow access to a particular action. If a rule does not explicitly allow or permit access, the next rule is checked, until the list of rules is finished. If no rule has determined a policy, access to the path will be permitted.</p> <h2>PATHS</h2>
<p>To apply a rule to an action or group of actions you must supply a path.</p>
<p>This path is what you should see dumped at the beginning of the Catalyst server's debug output.</p>
<p>For example, for the &quot;foo&quot; action defined at the root level of your application, specify &quot;/foo&quot;. Under the &quot;Moose&quot; controller (e.g. &quot;MyApp::C::Moose&quot;, the action &quot;bar&quot; will be &quot;/moose/bar&quot;).</p>
<p>The &quot;distance&quot; a path has from an action that is contained in it is the the difference in the number of slashes between the path of the action, and the path to which the rule was applied.</p> <h2>RULES</h2> <h3>Easy Rules</h3>
<p>There are several kinds of rules you can create without using the complex interface described in &quot;FLEXIBLE RULES&quot;.</p>
<p>The easy rules are all predicate list oriented. &quot;allow_access_if&quot; will explicitly allow access if the predicate is true, and &quot;deny_access_unless&quot; will explicitly disallow if the predicate is false.</p>
<dl> 
<dt>Role Lists</dt> 
<dd> <pre>  __PACAKGE__-&gt;deny_access_unless_any( &quot;/foo/bar&quot;, [qw/admin moose_trainer/] );
    </pre> <p>When the role is evaluated the Catalyst::Plugin::Authorization::Roles will be used to check whether the currently logged in user has the specified roles.</p> <p>If &quot;allow_access_if_any&quot; is used, the presence of <b>any</b> of the roles in the list will immediately permit access, and if &quot;deny_access_unless_any&quot; is used, the lack of <b>all</b> of the roles will immediately deny access.</p> <p>Similarly, if &quot;allow_access_if&quot; is used, the presence of <b>all</b> the roles will immediately permit access, and if &quot;deny_access_unless&quot; is used, the lack of <b>any</b> of the roles will immediately deny access.</p> <p>When specifying a role list without the Catalyst::Plugin::Authorization::Roles plugin loaded the ACL engine will throw an error.</p> </dd> 
<dt>Predicate Code Reference / Method Name</dt> 
<dd>The code reference or method is invoked with the context and the action objects. The boolean return value will determine the behavior of the rule.  <pre>    __PACKAGE__-&gt;allow_access_if( &quot;/gorch&quot;, sub { ... } );
    __PACKAGE__-&gt;deny_access_unless( &quot;/moose&quot;, &quot;method_name&quot; );
    </pre> <p>When specifying a method name the rule engine ensures that it can be invoked using &quot;can&quot; in UNIVERSAL.</p> </dd> 
<dt>Constant</dt> 
<dd>You can use &quot;undef&quot;, 0 and '' to use as a constant false predicate, or 1 to use as a constant true predicate.</dd>
</dl> <h3>Flexible Rules</h3>
<p>These rules are the most annoying to write but provide the most flexibility.</p>
<p>All access control is performed using exceptions - $Catalyst::Plugin::Authorization::ACL::Engine::DENIED, and $Catalyst::Plugin::Authorization::ACL::Engine::ALLOWED (these can be imported from the engine module).</p>
<p>If no rule decides to explicitly allow or deny access, access will be permitted.</p>
<p>Here is a rule that will always break out of rule processing by either explicitly allowing or denying access based on how much mojo the current user has:</p>

<pre>    __PACKAGE__-&gt;acl_add_rule(
        &quot;/foo&quot;,
        sub {
            my ( $c, $action ) = @_;
            if ( $c-&gt;user-&gt;mojo &gt; 50 ) {
                die $ALLOWED;
            } else {
                die $DENIED;
            }
        }
    );
</pre> <h2>HANDLING DENIAL</h2>
<p>There are two plugin methods that can be called when a rule makes a decision about an action:</p>
<dl> 
<dt>acl_access_allowed</dt> 
<dd>A no-op</dd> 
<dt>acl_access_denied</dt> 
<dd>Looks for a private action named &quot;access_denied&quot; from the denied action's controller and outwards (much like &quot;auto&quot;), and if none is found throws an access denied exception.</dd> 
<dt>forcibly_allow_access</dt> 
<dd>Within an &quot;access_denied&quot; action this will immediately cause the blocked action to be executed anyway.</dd>
</dl>
<p>This means that you have several alternatives:</p> <h3>Provide an &quot;access_denied&quot; action</h3>
<pre>    package MyApp::Controller::Foo;
    sub access_denied : Private {
        my ( $self, $c, $action ) = @_;
        ...
        $c-&gt;forcibly_allow_access
            if $you-&gt;mean_it eq &quot;really&quot;;
    }
</pre>
<p>If you call &quot;forcibly_allow_access&quot; then the blocked action will be immediately unblocked. Otherwise the execution of the action will cease, and return to it's caller or end.</p> <h3>Cleanup in &quot;end&quot;</h3>
<pre>    sub end : Private {
        my ( $self, $c ) = @_;
        if ( $c-&gt;error and $c-&gt;error-&gt;[-1] eq &quot;access denied&quot; ) {
            $c-&gt;error(0); # clear the error
            # access denied
        } else {
            # normal end
        }
    }
</pre> <h3>Override the plugin event handler methods</h3>
<pre>    package MyApp;
    sub acl_access_allowed {
        my ( $c, $class, $action ) = @_;
        ...
    }
    sub acl_access_denied {
        my ( $c, $class, $action, $err ) = @_;
        ...
    }
</pre>
<p>$class is the controller class the $action object was going to be executed in, and $err is the exception cought during rule evaluation, if any (access is denied if a rule raises an exception).</p> <h2>SEE ALSO</h2>
<p>Catalyst::Plugin::Authentication, Catalyst::Plugin::Authorization::Roles, &lt;http://catalyst.perl.org/calendar/2005/24&gt;</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>castaway: Jess Robinson</p>
<p>caelum: Rafael Kitover &lt;rkitover@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2005 - 2009 the Catalyst::Plugin::Authorization::ACL &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
