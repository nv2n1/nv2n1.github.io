---
title: "debdelta-upgrade(1)"
name: "debdelta-upgrade"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debdelta-upgrade/"
description: "debdelta-upgrade – Downloads all deltas that may be used to 'apt-get upgrade', and apply them."
---

<p>debdelta-upgrade – Downloads all deltas that may be used to 'apt-get upgrade', and apply them.</p>
 <h2>SYNOPSIS</h2>
<pre><code>debdelta-upgrade [OPTION]... [PACKAGE] ...</code></pre><h2>DESCRIPTION</h2>
<p>This program is designed to download changes (deltas) that may be used to <b>apt-get upgrade</b> all listed packages, and apply them. If no package is listed in the command line, then it will apply to all upgradable packages. See <b>debdelta</b>(1) for more details on the delta files.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--dir </b><i>DIR</i></dt> 
<dd>directory where to save results. (default: /var/cache/apt/archives for root, /tmp/archive for non-root users)</dd> 
<dt><b>--format </b><i>FORMAT</i></dt> 
<dd>format of recreated debs. FORMAT=deb is the usual, FORMAT=unzipped means that the data.tar part is not compressed, (and this may save some time)</dd> 
<dt><b>--deb-policy </b><i>POLICY</i></dt> 
<dd>policy to decide which debs to download, it is a comma separated list of (abbreviations of) <br/> source = there is no /etc/debdelta/sources.conf line <br/> big = the delta is too big <br/> error = the delta fails to apply in the client <br/> tiny = the new package is small (the server ignores such packages) <br/> fail = the server failed to create the delta <br/> queued = the delta is queued to be made in the server <br/> unavailable = all other cases <br/> after = continue downloading debs after patching has ended <br/> default is s,b,e,t,f</dd> 
<dt><b>-v</b></dt> 
<dd>verbose (can be added multiple times).</dd> 
<dt><b>-d</b></dt> 
<dd>print full traceback on Python errors; save useful info in temporary files in case that a delta fails.</dd> 
<dt><b>-k</b></dt> 
<dd>keep temporary files (use for debugging).</dd> 
<dt><b> -A --accept-unsigned</b></dt> 
<dd>accept unsigned deltas.</dd> 
<dt><b> --gpg-home</b></dt> 
<dd>specify a different home for GnuPG, default for root is <i>/etc/debdelta/gnupg</i> while for other users is unset. See <i>--homedir</i> in <b><a href="/docs/linux/man/1-gpg/">gpg</a>(1)</b> for details.</dd> 
<dt><b> --forensic </b><i>METHOD</i></dt> 
<dd>if a delta fails, report logs so that the problem may be addressed. Method may be <br/> do <br/> just prepare logs and say where they are (default) <br/> mutt <br/> send logs by email using mutt <br/> icedove <br/> send logs by email using icedove (as root!) <br/> http <br/> send by http (currently not working)</dd> 
<dt><b>--timeout </b><i>SECONDS</i></dt> 
<dd>adjust timeout for connections, default is 15 seconds  </dd>
</dl> <h2>EXAMPLES</h2>
<p>When invoked as root, <i>apt-get update &amp;&amp; debdelta-upgrade &amp;&amp; apt-get upgrade</i> will download delta files, recreate the needed Debian packages, and then upgrade your Debian host. When only slow Internet connection is available, the above procedure may be significantly faster than &quot;apt-get update &amp;&amp; apt-get upgrade&quot;. (Use -v to see how much faster.)</p>
<p>The package manager <i>cupt</i> uses deltas as well when upgrading.</p>
 <h2>SECURITY</h2>
<p>A Debian package that is recreated using <i>debdelta-upgrade</i> is byte-by-byte identical to the original one; when &quot;apt-get upgrade&quot; is subsequently invoked, the cryptographic archive authentication support (see <i>apt-secure (8)</i> ) will guarantee that it can be trusted to be installed. Moreover, the delta files themselves are cryptographically protected using GnuPG, MD5 and SHA1 (using the same method as <b>dpkg-sig</b>(1) ), and <i>debdelta-upgrade</i> will refuse to apply corrupted or unsigned deltas (but, see option <b>-A</b> ).</p>
 <h2>DOWNLOAD AND PROXIES</h2>
<p><i>debdelta-upgrade</i> downloads deltas in two passes: in the first pass, it downloads the first kB of each delta, to extract the delta parameters and to examine them. If the delta does not exist, it checks existence of flag timestamps in the remote server (such as <i>debdelta-too-big</i> <i>debdelta-queued</i> <i>debdelta-failed</i> ), and then it examines the <i>--deb-policy</i> to decide if to download the deb instead. In the second pass, it downloads (the rest of) the deltas and queues them in a patching queue.</p>
<p>For plain direct http downloads, <i>debdelta-upgrade</i> uses the Python library 'httplib' directly; in particular, it uses keep-alive features, and this speeds up a lot the first pass.</p>
<p>If variables such as <i>http_proxy</i> are set in the environment, then instead <i>debdelta-upgrade</i> will use the 'urllib2' module: this though slows down sensibly the first pass above (since 'urllib2' opens a different connection for each download); moreover 'urllib2' seems to be buggy in some places (for example, it transforms http response &quot;401&quot; into &quot;404&quot; , and &quot;302&quot; into &quot;200&quot;) so the output explanation printed by <i>debdelta-upgrade</i> in case of download error may be wrong; and most of the opetions for <i>--deb-policy</i> are currently disabled (until the author understands 'urllib2' better).</p>
 <h2>EXIT STATUS</h2>
<p>See <b>debdelta</b>(1)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mennucc1@debian.org&gt;.</p>
 <h2>SIZES</h2>
<p>In the program printout kB = 1024 bytes and MB = 1024^2 bytes .</p>
 <h2>AUTHORS</h2>
<p>Debdelta was written and is copyright © 2006-09 Andrea Mennucci. <br/> This man page was written by Jegou Pierre-yves &lt;pierreyves.jeg@voila.fr&gt;.</p> <h2>COPYING</h2>
<p>This is free software. You may redistribute copies of it under the terms of the GNU Library General Public License &lt;http://www.gnu.org/licenses/lgpl-2.0.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p><b>debdelta</b>(1), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b>/usr/share/doc/debdelta/README.upgrade</b>, <b>/usr/share/doc/debdelta/README</b>.</p>
