---
title: "CGI::Test::Input::Multipart(3)"
name: "cgi-test-input-multipart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-input-multipart/"
description: "CGI::Test::Input::Multipart – POST input encoded as multipart/form-data"
---

<p>CGI::Test::Input::Multipart – POST input encoded as multipart/form-data</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Input
 require CGI::Test::Input::Multipart;
 my $input = CGI::Test::Input::Multipart-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the input for HTTP POST requests, encoded as &quot;multipart/form-data&quot;.</p>
<p>Please see CGI::Test::Input for interface details.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Input</b>(3).</p>
