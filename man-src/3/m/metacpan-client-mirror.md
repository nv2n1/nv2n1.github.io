---
title: "MetaCPAN::Client::Mirror(3)"
name: "metacpan-client-mirror"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-mirror/"
description: "MetaCPAN::Client::Mirror – A Mirror data object"
---

<p>MetaCPAN::Client::Mirror – A Mirror data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $mirror = $mcpan-&gt;mirror('eutelia.it');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN mirror entity object.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The name of the mirror, which is what you passed</p> <h3>org</h3>
<p>The organization that maintains the mirror.</p> <h3>ftp</h3>
<p>An FTP url for the mirror.</p> <h3>rsync</h3>
<p>An rsync url for the mirror.</p> <h3>src</h3> <h3>city</h3>
<p>The city where the mirror is located.</p> <h3>country</h3>
<p>The name of the country where the mirror is located.</p> <h3>ccode</h3>
<p>The ISO country code for the mirror's country.</p> <h3>aka_name</h3> <h3>tz</h3> <h3>note</h3> <h3>dnsrr</h3> <h3>region</h3> <h3>inceptdate</h3> <h3>freq</h3> <h3>continent</h3> <h3>http</h3> <h3>reitredate</h3> <h3>A_or_CNAME</h3> <h3>contact</h3>
<p>Array-Ref.</p> <h3>location</h3>
<p>Array-Ref.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
