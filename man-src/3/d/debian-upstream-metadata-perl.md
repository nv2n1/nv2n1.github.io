---
title: "Debian::Upstream::Metadata::Perl(3)"
name: "debian-upstream-metadata-perl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-upstream-metadata-perl/"
description: "Debian::Upstream::Metadata::Perl – debian/upstream/metadata for Perl modules"
---

<p>Debian::Upstream::Metadata::Perl -- debian/upstream/metadata for Perl modules</p> <h2>SYNOPSIS</h2>
<pre><code> use Debian::Upstream::Metadata::Perl;
 Debian::Upstream::Metadata::Perl-&gt;convert(
    CPAN::Meta-&gt;new('META.yaml'),
    'debian/upstream/metadata');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Debian::Upstream::Metadata::Perl&quot; is a helper module which can be used to convert the data in a CPAN::Meta object to a <i>debian/upstream/metadata</i> files, according to the UpstreamMetadata specification.</p>
<p>Please, note that upstream links will be switched to https URLs.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt>boil_down_meta (CPAN::Meta object)</dt> 
<dd>Extract and cleanup data from CPAN::Meta argument. <p>Returns a hash ref containing data suitable for Debian files.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>convert (CPAN::Meta object, filename)</dt> 
<dd>Not exported function, cf. SYNOPSIS.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Meta::Spec</li> <li>UpstreamMetadata &lt;https://wiki.debian.org/UpstreamMetadata&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright 2013-2026, gregor herrmann gregoa@debian.org</dt> 
 
<dt>Copyright 2016, Alex Muntada alexm@alexm.org</dt> 
 
<dt>Copyright 2022, Damyan Ivanov dmn@debian.org</dt> 
 
<dt>Copyright 2026, Dominique Dumont dod@debian.org</dt> 

</dl>
<p>This program is free software and can be distributed under the same terms as Perl.</p>
