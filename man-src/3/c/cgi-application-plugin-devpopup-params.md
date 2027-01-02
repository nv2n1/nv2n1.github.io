---
title: "CGI::Application::Plugin::DevPopup::Params(3)"
name: "cgi-application-plugin-devpopup-params"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-devpopup-params/"
description: "CGI::Application::Plugin::DevPopup::Params – show CGI::Application parameters in DevPopup window"
---

<p>CGI::Application::Plugin::DevPopup::Params – show CGI::Application parameters in DevPopup window</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::DevPopup::Params;
    The rest of your application follows
    ...</code></pre><h2>DESCRIPTION</h2>
<p>This module is a plugin for CGI::Application::Plugin::DevPopup. Whenever used, it creates a &quot;Params&quot; section in the DevPopup output. This section contains a list of CGI::Application parameters set by &quot;param&quot; method. Internal DevPopup parameters are omitted from output, since it's unlikely that you need them.</p>
<p>See &quot;<b>param()</b>&quot; in CGI::Application for parameters description.</p> <h2>VERSION</h2>
<p>1.01</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::DevPopup, CGI::Application</p> <h2>INCOMPATIBILITIES</h2>
<p>Not known.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Not known.</p> <h2>AUTHOR</h2>
<p>Serguei Trouchelle, stro@cpan.org</p>
<p>Most of code is based by CGI::Application::Plugin::DevPopup by Rhesa Rozendaal, rhesa@cpan.org</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is distributed under the same terms as Perl itself.</p>
<p>Copyright (c) 2009 Serguei Trouchelle</p>
