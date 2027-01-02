---
title: "CGI::Application::Plugin::Authorization::Driver::Generic(3)"
name: "cgi-application-plugin-authorization-driver-generic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authorization-driver-generic/"
description: "CGI::Application::Plugin::Authorization::Driver::Generic – Generic Authorization driver"
---

<p>CGI::Application::Plugin::Authorization::Driver::Generic – Generic Authorization driver</p> <h2>SYNOPSIS</h2>
<pre><code> use base qw(CGI::Application);
 use CGI::Application::Plugin::Authorization;
 my %groupmap = (
     testuser =&gt; 'testgroup',
 );
 # See docs for authorize_user below for an explanation
 __PACKAGE__-&gt;authz-&gt;config(
     DRIVER =&gt; [ 'Generic', sub {
        my ($username,$group) = @_;
        return ($groupmap{$username} eq $group);
     } ],
 );</code></pre><h2>METHODS</h2> <h3>authorize_user</h3>
<p>This method accepts a username followed by a list of group names and will return true if the user belongs to at least one of the groups.</p>
<p>It does this by calling the provided callback with the username and a single group until a match is found.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authorization::Driver, CGI::Application::Plugin::Authorization, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
