---
title: "WWW::Selenium::Util(3)"
name: "www-selenium-util"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-selenium-util/"
description: "WWW::Selenium::Util – Utility code to help test using Selenium"
---

<p>WWW::Selenium::Util – Utility code to help test using Selenium</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>WWW::Selenium::Util contains utility functions to help use Selenium in your test scripts:</p><pre><code>  use WWW::Selenium::Util qw/server_is_running/;
  use Test::More;
  if (server_is_running) {
      plan tests =&gt; 1;
  }
  else {
      plan skip_all =&gt; "No selenium server found!";
      exit 0;
  }
  # ... your tests ...</code></pre><h2>NAME</h2>
<p>WWW::Selenium::Util - Utility code to help test using Selenium</p> <h2>FUNCTIONS</h2> <h3>server_is_running( $host, $port )</h3>
<p>Returns true if a Selenium server is running. The host and port parameters are optional, and default to &quot;localhost:4444&quot;.</p>
<p>Environment vars &quot;SRC_HOST&quot; and &quot;SRC_PORT&quot; can also be used to determine the server to check.</p> <h2>AUTHORS</h2>
<p>Written by Luke Closs &lt;selenium@5thplane.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright (c) 2007 Luke Closs &lt;lukec@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
