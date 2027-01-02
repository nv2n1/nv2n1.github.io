---
title: "CGI::Application::Plugin::Authentication::Driver::Dummy(3)"
name: "cgi-application-plugin-authentication-driver-dummy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-dummy/"
description: "CGI::Application::Plugin::Authentication::Driver::Dummy – Dummy Authentication driver which lets anyone authenticate regardless of the password they provide"
---

<p>CGI::Application::Plugin::Authentication::Driver::Dummy – Dummy Authentication driver which lets anyone authenticate regardless of the password they provide</p> <h2>SYNOPSIS</h2>
<pre><code> use base qw(CGI::Application);
 use CGI::Application::Plugin::Authentication;
  __PACKAGE__-&gt;authen-&gt;config(
        DRIVER =&gt; 'Dummy',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This Driver is the anti-authentication driver, since it doesn't check the credentials at all, and just accepts whatever the user has entered. It can be useful in development, or if you want a guest based system without passwords.</p> <h2>EXAMPLE</h2>
<pre>  __PACKAGE__-&gt;authen-&gt;config(
        DRIVER =&gt; 'Dummy',
  );
</pre> <h2>METHODS</h2> <h3>verify_credentials</h3>
<p>This method will automatically return the first credential as the username without checking anything else.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, CGI::Application::Plugin::Authentication, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
