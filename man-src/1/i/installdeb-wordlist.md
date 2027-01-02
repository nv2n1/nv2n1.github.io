---
title: "installdeb-wordlist(1)"
name: "installdeb-wordlist"
section: "1"
letter: "i"
url: "/docs/linux/man/1-installdeb-wordlist/"
description: "installdeb-wordlist – debhelper-like utility for maintainers of wordlist Debian packages"
---

<p>installdeb-wordlist – debhelper-like utility for maintainers of wordlist Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code> installdeb-wordlist [debhelper options] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>installdeb-wordlist</b> is a debhelper like program that is responsible for installing appropriate debconf config and templates files and debhelper snippets in a wordlist package, according to the Debian Spell Dictionaries and Tools Policy.</p>
<p>For more details, see <br/> /usr/share/doc/dictionaries-common-dev/dsdt-policy.txt.gz</p>
<p>The actions executed by <b>installdeb-wordlist</b> are the following:</p>
<ul> <li>Maintainer Scripts <p><b>installdeb-wordlist</b> installs the necessary scraps of code in the <i>postinst</i> and <i>postrm</i> scripts.</p> </li> <li>Language info file <p><b>installdeb-wordlist</b> also checks a file containing wordlist information, called <i>debian/info-wordlist</i> or <i>debian/package.info-wordlist</i>. If this file is successfully parsed, it is installed in the <i>/var/lib/dictionaries-common/wordlist</i> directory.</p> </li> <li>Substvars substitutions <p>This script will populate a <i>substvars</i> file, so Depends line in control file can contain ${wordlist:Depends} to automatically care for dictionaries-common dependencies.</p> <p>This requires &quot;Build-Depends&quot; on at least dictionaries-common-dev 1.23.0 and is highly recommended.</p> </li> <li>Debconf files</li>
</ul> <dl> 
<dt>o templates and config files</dt> 
<dd><b>installdeb-wordlist</b> installs the Policy compliant Debconf files from the information contained in the <i>info-wordlist</i> file. These files are created as <i>debian/config</i> (or <i>debian/package.config</i>) and <i>debian/templates</i> (or <i>debian/package.templates</i>). No intervention is needed here, since <b>installdeb-wordlist</b> will make a call to <b><a href="/docs/linux/man/1-dh_installdebconf/">dh_installdebconf</a></b>(1). <p>If the package needs to have special code in the <i>config</i> file, the maintainer should supply files called <i>debian/config.in</i> (or <i>debian/package.config.in</i>). In the <i>config.in</i> file, the string &quot;#DEBHELPER#&quot; must appear alone in one line and start at the first column. <b>installdeb-wordlist</b> will replace that token with the necessary Policy compliant code (this works with <i>config.in</i> is either a Bourne shell or Perl script).</p> <p>If the package needs to define its own questions via the <i>templates</i> file the maintainer should either supply files <i>debian/po-master.templates</i> (or <i>debian/package.po-master.templates</i>) together with the appropriate po files if the package handles template localization through po-debconf, or <i>debian/templates.in</i> (or <i>debian/package.templates.in</i>) otherwise. See the <b><a href="/docs/linux/man/7-po-debconf/">po-debconf</a></b>(7) manual page for more details and remember that the master templates name is now different.</p> <p>The templates defined in the <i>templates.in</i> or <i>po-master.templates</i> files are merged into the Policy compliant templates by installdeb-wordlist and a call to <b><a href="/docs/linux/man/1-dh_installdebconf/">dh_installdebconf</a></b>(1) is internally done.</p> </dd> 
<dt>o The elanguages template field</dt> 
<dd>This field is useful if you want to override the debconf languages string with something different (since the master string remains the same, this will not trigger a new debconf call) or if you really think that the languages string should be internationalized for your package. Note that for most packages the poor man default localization should be enough, and translators should have another priorities. <p>installdeb-wordlist default behavior is not adding an &quot;elanguages&quot; field to the templates file. If you want it added you have to call the script with the explicit <b>--write-elanguages</b> option.</p> <p>This field will be added with value taken from the &quot;Elanguage&quot; entry in the info file if present, or after the &quot;Language&quot; value otherwise. Note that this is useful only if:</p> </dd>
</dl> <dl> 
<dt>- You want to fix a buggy entry</dt> 
<dd>In this case just fill the &quot;Elanguage&quot; field in the info file with the new value. This will be shown at the debconf prompt.</dd> 
<dt>- You want to fully internationalize your entries</dt> 
<dd>In this case some black magic is needed at first time for smooth use,</dd>
</dl> <dl> 
<dt>(a) Run <b>installdeb-{ispell,wordlist} --no-installdebconf --write-elanguages</b> for every package whose string should be internationalized. Edit the created <i>.templates</i> files and remove the leading underscores in the elanguages entry if present.</dt> 
 
<dt>(b) Run <b>debconf-gettextize templates_to_be_internationalized</b>. Check that all the desired <i>.templates</i> files are in <i>debian/po/POTFILES.in</i> and remove old <i>.config</i> and <i>.templates</i> files.</dt> 
 
<dt>(c) Run again <b>installdeb-{ispell,wordlist} --no-installdebconf --write-elanguages</b> and <b>debconf-updatepo</b> (no edit here) to remove references to non-translatable strings. Check that the desired strings are in the po master file (<i>debian/po/templates.pot</i>) and remove <i>.config</i> and <i>.templates</i> files. You are done. If the master &quot;Elanguages&quot; string is changed, repeat (c) afterward.</dt> 

</dl>    <h2>OPTIONS</h2>
<p>The usual <b>dephelper</b>(1) options are accepted. Options below are specific to <b>installdeb-wordlist</b></p>
<dl> 
<dt><b>--no-installdebconf</b></dt> 
<dd>Do not run <b>dh_installdebconf</b> nor remove templates and config file.</dd> 
<dt><b>--no-pre-post</b></dt> 
<dd>Do not install {pre,post}{inst,rm} snippets.</dd> 
<dt><b>--write-elanguages</b></dt> 
<dd>Create the elanguages stuff.</dd> 
<dt><b>--debug</b></dt> 
<dd>Show some extra info.</dd>
</dl> <h2>NOTES</h2>
<p>This program is not part of debhelper, although it is intended to be used in wordlist packages using debhelper in its building.</p> <h2>SEE ALSO</h2>
<p><b>debhelper</b>(1), dictionaries-common.checklist, dsdt-policy.txt</p>
<p>This program is part of the dictionaries-common-dev package. It is intended to be used by maintainers of wordlist packages for Debian. See the documentation under /usr/share/doc/dictionaries-common-dev.</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere, Agustin Martin</p>
