---
title: "CGI::Application::Plugin::Authorization::Driver::SimpleGroup(3)"
name: "cgi-application-plugin-authorization-driver-simplegroup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authorization-driver-simplegroup/"
description: "CGI::Application::Plugin::Authorization::Driver::SimpleGroup – Simple Group based Authorization driver"
---

<p>CGI::Application::Plugin::Authorization::Driver::SimpleGroup – Simple Group based Authorization driver</p> <h2>SYNOPSIS</h2>
<pre><code> use base qw(CGI::Application);
 use CGI::Application::Plugin::Authorization;
 __PACKAGE__-&gt;authz-&gt;config( 
       DRIVER =&gt; [ 'SimpleGroup' ],
       # You are responsible for setting a group param somehow!
       GET_USERNAME =&gt; sub { my $authz = shift; return $authz-&gt;cgiapp-&gt;session-&gt;param('group') },
 );</code></pre><h2>DESCRIPTION</h2>
<p>This driver achieves simplicity by assuming that the &quot;username&quot; method of CGI::Application::Plugin::Authorization will return a group rather than a username. Thus it can be directly compared with the list of authorized groups passed to authorize</p> <h2>EXAMPLE</h2>
<pre> use base qw(CGI::Application);
 use CGI::Application::Plugin::Authorization;
 __PACKAGE__-&gt;authz-&gt;config( 
    DRIVER =&gt; [ 'SimpleGroup' ],
    # You are responsible for setting a group param somehow!
    GET_USERNAME =&gt; sub {
        my $authz = shift;
        return $authz-&gt;cgiapp-&gt;session-&gt;param('group');
    },
 ); 
 sub cgiapp_prerun {
    my $self = shift;
    # here is an example of how you could set the
    # group param that will be tested later
    if ($ENV{REMOTE_USER} eq 'mark') {
        $self-&gt;session-&gt;param('group' =&gt; 'admin');
    }
 }
 sub my_runmode {
    my $self = shift;
 
    # make sure the user has 'admin' privileges
    return $self-&gt;authz-&gt;forbidden unless $self-&gt;authz-&gt;authorize('admin');
    # if we get here the user has 'admin' privileges
 }
</pre> <h2>METHODS</h2> <h3>authorize_user</h3>
<p><i>This method is not intended to be used directly. Just follow the SYNOPSIS</i>.</p>
<p>This method accepts a username followed by a list of group names and will return true if the user belongs to at least one of the groups.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authorization::Driver, CGI::Application::Plugin::Authorization, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006, Mark Stosberg. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
