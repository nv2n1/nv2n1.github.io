---
title: "CGI::Test::Input::URL(3)"
name: "cgi-test-input-url"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-input-url/"
description: "CGI::Test::Input::URL – POST input encoded as application/x-www-form-urlencoded"
---

<p>CGI::Test::Input::URL – POST input encoded as application/x-www-form-urlencoded</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Input
 require CGI::Test::Input::URL;
 my $input = CGI::Test::Input::URL-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the input for HTTP POST requests, encoded as &quot;application/x-www-form-urlencoded&quot;.</p>
<p>Please see CGI::Test::Input for interface details.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Input</b>(3).</p>
