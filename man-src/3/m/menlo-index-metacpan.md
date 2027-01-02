---
title: "Menlo::Index::MetaCPAN(3)"
name: "menlo-index-metacpan"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menlo-index-metacpan/"
description: "Menlo::Index::MetaCPAN – Search index via MetaCPAN"
---

<p>Menlo::Index::MetaCPAN – Search index via MetaCPAN</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Common::Index::MetaCPAN;
  $index = CPAN::Common::Index::MetaCPAN-&gt;new({ include_dev =&gt; 1 });
  $index-&gt;search_packages({ package =&gt; "Moose", version =&gt; "1.1" });
  $index-&gt;search_packages({ package =&gt; "Moose", version_range =&gt; "&gt;= 1.1, &lt; 2" });</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a CPAN::Common::Index that searches for packages against the MetaCPAN API.</p>
<p>This backend supports searching modules with a version range (as specified in CPAN::Meta::Spec) which is translated into MetaCPAN search query.</p>
<p>There is also a support for <i>dev</i> release search, by passing &quot;include_dev&quot; parameter to the index object.</p>
<p>The result may include an optional field &quot;download_uri&quot; which suggests a specific mirror URL to download from, which can be &quot;backpan.org&quot; if the archive was deleted, or &quot;cpan.metacpan.org&quot; if the release date is within 1 day (because some mirrors might not have synced it yet).</p>
<p>There is no support for searching packages with a regular expression, nor searching authors.</p>
