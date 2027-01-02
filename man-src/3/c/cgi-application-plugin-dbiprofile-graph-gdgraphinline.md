---
title: "CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline(3)"
name: "cgi-application-plugin-dbiprofile-graph-gdgraphinline"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-dbiprofile-graph-gdgraphinline/"
description: "CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline – Inlined GD Graph output for CAP:DBIProfile."
---

<p>CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline – Inlined GD Graph output for CAP:DBIProfile.</p> <h2>SYNOPSIS</h2>
<pre><code>    # in httpd.conf
    SetVar CAP_DBIPROFILE_GRAPHMODULE CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline
    PerlSetVar CAP_DBIPROFILE_GRAPHMODULE CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a GD::Graph::bars inlined graphing option for CAP:DBIProfile. Please note, inlined images are NOT supported by MSIE as of version 7. Mozilla, Firefox, Opera, Safari, and Konqueror are supported.</p>
<p>The following settings control the output:</p>
<dl> 
<dt>$CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline::FORMAT</dt> 
<dd>Output format. Defaults to &quot;png&quot;. One of &quot;png&quot;, &quot;gif&quot;, or &quot;jpeg&quot;. Any GD supported output format can be easily added.</dd> 
<dt>$CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline::WIDTH</dt> 
<dd>Width of output image. If you have problems with browser support for large inline images, reduce this.</dd> 
<dt>$CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline::HEIGHT</dt> 
<dd>Height of output image. If you have problems with browser support for large inline images, reduce this.</dd>
</dl> <h2>BUGS</h2>
<p>Microsoft Internet Explorer, as of versions 6 and 7, lacks support for the &quot;data: URI scheme&quot;, and thus lacks support for inline images.</p>
<p>Inline images max size is limited to the browsers max URI length. For example, on Opera, this used to be 4kb. If you hit this limit, you can change the size of the output to try to compensate.</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>GD::Graph</dt> 
 
<dt>MIME::Base64</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>CGI::Application::Plugin::DBIProfile</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Graph::HTML</dt> 

</dl> <h2>AUTHOR</h2>
<pre>    Joshua I Miller, L&lt;unrtst@cpan.org&gt;
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Joshua Miller, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
