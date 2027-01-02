---
title: "CGI::Application::Plugin::DebugScreen(3)"
name: "cgi-application-plugin-debugscreen"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-debugscreen/"
description: "CGI::Application::Plugin::DebugScreen – add Debug support to CGI::Application."
---

<p>CGI::Application::Plugin::DebugScreen – add Debug support to CGI::Application.</p> <h2>VERSION</h2>
<p>This documentation refers to CGI::Application::Plugin::DebugScreen version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI::Application::Plugin::DebugScreen;</code></pre><p>That is it! The fun starts when a run mode calls "die".</p><h2>DESCRIPTION</h2>
<p>This plug-in adds stack tracing support to CGI::Application similar in style to the Catalyst debug mode. In the event of the module calling &quot;die&quot;, a stack trace of the error is displayed. At each level of the stack links to the code and documentation are provided.</p>
<p>The stack trace functionality is deactivated unless the <b></b><b>$ENV</b><b>{CGI_APP_DEBUG}</b> environment variable is set. Therefore when your code is released, this plug-in does not need to be removed.</p>
<p>The links links to code and documentation are implemented using CGI::Application::Plugin::ViewCode, which will be loaded automatically if available. However these links are not supported in conjunction with CGI::Application::Dispatch.</p> <h2>DEPENDENCIES</h2>
<p>strict</p>
<p>warnings</p>
<p>CGI::Application</p>
<p>HTML::Template</p>
<p>Devel::StackTrace</p>
<p>IO::File</p>
<p>CGI::Application::Plugin::ViewCode</p>
<p>UNIVERSAL::require</p> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module. Please report problems to Atsushi Kobayashi (&lt;nekokak@cpan.org&gt;) Patches are welcome.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::ViewCode</p>
<p>Sledge::Plugin::DebugScreen</p>
<p>CGI::Carp::DebugScreen</p>
<p>Catalyst::Plugin::StackTrace</p> <h2>Thanks To</h2>
<p>MATSUNO Tokuhiro (MATSUNO)</p>
<p>Koichi Taniguchi (TANIGUCHI)</p>
<p>Masahiro Nagano (KAZEBURO)</p>
<p>Tomoyuki Misonou</p> <h2>AUTHOR</h2>
<p>Atsushi Kobayashi, &lt;nekokak@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Atsushi Kobayashi (&lt;nekokak@cpan.org&gt;). All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it <br/> under the same terms as Perl itself. See perlartistic.</p>
