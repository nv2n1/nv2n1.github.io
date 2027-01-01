---
title: "rpm-setup-autosign(1)"
name: "rpm-setup-autosign"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpm-setup-autosign/"
description: "rpm-setup-autosign – Set up automatic signing for rpmbuild"
---

<p><b>rpm-setup-autosign</b> - Set up automatic signing for rpmbuild</p> <h2>SYNOPSIS</h2>
<pre><code>rpm-setup-autosign [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>rpm-setup-autosign</b> is used to set up automatic signing from <b>rpmbuild</b>(1). It generates a user- and host-specific, passwordless OpenPGP key, configures <b>rpmbuild</b>(1) to use that key and exports the public key (aka certificate) for importing to the persistent <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) keyring.</p>
<p>The purpose of automatic signing is to make testing local builds painless. For distributing packages, it's recommended to use a separate signing account that cannot be compromised by a build.</p> <h2>OPTIONS</h2>
<p><b>-p</b> &lt;<b>gpg</b>|<b>sq</b>&gt;, <b>--prog</b> &lt;<b>gpg</b>|<b>sq</b>&gt;</p>
<p>Specify the signing program to use: GnuPG or Sequoia PGP's sq.</p> <h2>CONFIGURATION</h2>
<p>On successful completion, one or more of the following macros will be configured in the user's macro configuration file. See <b>rpm-config</b>(5) for details:</p>
<ul> <li><b>%_openpgp_autosign_id</b></li> <li><b>%_openpgp_sign</b></li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>FILES</h2>
<p><i>~/.config/rpm/rpmbuild-*.asc</i> <br/> <i>~/.config/rpm/macros</i></p> <h2>EXAMPLES</h2>
<p><b>rpm-setup-autosign -p sq</b></p>
<p>Set up <b>rpmbuild</b>(1) autosigning using Sequoia-sq.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b>rpmsign</b>(1) <b>rpmbuild</b>(1)</p>
<p><b>http://www.rpm.org/</b></p>
