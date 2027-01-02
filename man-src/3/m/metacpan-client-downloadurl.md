---
title: "MetaCPAN::Client::DownloadURL(3)"
name: "metacpan-client-downloadurl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-downloadurl/"
description: "MetaCPAN::Client::DownloadURL – A Download URL data object"
---

<p>MetaCPAN::Client::DownloadURL – A Download URL data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $download_url = $mcpan-&gt;download_url('Moose');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN download_url entity object.</p> <h2>ATTRIBUTES</h2> <h3>checksum_sha256</h3>
<p>The sha256 hexdigest for the file.</p> <h3>checksum_md5</h3>
<p>The md5 hexdigest for the file.</p> <h3>date</h3>
<p>Returns the date of the release that this URL refers to.</p> <h3>distribution</h3>
<p>The name of the distribution.</p> <h3>download_url</h3>
<p>The actual download URL.</p> <h3>status</h3>
<p>The release status, which is something like &quot;latest&quot; or &quot;cpan&quot;</p> <h3>version</h3>
<p>The version number for the distribution.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
