---
title: "CGI::Application::Plugin::Authentication::Driver::Authen::Simple(3)"
name: "cgi-application-plugin-authentication-driver-authen-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-authen-simple/"
description: "CGI::Application::Plugin::Authentication::Driver::Authen::Simple – Authen::Simple Authentication driver"
---

<p>CGI::Application::Plugin::Authentication::Driver::Authen::Simple – Authen::Simple Authentication driver</p> <h2>SYNOPSIS</h2>
<pre><code> use base qw(CGI::Application);
 use CGI::Application::Plugin::Authentication;
  __PACKAGE__-&gt;authen-&gt;config(
        DRIVER =&gt; [ 'Authen::Simple::Kerberos', realm =&gt; 'REALM.COMPANY.COM' ],
  );</code></pre><h2>DESCRIPTION</h2>
<p>This driver allows you to use any modules that following the Authen::Simple API. All options that you provide will be passed on to the given Authen::Simple module.</p> <h2>EXAMPLE</h2>
<pre>  __PACKAGE__-&gt;authen-&gt;config(
        DRIVER =&gt; [ 'Authen::Simple::CDBI', class =&gt; 'MyApp::Model::User' ],
  );
</pre> <h2>METHODS</h2> <h3>verify_credentials</h3>
<p>This method will test the provided credentials against the Authen::Simple module that was configured.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, CGI::Application::Plugin::Authentication, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
