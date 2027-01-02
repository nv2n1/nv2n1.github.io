---
title: "installdeb-hunspell(1)"
name: "installdeb-hunspell"
section: "1"
letter: "i"
url: "/docs/linux/man/1-installdeb-hunspell/"
description: "installdeb-hunspell – debhelper-like utility for maintainers of Debian packages"
---

<p>installdeb-hunspell – debhelper-like utility for maintainers of Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code> installdeb-hunspell [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>installdeb-hunspell</b> is a debhelper like program that is responsible for installing appropriate debhelper snippets in a package, according to the Debian Spell Dictionaries and Tools Policy.</p>
<p>For more details, see <br/> /usr/share/doc/dictionaries-common-dev/dsdt-policy.txt.gz</p>
<p>The actions executed by <b>installdeb-hunspell</b> are the following:</p>
<ul> <li>Maintainer Scripts <p><b>installdeb-hunspell</b> installs the necessary scraps of code in the <i>postinst</i> and <i>postrm</i> scripts.</p> </li> <li>Language info file <p><b>installdeb-hunspell</b> also checks a file containing</p> <p>information, called <i>debian/info-hunspell</i> or <i>debian/package.info-hunspell</i>. If this file is successfully parsed, it is installed in the <i>/var/lib/dictionaries-common/hunspell</i> directory.</p> </li> <li>Substvars substitutions <p>This script will populate a <i>substvars</i> file, so Depends line in control file can contain ${hunspell:Depends} to automatically care for dictionaries-common dependencies.</p> <p>This requires &quot;Build-Depends&quot; on at least dictionaries-common-dev 1.23.0 and is highly recommended.</p> </li> <li>Debconf files <p>As opposed to <b>installdeb-ispell</b> and <b>installdeb-wordlist</b>, neither <b>installdeb-aspell</b> nor <b>installdeb-hunspell</b> do anything related to debconf files, since both aspell and hunspell rely on the environment variable &quot;LANG&quot; for default dictionary selection instead of using symlinks set after a debconf question on dictionary installation. For that reason if you need to add debconf stuff with debhelper to your aspell or hunspell dictionary package do it in the usual way and call <b><a href="/docs/linux/man/1-dh_installdebconf/">dh_installdebconf</a></b>(1) as for any other package.</p> </li>
</ul> <h2>OPTIONS</h2>
<p>The usual <b>dephelper</b>(1) options are accepted.</p> <h2>NOTES</h2>
<p>This program is not part of debhelper, although it is intended to be used in hunspell dictionary packages using debhelper in its building.</p> <h2>SEE ALSO</h2>
<p><b>debhelper</b>(1), dictionaries-common.checklist, dsdt-policy.txt</p>
<p>This program is part of the dictionaries-common-dev package. It is intended to be used by maintainers of hunspell dictionary packages for Debian. See the documentation under /usr/share/doc/dictionaries-common-dev.</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere, Agustin Martin</p>
