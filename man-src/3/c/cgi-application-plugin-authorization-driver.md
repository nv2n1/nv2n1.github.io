---
title: "CGI::Application::Plugin::Authorization::Driver(3)"
name: "cgi-application-plugin-authorization-driver"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authorization-driver/"
description: "CGI::Application::Plugin::Authorization::Driver – Base module for building driver classes for CGI::Application::Plugin::Authorization"
---

<p>CGI::Application::Plugin::Authorization::Driver – Base module for building driver classes for CGI::Application::Plugin::Authorization</p> <h2>SYNOPSIS</h2>
<pre><code> package CGI::Application::Plugin::Authorization::Driver::MyDriver;
 use base qw(CGI::Application::Plugin::Authorization::Driver);
  sub authorize_user {
      my $self = shift;
      my @params = @_;
      if ( &gt;&gt;&gt; Valid Access Permissions &lt;&lt;&lt; ) {
          return 1;
      }
      return;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a base class for all driver classes for the CGI::Application::Plugin::Authorization plugin. Each driver class is required to provide only one method to authorize the given parameters. Often this will be a list of groups that the user needs to be a part of, although it could be anything.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This is a constructor that can create a new Driver object. It requires an Authorization object as its first parameter, and any number of other parameters that will be used as options depending on which Driver object is being created. You shouldn't need to call this as the Authorization plugin takes care of creating Driver objects.</p> <h3>initialize</h3>
<p>This method will be called right after a new Driver object is created. So any startup customizations can be dealt with here.</p> <h3>options</h3>
<p>This will return a list of options that were provided when this driver was configured by the user.</p> <h3>find_option</h3>
<p>This method will search the Driver options for a specific key and return the value it finds. This method assumes that the Driver configuration contains a hash of information. If it does not, then you will have to parse the option manually in the subclass.</p> <h3>authz</h3>
<p>This will return the underlying CGI::Application::Plugin::Authorization object. In most cases it will not be necessary to access this.</p> <h3>username</h3>
<p>This will return the name of the current logged in user by calling the &quot;username&quot; method documented in CGI::Application::Plugin::Authorization.</p> <h3>authorize</h3>
<pre> # User must be in the admin group to have access to this runmode
 return $self-&gt;authz-&gt;forbidden unless $self-&gt;authz-&gt;authorize('admin');
</pre>
<p>This method will verify that the currently logged in user (as found through username) passes the authorization checks based on the given parameters, usually a list of groups.</p> <h3>authorize_user</h3>
<p>This method needs to be provided by the driver class. It needs to be an object method that accepts a username, followed by a list of parameters, and will verify that the user passes the authorization checks based on the given parameters. It should return a true value if the checks succeed.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authorization, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
