---
title: "MetaCPAN::Client::Pod(3)"
name: "metacpan-client-pod"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-pod/"
description: "MetaCPAN::Client::Pod – A Pod object"
---

<p>MetaCPAN::Client::Pod – A Pod object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  use MetaCPAN::Client;
  my $pod = MetaCPAN::Client-&gt;new-&gt;pod('Moo');
  print $pod-&gt;html;</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN pod entity object.</p> <h2>ATTRIBUTES</h2> <h3>request</h3>
<p>A MetaCPAN::Client::Request object (created in MetaCPAN::Client)</p> <h3>name</h3>
<p>The name of the module (probably always the value passed to the <b>pod()</b> method)</p> <h3>url_prefix</h3>
<p>Prefix to be passed through the url_prefix query parameter to the 'pod' endpoint</p> <h3>x_pod</h3>
<p>The raw pod extracted from the file.</p> <h3>html</h3>
<p>Formatted as an HTML chunk (No &lt;html&gt;...&lt;body&gt;)</p> <h3>x_markdown</h3>
<p>Converted to Markdown.</p> <h3>plain</h3>
<p>Formatted as plain text.</p>
<p>Get the plaintext version of the documentation</p>

<pre>  $pod = MetaCPAN::Client-&gt;new-&gt;pod( &quot;MetaCPAN::Client&quot; );
  print $pod-&gt;plain;
</pre> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
