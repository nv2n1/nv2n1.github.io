---
title: "CPAN::Audit::DB(3)"
name: "cpan-audit-db"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-audit-db/"
description: "CPAN::Audit::DB – the CPAN Security Advisory data as a Perl data structure, mostly for CPAN::Audit"
---

<p>CPAN::Audit::DB – the CPAN Security Advisory data as a Perl data structure, mostly for CPAN::Audit</p> <h2>SYNOPSIS</h2>
<p>This module is primarily used by CPAN::Audit.</p><pre><code>        use CPAN::Audit::DB;
        my $db = CPAN::Audit::DB-&gt;db;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;db&quot; subroutine returns the CPAN Security Advisory (CPANSA) reports as a Perl data structure. However, anything can use this.</p>
<p>Each release also comes with a <i>.gpg</i> file that has the signature for the file. If you cannot confirm that the module file has the right signature, it might have been corrupted or modified.</p>
<p>This module is available outside of CPAN as a release on GitHub: &lt;https://github.com/briandfoy/cpan-security-advisory/releases&gt;. Each release on GitHub includes an attestation.</p>
<p>There is also a JSON file that provides the same datastructure.</p> <h3>Subroutines</h3>
<p>There is exactly one subroutine:</p>
<dl> 
<dt>•</dt> 
<dd>db <p>Returns the hashref of all the CPANSA reports.</p> </dd>
</dl> <h2>VERIFYING</h2>
<p>This distribution now uses GitHub Attestations &lt;https://github.blog/2024-05-02-introducing-artifact-attestations-now-in-public-beta/&gt;, which allow you to verify that the archive file you have was made from the official repo.</p>
<p>You need a GitHub account and the gh tool &lt;https://github.com/larsks/ghcli&gt;.</p>

<pre>        # download the distro file from GitHub, MetaCPAN, or a CPAN mirror
        $ gh auth login
        ...follow instructions...
        $ gh attestation verify CPANSA-DB-20241111.tar.gz --owner briandfoy
</pre>
<p>Additionally, each release codes with GPG signature that allows you to verify that this. The key is the same one used when the database was distributed with CPAN::Audit:</p>

<pre>        $ gpg --verify lib/CPANSA/DB.pm.gpg lib/CPANSA/DB.pm
        gpg: Signature made Mon Nov 18 11:00:10 2024 EST
        gpg:                using RSA key 75AAB42CBA0D7F37F0D6886DF83F8D5E878B6041
        gpg: Good signature from &quot;CPAN::Audit (brian d foy) (https://github.com/briandfoy/cpan-audit) &lt;bdfoy@cpan.org&gt;&quot; [ultimate]
</pre> <h2>SEE ALSO</h2>
<p>Everything is managed in GitHub:</p>
<dl> 
<dt>•</dt> 
<dd>&lt;https://github.com/briandfoy/cpan-security-advisory/releases&gt;</dd>
</dl>
