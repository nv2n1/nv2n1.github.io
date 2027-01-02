---
title: "XMLRPC::Test(3)"
name: "xmlrpc-test"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlrpc-test/"
description: "XMLRPC::Test – Test framework for XMLRPC::Lite"
---

<p>XMLRPC::Test – Test framework for XMLRPC::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>  use XMLRPC::Test;
  XMLRPC::Test::Server::run_for('http://localhost/cgi-bin/XMLRPC.cgi');</code></pre><h2>DESCRIPTION</h2>
<p>XMLRPC::Test provides simple framework for testing server implementations. Specify your address (endpoint) and run provided tests against your server. See t/1*.t for examples.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
