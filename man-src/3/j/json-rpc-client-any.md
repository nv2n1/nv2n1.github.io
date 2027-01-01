---
title: "JSON::RPC::Client::Any(3)"
name: "json-rpc-client-any"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-client-any/"
description: "JSON::RPC::Client::Any – wrap in an available JSON RPC Client implementation"
---

<p>JSON::RPC::Client::Any -- wrap in an available JSON RPC Client implementation</p> <h2>SYNOPSIS</h2>
<pre><code> use JSON::RPC::Client::Any;
 my $c = JSON::RPC::Client::Any-&gt;new()
 ...</code></pre><h2>DESCRIPTION</h2>
<p><b>JSON::RPC::Client::Any</b> is a simple class, which finds an available JSON RPC client implementation and descends from it. It saves you the hassle of checking whether you have &quot;JSON::RPC::Client&quot; or &quot;JSON::RPC::Legacy::Client&quot; available.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JSON::RPC::Client</dt> 
 
<dt>JSON::RPC::Legacy::Client</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2013 Damyan Ivanov dmn@debian.org</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
