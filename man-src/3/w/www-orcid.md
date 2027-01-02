---
title: "WWW::ORCID(3)"
name: "www-orcid"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-orcid/"
description: "WWW::ORCID – A client for the ORCID 2.0 API"
---

<p>WWW::ORCID – A client for the ORCID 2.0 API</p> <h2>SYNOPSIS</h2>
<pre><code>    my $client = WWW::ORCID-&gt;new(client_id =&gt; "XXX", client_secret =&gt; "XXX");
    my $client = WWW::ORCID-&gt;new(client_id =&gt; "XXX", client_secret =&gt; "XXX", sandbox =&gt; 1);
    my $client = WWW::ORCID-&gt;new(client_id =&gt; "XXX", client_secret =&gt; "XXX", public =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>A client for the ORCID 2.x API.</p> <h2>STATUS</h2>
<p>The client is mostly complete. The 2.0 member API is implemented except &quot;notification-permission&quot;. The 2.0 public API is implemented except &quot;identifiers&quot; and &quot;status&quot;. The 2.1 member API has not yet been implemented.</p> <h2>CREATING A NEW INSTANCE</h2>
<p>The &quot;new&quot; method returns a new 2.0 API client.</p>
<p>Arguments to new:</p> <h3>&quot;client_id&quot;</h3>
<p>Your ORCID client id (required).</p> <h3>&quot;client_secret&quot;</h3>
<p>Your ORCID client secret (required).</p> <h3>&quot;version&quot;</h3>
<p>The only possible value at the moment is &quot;2.0&quot; which will load WWW::ORCID::API::v2_0 or WWW::ORCID::API::v2_0_public.</p> <h3>&quot;sandbox&quot;</h3>
<p>The client will use the API sandbox if set to 1.</p> <h3>&quot;public&quot;</h3>
<p>The client will use the ORCID public API &lt;https://pub.sandbox.orcid.org/v2.0&gt; if set to 1. Default is the ORCID member API &lt;https://pub.sandbox.orcid.org/v2.0&gt;.</p> <h3>&quot;transport&quot;</h3>
<p>Specify the HTTP client to use. Possible values are LWP or HTTP::Tiny. Default is LWP.</p> <h2>METHODS</h2>
<p>Please refer to the API clients WWW::ORCID::API::v2_0 and WWW::ORCID::API::v2_0_public for method documentation.</p> <h2>SEE ALSO</h2>
<p>&lt;https://api.orcid.org/v2.0/#/Member_API_v2.0&gt;</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p>
<p>Simeon Warner &quot;&lt;simeon.warner at cornell.edu&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
