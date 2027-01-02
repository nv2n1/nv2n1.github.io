---
title: "dpt-debian-upstream(1)"
name: "dpt-debian-upstream"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-debian-upstream/"
description: "dpt-debian-upstream – convert resources from META.{json,yml} to debian/upstream/metadata"
---

<p>dpt-debian-upstream – convert resources from META.{json,yml} to debian/upstream/metadata</p> <h2>SYNOPSIS</h2>
<pre><code>dpt debian-upstream</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt debian-upstream</b> reads information from <i>META.json</i> or <i>META.yml</i> and writes it to <i>debian/upstream/metadata</i>, according to the UpstreamMetaData specification.</p>
<p>Please, note that upstream links will be switched to https URLs.</p> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Meta::Spec</li> <li>UpstreamMetaData &lt;https://wiki.debian.org/UpstreamMetadata&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright 2013-2024, gregor herrmann gregoa@debian.org</dt> 
 
<dt>Copyright 2016, Alex Muntada alexm@alexm.org</dt> 

</dl>
<p>This program is free software and can be distributed under the same terms as Perl.</p>
