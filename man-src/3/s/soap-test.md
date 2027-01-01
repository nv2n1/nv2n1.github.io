---
title: "SOAP::Test(3)"
name: "soap-test"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-test/"
description: "SOAP::Test – Test framework for SOAP::Lite"
---

<p>SOAP::Test – Test framework for SOAP::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>  use SOAP::Test;
  SOAP::Test::Server::run_for('http://localhost/cgi-bin/soap.cgi');</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::Test provides simple framework for testing server implementations. Specify your address (endpoint) and run provided tests against your server. See t/1*.t for examples.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
