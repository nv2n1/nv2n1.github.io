---
title: "CGI::Application::Plugin::ActionDispatch::Attributes(3)"
name: "cgi-application-plugin-actiondispatch-attributes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-actiondispatch-attributes/"
description: "CGI::Application::Plugin::ActionDispatch::Attributes – Hidden attribute support for CGI::Application"
---

<p>CGI::Application::Plugin::ActionDispatch::Attributes – Hidden attribute support for CGI::Application</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI::Application::Plugin::ActionDispatch::Attributes;
  sub CGI::Application::Protected : ATTR {
        my( $package, $referent, $attr, $data ) = @_;
        ...
  }
  CGI::Application::Plugin::ActionDispatch::Attributes::init();
  sub my_method Protected {
        ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module will add attribute support into CGI::Application. It will also not break mod_perl.</p>
<p>T</p>  <h2>AUTHOR</h2>
<p>Jason Yates, &lt;jaywhy@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006-2008 by Jason Yates</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
