---
title: "MetaCPAN::Client::Release(3)"
name: "metacpan-client-release"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-release/"
description: "MetaCPAN::Client::Release – A Release data object"
---

<p>MetaCPAN::Client::Release – A Release data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>my $release = $mcpan-&gt;release('Moose');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN release entity object.</p> <h2>ATTRIBUTES</h2> <h3>status</h3>
<p>The release's status, &quot;latest&quot;, &quot;cpan&quot;, or &quot;backpan&quot;.</p> <h3>name</h3>
<p>The release's name, something like &quot;Moose-1.23&quot;.</p> <h3>date</h3>
<p>An ISO8601 datetime string like &quot;2016-11-19T12:41:46&quot; indicating when the release was uploaded.</p> <h3>author</h3>
<p>The PAUSE ID of the author who uploaded the release.</p> <h3>maturity</h3>
<p>This will be either &quot;released&quot; or &quot;developer&quot;.</p> <h3>main_module</h3>
<p>The release's main module name.</p> <h3>id</h3>
<p>The release's internal MetaCPAN id.</p> <h3>authorized</h3>
<p>A boolean indicating whether or not this was an authorized release.</p> <h3>download_url</h3>
<p>A URL for this release's distribution archive file.</p> <h3>checksum_sha256</h3>
<p>The sha256 hexdigest for this release's distribution archive file.</p> <h3>checksum_md5</h3>
<p>The md5 hexdigest for this release's distribution archive file.</p> <h3>first</h3>
<p>A boolean indicating whether or not this is the first release of this distribution.</p> <h3>archive</h3>
<p>The filename of the archive file for this release.</p> <h3>version</h3>
<p>The release's version.</p> <h3>version_numified</h3>
<p>The numified form of the release's version.</p> <h3>deprecated</h3>
<p>The deprecated field value for this release.</p> <h3>distribution</h3>
<p>The name of the distribution to which this release belongs. Something like &quot;Moose&quot;</p> <h3>abstract</h3>
<p>The abstract from this release's metadata.</p> <h3>dependency</h3>
<p>This is an arrayref of hashrefs. Each hashref contains the following keys:</p>
<ul> <li>phase <p>The phase to which this dependency belongs. This will be one of &quot;configure&quot;, &quot;build&quot;, &quot;runtime&quot;, &quot;test&quot;, or &quot;develop&quot;.</p> </li> <li>relationship <p>This will be one of &quot;requires&quot;, &quot;recommends&quot;, or &quot;suggests&quot;.</p> </li> <li>module <p>The name of the module which is depended on.</p> </li> <li>version <p>The required version of the dependency. This may be 0, indicating that any version is acceptable.</p> </li>
</ul> <h3>license</h3>
<p>An arrayref containing the license(s) under which this release has been made available. These licenses are represented by strings like &quot;perl_5&quot; or &quot;gpl2&quot;.</p> <h3>provides</h3>
<p>This an arrayref containing a list of all the modules provided by this distribution.</p> <h3>metadata</h3>
<p>This is a hashref containing metadata provided by the distribution. The exact contents of this hashref will vary across CPAN, but should largely conform to the spec defined by CPAN::Meta::Spec.</p> <h3>resources</h3>
<p>The resources portion of the release's metadata, returned as a hashref.</p> <h3>stat</h3>
<p>A hashref containing stat() all information about the release's archive file. The keys are:</p>
<ul> <li>mtime <p>The Unix epoch of the file's last modified time.</p> </li> <li>mode <p>The file's mode (as an integer, not an octal representation).</p> </li> <li>size <p>The file's size in bytes.</p> </li>
</ul> <h3>tests</h3>
<p>Returns a hashref of information about CPAN testers results for this release. The keys are &quot;pass&quot;, &quot;fail&quot;, &quot;unknown&quot;, and &quot;na&quot;. The values are the count of that particular result on CPAN Testers for this release.</p> <h2>METHODS</h2> <h3>changes</h3>
<p>Returns the Changes text for the release.</p> <h3>metacpan_url</h3>
<p>Returns a link to the release page on MetaCPAN.</p> <h3>contributors</h3>
<p>Returns a structure with release contributors info.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
