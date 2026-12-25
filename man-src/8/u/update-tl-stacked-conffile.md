---
title: "update-tl-stacked-conffile(8)"
name: "update-tl-stacked-conffile"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-tl-stacked-conffile/"
description: "update-updmap – generate updmap.cfg files for all the system trees"
---

<p><code>update-updmap</code> – generate updmap.cfg files for all the system trees</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>update-updmap</code></td> <td>[<var>option ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This manual page documents <code>update-updmap</code>, a program that was written for the Debian distribution.</p> <h3>Overview</h3>
<p><code>update-updmap</code> is used to generate <a href="/docs/linux/man/1-updmap/">updmap</a>(1)'s and updmap-sys(8)'s configurations files /var/lib/texmf/updmap.cfg-TEXLIVEDIST, which is the link target of /usr/share/texlive/texmf-dist/web2c/updmap.cfg, and /var/lib/texmf/updmap.cfg-DEBIAN which is the link target of /usr/share/texmf/web2c/updmap.cfg, from the files with names ending in ‘<code>.cfg</code>’ located in /var/lib/tex-common/fontmap-cfg/texlive/ and /var/lib/tex-common/fontmap-cfg/texmf/, respectively.</p>
<p>Any TeX package shipping map files in one of the trees /usr/share/texlive/texmf-dist or /usr/share/texmf should also provide files in one of the above directories containing the respective lines for updmap.cfg file.</p>
<p>In order to configure (enable additional entries, disable system provided entries, etc.), the normal <a href="/docs/linux/man/1-updmap/">updmap</a>(1) mechanism should be used. Please see the man page details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--check</code></dt> 
<dd>Executes additional checks that all necessary files are present in the kpathsea database. Don't use this in maintainer scripts.</dd> 
<dt><code>--quiet</code></dt> 
<dd>don't write anything to the standard output during normal operation</dd> 
<dt><code>--help</code></dt> 
<dd>print a summary of the command-line usage of <code>update-updmap</code> and exit</dd> 
<dt><code>--version</code></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Note that the <code>-v</code> option, which turns on verbose mode, is deprecated. We are currently in a transition phase where quiet mode is still the default (therefore, <code>--quiet</code> has no effect), but <code>update-updmap</code> will be verbose by default as soon as enough packages use <code>--quiet</code> in their maintainer scripts.</p> <h2>SYNTAX FOR THE .CFG FILES</h2>
<p>The ‘<code>.cfg</code>’ files under /var/lib/tex-common/fontmap-cfg/ should contain valid configuration lines for <a href="/docs/linux/man/1-updmap/">updmap</a>(1). Usually, they will consist of lines of following one of these forms:</p> <pre>Map &lt;foo.map&gt;
MixedMap &lt;bar.map&gt;
KanjiMap &lt;baz.map&gt;</pre> <p>The <code>MixedMap</code> form should only be used if the font is available in both bitmap and scalable formats (this way, it won't be declared in the default map file for Dvips that is used when <code>dvipsPreferOutline</code> is set to ‘<code>false</code>’ in updmap.cfg).</p>
<p>The KanjiMap form should only be used for map files defining Japanese font maps.</p> <h2>FILES</h2> <pre>/var/lib/tex-common/fontmap-cfg/texlive/*.cfg
/var/lib/tex-common/fontmap-cfg/texmf/*.cfg
/var/lib/texmf/updmap.cfg-TEXLIVEDIST
/var/lib/texmf/updmap.cfg-DEBIAN</pre> <h2>DIAGNOSTICS</h2>
<p><code>update-updmap</code> returns 0 on success, or a strictly positive integer on error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-updmap/">updmap</a>(1)</p>
 <pre>/usr/share/doc/tex-common/README.Debian.{txt,pdf,html}
/usr/share/doc/tex-common/Debian-TeX-Policy.{txt,pdf,html}
/usr/share/doc/tex-common/TeX-on-Debian.{txt,pdf,html}</pre> <h2>AUTHORS</h2>
<p>This manual page was written by Atsuhito Kohda ⟨kohda@debian.org⟩ and updated by Florent Rougon ⟨f.rougon@free.fr⟩ and Frank Kuester ⟨frank@debian.org⟩ for the Debian distribution (and may be used by others).</p>
