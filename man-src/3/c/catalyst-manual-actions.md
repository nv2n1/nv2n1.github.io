---
title: "Catalyst::Manual::Actions(3)"
name: "catalyst-manual-actions"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-actions/"
description: "Catalyst::Manual::Actions – Catalyst Reusable Actions"
---

<p>Catalyst::Manual::Actions – Catalyst Reusable Actions</p> <h2>DESCRIPTION</h2>
<p>This section of the manual describes the reusable action system in Catalyst, how such actions work, descriptions of some existing ones, and how to write your own. Reusable actions are attributes on Catalyst methods that allow you to decorate your method with functions running before or after the method call. This can be used to implement commonly used action patterns, while still leaving you full freedom to customize them.</p> <h2>USING ACTIONS</h2>
<p>This is pretty simple. Actions work just like the normal dispatch attributes you are used to, like Local or Private:</p>

<pre>    sub Hello :Local :ActionClass('SayBefore') {
        $c-&gt;res-&gt;output( 'Hello '.$c-&gt;stash-&gt;{what} );
    }
</pre>
<p>In this example, we expect the SayBefore action to magically populate stash with something relevant before &quot;Hello&quot; is run. In the next section we'll show you how to implement it. If you want it in a namespace other than Catalyst::Action you can prefix the action name with a '+', for instance '+Foo::SayBefore', or if you just want it under your application namespace instead, use MyAction, like MyAction('SayBefore').</p> <h2>WRITING YOUR OWN ACTIONS</h2>
<p>Implementing the action itself is almost as easy. Just use Catalyst::Action as a base class and decorate the &quot;execute&quot; call in the Action class:</p>

<pre>    package Catalyst::Action::MyAction;
    use Moose;
    use namespace::autoclean;
    extends 'Catalyst::Action';
    before 'execute' =&gt; sub {
        my ( $self, $controller, $c, $test ) = @_;
        $c-&gt;stash-&gt;{what} = 'world';
    };
    after 'execute' =&gt; sub {
        my ( $self, $controller, $c, $test ) = @_;
        $c-&gt;stash-&gt;{foo} = 'bar';
    };
    __PACKAGE__-&gt;meta-&gt;make_immutable;
</pre>
<p>Pretty simple, huh?</p> <h2>ACTION ROLES</h2>
<p>You can only have one action class per action, which can be somewhat inflexible.</p>
<p>The solution to this is to use Catalyst::Controller::ActionRole, which would make the example above look like this:</p>

<pre>    package Catalyst::ActionRole::MyActionRole;
    use Moose::Role;
    before 'execute' =&gt; sub {
        my ( $self, $controller, $c, $test ) = @_;
        $c-&gt;stash-&gt;{what} = 'world';
    };
    after 'execute' =&gt; sub {
        my ( $self, $controller, $c, $test ) = @_;
        $c-&gt;stash-&gt;{foo} = 'bar';
    };
    1;
</pre>
<p>and this would be used in a controller like this:</p>

<pre>    package MyApp::Controller::Foo;
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller::ActionRole'; }
    sub foo : Does('MyActionRole') {
        my ($self, $c) = @_;
    }
    1;
</pre> <h2>EXAMPLE ACTIONS</h2> <h3>Catalyst::Action::RenderView</h3>
<p>This is meant to decorate end actions. It's similar in operation to Catalyst::Plugin::DefaultEnd, but allows you to decide on an action level rather than on an application level where it should be run.</p> <h3>Catalyst::Action::REST</h3>
<p>Provides additional syntax for dispatching based upon the HTTP method of the request.</p> <h2>EXAMPLE ACTIONROLES</h2> <h3>Catalyst::ActionRole::ACL</h3>
<p>Provides ACLs for role membership by decorating your actions.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
