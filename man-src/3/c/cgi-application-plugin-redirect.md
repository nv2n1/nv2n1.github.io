---
title: "CGI::Application::Plugin::Redirect(3)"
name: "cgi-application-plugin-redirect"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-redirect/"
description: "CGI::Application::Plugin::Redirect – Easy external redirects in CGI::Application"
---

<p>CGI::Application::Plugin::Redirect – Easy external redirects in CGI::Application</p> <h2>SYNOPSIS</h2>
<pre><code> package My::App;
 use CGI::Application::Plugin::Redirect;
 sub cgiapp_prerun {
     my $self = shift;
     if ( &lt;&lt; not logged in &gt;&gt; ) {
         return $self-&gt;redirect('login.html');
     }
 }
 sub byebye {
     my $self = shift;
     return $self-&gt;redirect('http://www.example.com/', '301 Moved Permanently');
 }</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides an easy way to do external redirects in CGI::Application. You don't have to worry about setting headers or worrying about return types, as that is all handled for you.</p>
<p>&quot;redirect&quot; does an external redirect, which means that the browser will receive a command to load a new page, and a fresh request will come in. If you just want to display the results of another runmode within the same module, then it is often sufficient to use the &quot;forward&quot; method in CGI::Application::Plugin::Forward instead.</p> <h2>METHODS</h2> <h3>redirect($url, $status)</h3>
<p>Interrupt the current request, and redirect to an external URL. If you happen to be inside a prerun method when you call this, the current runmode will automatically be short circuited so that it will not execute. As soon as all prerun method have finished, the redirect will happen without the runmode being executed.</p>
<p>The $status parameter is optional as the CGI module will default to something suitable.</p>

<pre>  return $self-&gt;redirect('http://www.example.com/');
  - or -
  return $self-&gt;redirect('http://www.example.com/', '301 Moved Permanently');
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application, CGI::Application::Plugin::Forward, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, Cees Hek. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED ORIMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSESSUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
