---
title: "Web::Machine::Util::BodyEncoding(3)"
name: "web-machine-util-bodyencoding"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-machine-util-bodyencoding/"
description: "Web::Machine::Util::BodyEncoding – Module to handle body encoding"
---

<p>Web::Machine::Util::BodyEncoding – Module to handle body encoding</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use Web::Machine::Util::BodyEncoding;</code></pre><h2>DESCRIPTION</h2>
<p>This handles the body encoding.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;encode_body_if_set ( $resource, $response, $metadata )&quot;</dt> 
<dd>If the $response has a body, this will call &quot;encode_body&quot;.</dd> 
<dt>&quot;encode_body ( $resource, $response, $metadata )&quot;</dt> 
<dd>This will find the right encoding (from the 'Content-Encoding' entry in the $metadata HASH ref) and the right charset (from the 'Charset' entry in the $metadata HASH ref), then find the right transformers in the $resource. After that it will attempt to convert the charset and encode the body of the $response. Once completed it will set the &quot;Content-Length&quot; header in the response as well. <p><b>CAVEAT:</b> Note that currently this subroutine doesn't do anything when the body is returned as a CODE ref. This is a bug to be remedied in the future.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>bugs may be submitted through &lt;https://github.com/houseabsolute/webmachine-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
