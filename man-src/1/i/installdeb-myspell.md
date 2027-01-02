---
title: "installdeb-myspell(1)"
name: "installdeb-myspell"
section: "1"
letter: "i"
url: "/docs/linux/man/1-installdeb-myspell/"
description: "installdeb-myspell – debhelper-like helper for Debian packages containing myspell/hunspell dictionaries or Openoffice.org thesauri/hyphenation files."
---

<p>installdeb-myspell – debhelper-like helper for Debian packages containing myspell/hunspell dictionaries or Openoffice.org thesauri/hyphenation files.</p> <h2>SYNOPSIS</h2>
<pre><code> installdeb-myspell [--srcdir=dir] [options] [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>installdeb-myspell</b> is a debhelper like program to help installing myspell/hunspell dicts as well as Openoffice.org thesauri or hyphenation files, after contents of an <i>info-myspell</i> file whose format is that for old Openoffice.org 2. This program may also create and install dictionaries in Chromium hunspell binary dic format (<i>.bdic</i>) if <b>--bdic</b> option is set. All this needs the <b>--srcdir</b> option enabled.</p>
<p>Note that unless <b>--srcdir</b> option this program will do nothing.</p>
<p>For more details, see <i>/usr/share/doc/dictionaries-common/dsdt-policy.txt</i>.</p>
<p>The actions executed by <b>installdeb-myspell</b> are the following (only some of them are done if not in o2 compatibility mode):</p>
<dl> 
<dt>Maintainer Scripts</dt> 
<dd><b>installdeb-myspell</b> installs the necessary scraps of code in the <i>postinst</i> and <i>postrm</i> scripts. No snippets are currently installed.</dd> 
<dt>Language info file</dt> 
<dd><b>installdeb-myspell</b> will look for a file named <i>debian/info-myspell</i> or <i>debian/package.info-myspell</i>. That file contains myspell/hunspell dictionary, OOO thesauri or hyphenation information with lines like <p>TYPE LANG COUNTRY NAME</p> <p>A typical <i>info-myspell</i> file for a myspell/hunspell dictionary will contain something like</p>  <pre> # Spanish variants
 DICT es ES es_ES
 DICT es AR es_ES
 ...
    </pre> <p>while will, for a typical hyphenation file, be something like</p>  <pre> # Danish hyphenation
 HYPH da DK hyph_da_DK
    </pre> <p>or for a sample thesaurus,</p>  <pre> THES en US th_en_US
    </pre> <p>all with no leading whitespace. Commented lines are allowed.</p> </dd> 
<dt>Dictionary, thesaurus and hyphenation files installation</dt> 
<dd>If the <b>--srcdir=dir</b> option is set <b>installdeb-myspell</b> will look for the <i>.aff/.dic</i> files in the directory specified by dir and install them in the default target directory (<i>[tmpdir]/usr/share/hunspell</i>). Base name will be extracted from the <i>info-myspell</i> file (last string in the line). If target dict uses the ancient Mozilla hyphen form, it will be renamed to the lowbar form on installation. <p>Same (but the renaming) for hyphenation and thesaurus files, to be installed in <i>[tmpdir]/usr/share/hyphen</i> and <i>[tmpdir]/usr/share/mythes</i>.</p> <p>If <b>--bdic</b> option is set, dicts in Chromium hunspell binary dictionary format will also be created and installed. This requires /usr/lib/qt5/bin/qwebengine_convert_dict (from qt6-webengine-dev-tools package) be available.</p> <p>If <b>--bdic-only</b> option is set, only dicts in Chromium hunspell binary dictionary format (<i>.bdic</i>) will be handled and dic, hyphen and thesaurus disabled (even if they have entries in <i>info-myspell</i> file). Equivalent to <b>--bdic --no-dic --no-hyphen --no-thesaurus</b>.</p> <p><b>--no-{dic,hyphen,thesaurus}</b> options are provided to disable handling of those files even if they have entries in <i>info-myspell</i> file. Mostly useful for testing.</p> <p>If <b>--dc-keep</b> is set, temporary files will be preserved once intallation is complete. Currently this only affects .bdic file.</p> <p><b>--bdic</b>, <b>--bdic-only</b> and <b>--no-{dic,hyphen,thesaurus}</b> options require at least dictionaries-common-dev 1.29.0. <b>--dc-clean</b> requires at least dictionaries-common-dev 1.29.3.</p> </dd> 
<dt>Dictionaries alternative symlinks creation</dt> 
<dd><b>installdeb-myspell</b> will, according to info extracted from the <i>info-myspell</i>, automatically set <b>lang_COUNTRY</b> symlinks to the dict files installed by <b>installdeb-myspell</b>. This will only be done when the <b>--srcdir</b> option is used. <p>If <b>--srcdir</b> option is used and the <i>info-myspell</i> file contains something like</p>  <pre> # Spanish variants
 DICT es ES es
 DICT es AR es
 ...
    </pre> <p><b>installdeb-myspell</b> will automatically set <b>es_ES</b> and <b>es_AR</b> symlinks.</p> <p>If <i>.bdic</i> is enabled, associated symlinks will be set in the same way.</p> </dd> 
<dt>Mozilla spellchecker compatibility</dt> 
<dd>For myspell/hunspell dictionaries, Mozilla had a <b>lang{,-COUNTRY}</b> to names translation table using hyphens as separators (and for some languages not using country part at all) instead of lowbars. <p>Shortly, that will no longer be the case. Mozilla will also accept <b>lang_COUNTRY</b> format for that translation table, no special things will be needed. In particular, do not duplicate entries in both lowbar and hyphen forms. Use lowbar.</p> </dd> 
<dt>Debconf files</dt> 
<dd>As opposed to <b>installdeb-ispell</b> and <b>installdeb-wordlist</b>, <b>installdeb-myspell</b> does nothing related to debconf files, not needed for myspell/hunspell dicts and OOO thesauri and hyphenation files. If you need to add debconf stuff with debhelper proceed in the usual way and call <b><a href="/docs/linux/man/1-dh_installdebconf/">dh_installdebconf</a></b>(1) as for any other package.</dd>
</dl> <h2>OPTIONS</h2>
<p>--dico-debug Show some <b>installdeb-myspell</b> specific debugging info. <br/> Does not enable debhelper debug, you need to enable <br/> it separately.</p>
<p>--srcdir=dir Will look for <i>.aff/.dic</i> files in the specified directory <br/> for myspell/hunspell dict packages, for <i>.dic</i> files in <br/> Openoffice.org hyphenation packages and for <i>.dat/.idx</i> <br/> files in Openoffice.org thesaurus packages, installing <br/> them if present in the default target directory. <br/> Base name will be extracted from the info-myspell file. <br/> If this option is specified and files are not present an <br/> error will appear.</p>
<p>--dico-{no-}alt-links {Process/Do not process} alternative symlinks <br/> according to info found in the myspell info file.</p>
<p>--bdic Enable bdic handling.</p>
<p>--bdic-only Only enable .bdic handling, disable <br/> {dic,hyphen,thesaurus} installation.</p>
<p>--no-{dic,hyphen,thesaurus} Disable {dic,hyphen,thesaurus} handling.</p>
<p>The usual <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) options are accepted.</p> <h2>NOTES</h2>
<p>This program is not part of debhelper, although depends on and is intended to work together with it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is part of the dictionaries-common-dev package. It is intended for use by maintainers of packages containing myspell/hunspell dictionaries or Openoffice.org thesauri/hyphenation files. See the documentation under /usr/share/doc/dictionaries-common-dev.</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere &lt;rafael@debian.org&gt;, Agustin Martin &lt;agmartin@debian.org&gt;</p>
