---
title: "App::Info::HTTPD(3)"
name: "app-info-httpd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-httpd/"
description: "App::Info::HTTPD – Information about web servers on a system"
---

<p>App::Info::HTTPD – Information about web servers on a system</p> <h2>DESCRIPTION</h2>
<p>This subclass of App::Info is an abstract base class for subclasses that provide information about web servers. Its subclasses are required to implement its interface. See App::Info for a complete description and App::Info::HTTPD::Apache for an example implementation.</p> <h2>INTERFACE</h2>
<p>In addition to the methods outlined by its App::Info parent class, App::Info::HTTPD offers the following abstract methods</p> <h2>OBJECT METHODS</h2> <h3>httpd_root</h3>
<pre>  my $httpd_root = $app-&gt;httpd_root;
</pre>
<p>The root directory of the HTTPD server.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info, App::Info::HTTPD::Apache</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
