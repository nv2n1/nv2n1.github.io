---
title: "Mason::Result(3)"
name: "mason-result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-result/"
description: "Mason::Result – Result returned from Mason request"
---

<p>Mason::Result – Result returned from Mason request</p> <h2>SYNOPSIS</h2>
<pre><code>    my $interp = Mason-&gt;new(...);
    my $output = $result-&gt;output;
    my $data   = $result-&gt;data;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class is returned from &quot;$interp-&gt;run&quot;. It contains the page output and any values set in &quot;$m-&gt;result&quot;. Plugins may add additional accessors.</p> <h2>METHODS</h2>
<dl> 
<dt>output</dt> 
<dd>The output of the entire page, unless out_method was defined in which case this will be empty.</dd> 
<dt>data</dt> 
<dd>A hashref of arbitrary data that can be set via  <pre>    $m-&gt;result-&gt;data-&gt;{'key'} = 'value';
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
