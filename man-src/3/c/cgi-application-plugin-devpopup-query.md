---
title: "CGI::Application::Plugin::DevPopup::Query(3)"
name: "cgi-application-plugin-devpopup-query"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-devpopup-query/"
description: "CGI::Application::Plugin::DevPopup::Query – show CGI query in DevPopup window"
---

<p>CGI::Application::Plugin::DevPopup::Query – show CGI query in DevPopup window</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::DevPopup::Query;
    The rest of your application follows
    ...</code></pre><h2>DESCRIPTION</h2>
<p>This module is a plugin for CGI::Application::Plugin::DevPopup. Whenever used, it creates two sections in the DevPopup output. First section, &quot;<b>Current Run Mode</b>&quot;, shows name of run mode executed. Second section, &quot;<b>CGI Query</b>&quot;, contains a list of CGI query parameters and associated values passed to your CGI::Application.</p>
<p>See &quot;<b>query()</b>&quot; in CGI::Application and CGI.pm for more information about query parameters.</p> <h2>VERSION</h2>
<p>1.03</p> <h2>SUBROUTINES/METHODS</h2>
<p>No public methods for this module exist.</p> <h2>DEPENDENCIES</h2>
<p>CGI::Application::Plugin::DevPopup</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>N/A</p> <h2>DIAGNOSTICS</h2>
<p>N/A</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::DevPopup, CGI::Application</p> <h2>INCOMPATIBILITIES</h2>
<p>Not known.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Not known.</p> <h2>AUTHOR</h2>
<p>Serguei Trouchelle, &lt;mailto:stro@cpan.org&gt;</p>
<p>Most of code is based by CGI::Application::Plugin::DevPopup by Rhesa Rozendaal, &lt;mailto:rhesa@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is distributed under the same terms as Perl itself.</p>
<p>Copyright (c) 2009-2011 Serguei Trouchelle</p>
