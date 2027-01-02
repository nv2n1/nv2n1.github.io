---
title: "CGI::Application::Plugin::DBIProfile::Graph::SVGTT(3)"
name: "cgi-application-plugin-dbiprofile-graph-svgtt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-dbiprofile-graph-svgtt/"
description: "CGI::Application::Plugin::DBIProfile::Graph::SVGTT – SVT::TT::Graph::Bar Graph output for CAP:DBIProfile."
---

<p>CGI::Application::Plugin::DBIProfile::Graph::SVGTT – SVT::TT::Graph::Bar Graph output for CAP:DBIProfile.</p> <h2>SYNOPSIS</h2>
<pre><code>    # in httpd.conf
    SetVar CAP_DBIPROFILE_GRAPHMODULE CGI::Application::Plugin::DBIProfile::Graph::SVGTT
    PerlSetVar CAP_DBIPROFILE_GRAPHMODULE CGI::Application::Plugin::DBIProfile::Graph::SVGTT
    # in your CGI::Application subclass (needed to install callback)
    use CGI::Application;
    use CGI::Application::Plugin::DBIProfile::Graph::SVGTT;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a SVG::TT::Graph::Bars graphing option for CAP:DBIProfile.</p>
<p>This also provides an example of non-inline graphs for DBIProfile.</p>
<p>The following settings control the output:</p>
<dl> 
<dt>$CGI::Application::Plugin::DBIProfile::Graph::SVGTT::WIDTH</dt> 
<dd>Width of output image.</dd> 
<dt>$CGI::Application::Plugin::DBIProfile::Graph::SVGTT::HEIGHT</dt> 
<dd>Height of output image.</dd>
</dl> <h2>REQUIREMENTS</h2>
<dl> 
<dt>SVG::TT::Graph</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>SVG::TT::Graph::Bar</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Graph::HTML</dt> 

</dl> <h2>AUTHOR</h2>
<pre>    Joshua I Miller, L&lt;unrtst@cpan.org&gt;
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Joshua Miller, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
