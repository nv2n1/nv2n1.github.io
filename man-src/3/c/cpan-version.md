---
title: "CPAN::Version(3)"
name: "cpan-version"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-version/"
description: "CPAN::Version – utility functions to compare CPAN versions"
---

<p>CPAN::Version – utility functions to compare CPAN versions</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Version;
  CPAN::Version-&gt;vgt("1.1","1.1.1");    # 1 bc. 1.1 &gt; 1.001001
  CPAN::Version-&gt;vlt("1.1","1.1");      # 0 bc. 1.1 not &lt; 1.1
  CPAN::Version-&gt;vcmp("1.1","1.1.1");   # 1 bc. first is larger
  CPAN::Version-&gt;vcmp("1.1.1","1.1");   # -1 bc. first is smaller
  CPAN::Version-&gt;readable(v1.2.3);      # "v1.2.3"
  CPAN::Version-&gt;vstring("v1.2.3");     # v1.2.3
  CPAN::Version-&gt;float2vv(1.002003);    # "v1.2.3"</code></pre><h2>DESCRIPTION</h2>
<p>This module mediates between some version that perl sees in a package and the version that is published by the CPAN indexer.</p>
<p>It's only written as a helper module for both CPAN.pm and CPANPLUS.pm.</p>
<p>As it stands it predates version.pm but has the same goal: make version strings visible and comparable.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
