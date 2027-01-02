---
title: "debpatch(1)"
name: "debpatch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debpatch/"
description: "debpatch – Applies a patch to recreate a debian package."
---

<p>debpatch – Applies a patch to recreate a debian package.</p>
 <h2>SYNOPSIS</h2>
<pre><code>debpatch [OPTION]... DELTA FROMFILE TOFILE
debpatch [OPTION]... DELTA / TOFILE
debpatch --info PATCH</code></pre><h2>DESCRIPTION</h2>
<p>This program is designed to apply a patch (DELTA) to a Debian package (FROMFILE) and create the Debian package (TOFILE). If the Debian package (FROMFILE) was installed in the host system and the .deb file is not available, then the argument (FROMFILE) may be substituted by the keyword / : then debpatch will get the needed data from the host filesystem.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--info</b> <i>PATCH</i></dt> 
<dd>Write info on <i>PATCH</i></dd> 
<dt><b>--no-md5</b></dt> 
<dd>do not verify MD5 info.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose (can be added multiple times).</dd> 
<dt><b>-d</b></dt> 
<dd>print full traceback on Python errors; save useful info in temporary files in case that a delta fails.</dd> 
<dt><b>-k</b></dt> 
<dd>keep temporary files (use for debugging).</dd> 
<dt><b>--format </b><i>FORMAT</i></dt> 
<dd>format of recreated debs. FORMAT=deb is the usual, FORMAT=unzipped means that the data.tar part is not compressed, (and this may save some time)</dd> 
<dt><b>-A --accept-unsigned</b></dt> 
<dd>accept unsigned deltas.</dd> 
<dt><b>--gpg-home</b></dt> 
<dd>specify a different home for GnuPG, default for root is <i>/etc/debdelta/gnupg</i> while for other users is unset. See <i>--homedir</i> in <b><a href="/docs/linux/man/1-gpg/">gpg</a>(1)</b> for details.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>See <b>debdelta</b>(1)</p>
 <h2>SECURITY</h2>
<p>See <b>debdelta</b>(1)</p>
 <h2>EXIT STATUS</h2>
<p>See <b>debdelta</b>(1)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mennucc1@debian.org&gt;.</p>
 <h2>AUTHORS</h2>
<p>Debpatch was written and is copyright © 2006-09 Andrea Mennucci. <br/> This man page was written by Jegou Pierre-yves &lt;pierreyves.jeg@voila.fr&gt;.</p>
 <h2>COPYING</h2>
<p>This is free software. You may redistribute copies of it under the terms of the GNU Library General Public License &lt;http://www.gnu.org/licenses/lgpl-2.0.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p><b>debdelta-upgrade</b>(1), <b>debdelta</b>(1), <b>/usr/share/doc/debdelta/README</b>.</p>
