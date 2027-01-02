---
title: "Catalyst::Controller::ActionRole(3)"
name: "catalyst-controller-actionrole"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-controller-actionrole/"
description: "Catalyst::Controller::ActionRole – (DEPRECATED) Apply roles to action instances"
---

<p>Catalyst::Controller::ActionRole – (DEPRECATED) Apply roles to action instances</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Controller::Foo;
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller::ActionRole' }
    sub bar : Local Does('Moo') { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This module allows one to apply Moose::Roles to the &quot;Catalyst::Action&quot;s for different controller methods.</p>
<p>For that a &quot;Does&quot; attribute is provided. That attribute takes an argument, that determines the role, which is going to be applied. If that argument is prefixed with &quot;+&quot;, it is assumed to be the full name of the role. If it's prefixed with &quot;~&quot;, the name of your application followed by &quot;::ActionRole::&quot; is prepended. If it isn't prefixed with &quot;+&quot; or &quot;~&quot;, the role name will be searched for in @INC according to the rules for role prefix searching.</p>
<p>It's possible to apply roles to <b>all</b> actions of a controller without specifying the &quot;Does&quot; keyword in every action definition:</p>

<pre>    package MyApp::Controller::Bar
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller::ActionRole' }
    __PACKAGE__-&gt;config(
        action_roles =&gt; ['Foo', '~Bar'],
    );
    # Has Catalyst::ActionRole::Foo and MyApp::ActionRole::Bar applied.
    #
    # If MyApp::ActionRole::Foo exists and is loadable, it will take
    # precedence over Catalyst::ActionRole::Foo.
    #
    # If MyApp::ActionRole::Bar exists and is loadable, it will be loaded,
    # but even if it doesn't exist Catalyst::ActionRole::Bar will not be loaded.
    sub moo : Local { ... }
</pre>
<p>Additionally, roles can be applied to selected actions without specifying &quot;Does&quot; using &quot;action&quot; in Catalyst::Controller and configured with &quot;action_args&quot; in Catalyst::Controller:</p>

<pre>    package MyApp::Controller::Baz;
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller::ActionRole' }
    __PACKAGE__-&gt;config(
        action_roles =&gt; [qw( Foo )],
        action       =&gt; {
            some_action    =&gt; { Does =&gt; [qw( ~Bar )] },
            another_action =&gt; { Does =&gt; [qw( +MyActionRole::Baz )] },
        },
        action_args  =&gt; {
            another_action =&gt; { customarg =&gt; 'arg1' },
        }
    );
    # has Catalyst::ActionRole::Foo and MyApp::ActionRole::Bar applied
    sub some_action : Local { ... }
    # has Catalyst::ActionRole::Foo and MyActionRole::Baz applied
    # and associated action class would get additional arguments passed
    sub another_action : Local { ... }
</pre> <h2>ATTRIBUTES</h2> <h3>_action_role_prefix</h3>
<p>This class attribute stores an array reference of role prefixes to search for role names in if they aren't prefixed with &quot;+&quot; or &quot;~&quot;. It defaults to &quot;[ 'Catalyst::ActionRole::' ]&quot;. See &quot;role prefix searching&quot;.</p> <h3>_action_roles</h3>
<p>This attribute stores an array reference of role names that will be applied to every action of this controller. It can be set by passing a &quot;action_roles&quot; argument to the constructor. The same expansions as for &quot;Does&quot; will be performed.</p> <h2>METHODS</h2> <h3>gather_action_roles(\%action_args)</h3>
<p>Gathers the list of roles to apply to an action with the given %action_args.</p> <h2>DEPRECATION NOTICE</h2>
<p>As of version 5.90013, Catalyst has merged this functionality into the core Catalyst::Controller. You should no longer use it for new development and we recommend switching to the core controller as soon as practical.</p> <h2>ROLE PREFIX SEARCHING</h2>
<p>Roles specified with no prefix are looked up under a set of role prefixes. The first prefix is always &quot;MyApp::ActionRole::&quot; (with &quot;MyApp&quot; replaced as appropriate for your application); the following prefixes are taken from the &quot;_action_role_prefix&quot; attribute.</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Alex J. G. BurzyXski &lt;ajgb@ajgb.net&gt;</li> <li>Jason Kohles &lt;email@jasonkohles.com&gt;</li> <li>William King &lt;william.king@quentustech.com&gt;</li> <li>NAKAGAWA Masaki &lt;masaki.nakagawa@gmail.com&gt;</li> <li>Joenio Costa &lt;joenio@cpan.org&gt;</li> <li>John Napiorkowski &lt;jjnapiork@cpan.org&gt;</li>
</ul>
