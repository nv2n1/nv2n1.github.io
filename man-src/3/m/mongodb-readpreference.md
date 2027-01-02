---
title: "MongoDB::ReadPreference(3)"
name: "mongodb-readpreference"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-readpreference/"
description: "MongoDB::ReadPreference – Encapsulate and validate read preferences"
---

<p>MongoDB::ReadPreference – Encapsulate and validate read preferences</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use MongoDB::ReadPreference;
    $rp = MongoDB::ReadPreference-&gt;new(); # mode: primary
    $rp = MongoDB::ReadPreference-&gt;new(
        mode     =&gt; 'primaryPreferred',
        tag_sets =&gt; [ { dc =&gt; 'useast' }, {} ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>A read preference indicates which servers should be used for read operations.</p>
<p>For core documentation on read preference see &lt;http://docs.mongodb.org/manual/core/read-preference/&gt;.</p> <h2>USAGE</h2>
<p>Read preferences work via two attributes: &quot;mode&quot; and &quot;tag_sets&quot;. The &quot;mode&quot; parameter controls the types of servers that are candidates for a read operation as well as the logic for applying the &quot;tag_sets&quot; attribute to further restrict the list.</p>
<p>The following terminology is used in describing read preferences:</p>
<ul> <li>candidates – based on &quot;mode&quot;, servers that could be suitable, based on &quot;tag_sets&quot; and other logic</li> <li>eligible – these are candidates that match &quot;tag_sets&quot;</li> <li>suitable – servers that meet all criteria for a read operation</li>
</ul> <h3>Read preference modes</h3>
<p><i>primary</i></p>
<p>Only an available primary is suitable. &quot;tag_sets&quot; do not apply and must not be provided or an exception is thrown.</p>
<p><i>secondary</i></p>
<p>All secondaries (and <b>only</b> secondaries) are candidates, but only eligible candidates (i.e. after applying &quot;tag_sets&quot;) are suitable.</p>
<p><i>primaryPreferred</i></p>
<p>Try to find a server using mode &quot;primary&quot; (with no &quot;tag_sets&quot;). If that fails, try to find one using mode &quot;secondary&quot; and the &quot;tag_sets&quot; attribute.</p>
<p><i>secondaryPreferred</i></p>
<p>Try to find a server using mode &quot;secondary&quot; and the &quot;tag_sets&quot; attribute. If that fails, try to find a server using mode &quot;primary&quot; (with no &quot;tag_sets&quot;).</p>
<p><i>nearest</i></p>
<p>The primary and all secondaries are candidates, but only eligible candidates (i.e. after applying &quot;tag_sets&quot; to all candidates) are suitable.</p>
<p><b>NOTE</b>: in retrospect, the name &quot;nearest&quot; is misleading, as it implies a choice based on lowest absolute latency or geographic proximity, neither which are true.</p>
<p>The &quot;nearest&quot; mode merely includes both primaries and secondaries without any preference between the two. All are filtered on &quot;tag_sets&quot;. Because of filtering, servers might not be &quot;closest&quot; in any sense. And if multiple servers are suitable, one is randomly chosen based on the rules for server selection, which again might not be the closest in absolute latency terms.</p> <h3>Tag set matching</h3>
<p>The &quot;tag_sets&quot; parameter is a list of tag sets (i.e. key/value pairs) to try in order. The first tag set in the list to match <b>any</b> candidate server is used as the filter for all candidate servers. Any subsequent tag sets are ignored.</p>
<p>A read preference tag set (&quot;T&quot;) matches a server tag set (&quot;S&quot;) – or equivalently a server tag set (&quot;S&quot;) matches a read preference tag set (&quot;T&quot;) — if &quot;T&quot; is a subset of &quot;S&quot; (i.e. &quot;T ⊆ S&quot;).</p>
<p>For example, the read preference tag set &quot;{ dc =&gt; 'ny', rack =&gt; 2 }&quot; matches a secondary server with tag set &quot;{ dc =&gt; 'ny', rack =&gt; 2, size =&gt; 'large' }&quot;.</p>
<p>A tag set that is an empty document – &quot;{}&quot; – matches any server, because the empty tag set is a subset of any tag set.</p> <h2>ATTRIBUTES</h2> <h3>mode</h3>
<p>The read preference mode determines which server types are candidates for a read operation. Valid values are:</p>
<ul> <li>primary</li> <li>primaryPreferred</li> <li>secondary</li> <li>secondaryPreferred</li> <li>nearest</li>
</ul> <h3>tag_sets</h3>
<p>The &quot;tag_sets&quot; parameter is an ordered list of tag sets used to restrict the eligibility of servers, such as for data center awareness.</p>
<p>The application of &quot;tag_sets&quot; varies depending on the &quot;mode&quot; parameter. If the &quot;mode&quot; is 'primary', then &quot;tag_sets&quot; must not be supplied.</p> <h3>max_staleness_seconds</h3>
<p>The &quot;max_staleness_seconds&quot; parameter represents the maximum replication lag in seconds (wall clock time) that a secondary can suffer and still be eligible for reads. The default is -1, which disables staleness checks.</p>
<p>If the &quot;mode&quot; is 'primary', then &quot;max_staleness_seconds&quot; must not be supplied.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
