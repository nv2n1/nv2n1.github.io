---
title: "MetaCPAN::Client::Distribution(3)"
name: "metacpan-client-distribution"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-distribution/"
description: "MetaCPAN::Client::Distribution – A Distribution data object"
---

<p>MetaCPAN::Client::Distribution – A Distribution data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dist = $mcpan-&gt;distribution('MetaCPAN-Client');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN distribution entity object.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The distribution's name.</p> <h3>bugs</h3>
<p>A hashref containing information about bugs reported in various issue trackers. The top-level keys are issue tracker names like &quot;rt&quot; or &quot;github&quot;. Each value is itself a hashref containing information about the bugs in that tracker. The keys vary between trackers, but this will always contain a &quot;source&quot; key, which is a URL for the tracker. There may also be keys containing counts such as &quot;active&quot;, &quot;closed&quot;, etc.</p> <h3>river</h3>
<p>A hashref containing &quot;CPAN River&quot; &lt;http://neilb.org/2015/04/20/river-of-cpan.html&gt; information about the distro. The hashref contains the following keys:</p>
<ul> <li>bucket <p>A positive or zero integer. The higher the number the farther upstream this distribution is.</p> </li> <li>immediate <p>The number of distributions that directly depend on this one.</p> </li> <li>total <p>The number of distributions that depend on this one, directly or indirectly.</p> </li>
</ul> <h2>METHODS</h2> <h3>rt</h3>
<p>Returns the hashref of data for the rt bug tracker. This defaults to an empty hashref.</p> <h3>github</h3>
<p>Returns the hashref of data for the github bug tracker. This defaults to an empty hashref.</p> <h3>metacpan_url</h3>
<p>Returns a link to the distribution page on MetaCPAN.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
