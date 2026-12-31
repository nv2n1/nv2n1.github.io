---
title: "apt-secure(8)"
name: "apt-secure"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-secure/"
description: "apt-secure – Archive authentication support for APT"
---

<p>apt-secure – Archive authentication support for APT</p> <h2>DESCRIPTION</h2>
<p>Starting with version 0.6, <b>APT</b> contains code that does signature checking of the Release file for all repositories. This ensures that data like packages in the archive can't be modified by people who have no access to the Release file signing key. Starting with version 1.1 <b>APT</b> requires repositories to provide recent authentication information for unimpeded usage of the repository. Since version 1.5 changes in the information contained in the Release file about the repository need to be confirmed before APT continues to apply updates from this repository.</p>
<p>Note: All APT-based package management front-ends like <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b>aptitude</b>(8) and <b><a href="/docs/linux/man/8-synaptic/">synaptic</a></b>(8) support this authentication feature, so this manpage uses APT to refer to them all for simplicity only.</p> <h2>USER CONFIGURATION</h2>
<p>Keys should usually be included inside their corresponding .sources by embedding the ASCII-armored key in the Signed-By option. To do so, replace the empty line with a dot, and then indent all lines by two spaces. See <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) for more information.</p>
<p>Alternatively, keys may be placed in /etc/apt/keyrings for local keys, or /usr/share/keyrings for keys managed by packages, and then referenced by Signed-By: /etc/apt/keyrings/example-archive-keyring.asc option in a .sources file or using deb [signed-by=/etc/apt/keyrings/example-archive-keyring.asc] ... in the legacy .list format. This may be useful for APT versions prior to 2.4, which do not support embedded keys. ASCII-armored keys must use an extension of .asc, and unarmored keys an extension of .gpg.</p>
<p>To generate keys suitable for use in APT using GnuPG, you will need to use the <b>gpg --export-options export-minimal [--armor] --export</b> command. Earlier solutions involving <b>--keyring file --import</b> no longer work with recent GnuPG versions as they use a new internal format (&quot;GPG keybox database&quot;).</p>
<p>Note that a default installation already contains all keys to securely acquire packages from the default repositories, so managing keys is only needed if third-party repositories are added. The <b>extrepo</b> package can be used to manage several external repositories with ease.</p> <h2>UNSIGNED REPOSITORIES</h2>
<p>If an archive has an unsigned Release file or no Release file at all current APT versions will refuse to download data from them by default in <b>update</b> operations and even if forced to download front-ends like <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) will require explicit confirmation if an installation request includes a package from such an unauthenticated archive.</p>
<p>You can force all APT clients to raise only warnings by setting the configuration option <b>Acquire::AllowInsecureRepositories</b> to true. Individual repositories can also be allowed to be insecure via the <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) option allow-insecure=yes. Note that insecure repositories are strongly discouraged and all options to force apt to continue supporting them will eventually be removed. Users also have the <b>Trusted</b> option available to disable even the warnings, but be sure to understand the implications as detailed in <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5).</p>
<p>A repository which previously was authenticated but would loose this state in an <b>update</b> operation raises an error in all APT clients irrespective of the option to allow or forbid usage of insecure repositories. The error can be overcome by additionally setting <b>Acquire::AllowDowngradeToInsecureRepositories</b> to true or for Individual repositories with the <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) option allow-downgrade-to-insecure=yes.</p> <h2>SIGNED REPOSITORIES</h2>
<p>The chain of trust from an APT archive to the end user is made up of several steps. <b>apt-secure</b> is the last step in this chain; trusting an archive does not mean that you trust its packages not to contain malicious code, but means that you trust the archive maintainer. It's the archive maintainer's responsibility to ensure that the archive's integrity is preserved.</p>
<p>apt-secure does not review signatures at a package level. If you require tools to do this you should look at <b>debsig-verify</b> and <b>debsign</b> (provided in the debsig-verify and devscripts packages respectively).</p>
<p>The chain of trust in Debian starts (e.g.) when a maintainer uploads a new package or a new version of a package to the Debian archive. In order to become effective, this upload needs to be signed by a key contained in one of the Debian package maintainer keyrings (available in the debian-keyring package). Maintainers' keys are signed by other maintainers following pre-established procedures to ensure the identity of the key holder. Similar procedures exist in all Debian-based distributions.</p>
<p>Once the uploaded package is verified and included in the archive, the maintainer signature is stripped off, and checksums of the package are computed and put in the Packages file. The checksums of all of the Packages files are then computed and put into the Release file. The Release file is then signed by the archive key for this Ubuntu release, and distributed alongside the packages and the Packages files on Ubuntu mirrors. The keys are in the Ubuntu archive keyring available in the ubuntu-keyring package.</p>
<p>End users can check the signature of the Release file, extract a checksum of a package from it and compare it with the checksum of the package they downloaded by hand - or rely on APT doing this automatically.</p>
<p>Notice that this is distinct from checking signatures on a per package basis. It is designed to prevent two possible attacks:</p>

<p>•Network &quot;man in the middle&quot; attacks. Without signature checking, malicious agents can introduce themselves into the package download process and provide malicious software either by controlling a network element (router, switch, etc.) or by redirecting traffic to a rogue server (through ARP or DNS spoofing attacks).</p>

<p>•Mirror network compromise. Without signature checking, a malicious agent can compromise a mirror host and modify the files in it to propagate malicious software to all users downloading packages from that host.</p>
<p>However, it does not defend against a compromise of the master server itself (which signs the packages) or against a compromise of the key used to sign the Release files. In any case, this mechanism can complement a per-package signature.</p> <h2>INFORMATION CHANGES</h2>
<p>A Release file contains beside the checksums for the files in the repository also general information about the repository like the origin, codename or version number of the release.</p>
<p>This information is shown in various places so a repository owner should always ensure correctness. Further more user configuration like <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5) can depend and make use of this information. Since version 1.5 the user must therefore explicitly confirm changes to signal that the user is sufficiently prepared e.g. for the new major release of the distribution shipped in the repository (as e.g. indicated by the codename).</p> <h2>REPOSITORY CONFIGURATION</h2>
<p>If you want to provide archive signatures in an archive under your maintenance you have to:</p>

<p>•<i>Create a toplevel Release file</i>, if it does not exist already. You can do this by running <b>apt-ftparchive release</b> (provided in apt-utils).</p>

<p>•<i>Sign it</i>. You can do this by running <b>gpg --clearsign -o InRelease Release</b> and <b>gpg -abs -o Release.gpg Release</b>.</p>

<p>•<i>Publish the key fingerprint</i>, so that your users will know what key they need to import in order to authenticate the files in the archive. It is best to ship your key in its own keyring package like Ubuntu does with ubuntu-keyring to be able to distribute updates and key transitions automatically later.</p>

<p>•<i>Provide instructions on how to add your archive and key</i>. If your users can't acquire your key securely the chain of trust described above is broken. How you can help users add your key depends on your archive and target audience ranging from having your keyring package included in another archive users already have configured (like the default repositories of their distribution) to leveraging the web of trust.</p>
<p>Whenever the contents of the archive change (new packages are added or removed) the archive maintainer has to follow the first two steps outlined above.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5), <b><a href="/docs/linux/man/1-apt-ftparchive/">apt-ftparchive</a></b>(1), <b>debsign</b>(1), <b>debsig-verify</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
<p>For more background information you might want to review the <b>Debian Security Infrastructure</b>[1] chapter of the Securing Debian Manual (also available in the harden-doc package) and the <b>Strong Distribution HOWTO</b>[2] by V. Alex Brennen.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[3]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p>APT was written by the APT team &lt;apt@packages.debian.org&gt;.</p> <h2>MANPAGE AUTHORS</h2>
<p>This man-page is based on the work of Javier Fernández-Sanguino Peña, Isaac Jones, Colin Walters, Florian Weimer and Michael Vogt.</p> <h2>AUTHORS</h2>
<p><b>Jason Gunthorpe</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Debian Security Infrastructure</dd>
</dl>
<p>https://www.debian.org/doc/manuals/securing-debian-manual/ch07</p>
<dl> 
<dt> 2.</dt> 
<dd>Strong Distribution HOWTO</dd>
</dl>
<p>http://www.cryptnet.net/fdp/crypto/strong_distro.html</p>
<dl> 
<dt> 3.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
