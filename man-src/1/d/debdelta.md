---
title: "debdelta(1)"
name: "debdelta"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debdelta/"
description: "debdelta – compute changes between Debian packages"
---

<p>debdelta – compute changes between Debian packages</p>
 <h2>SYNOPSIS</h2>
<pre><code>debdelta [OPTION]... FROMFILE TOFILE DELTA</code></pre><h2>DESCRIPTION</h2>
<p>This program computes changes between Debian packages FROMFILE and TOFILE. These changes are stored in the file DELTA. The DELTA file may later be used by the &quot;debpatch&quot; program to recreate TOFILE from FROMFILE. In a sense, the pair of programs &quot;debdelta&quot;/&quot;debpatch&quot; operate on Debian packages similar to how the pair &quot;diff&quot;/&quot;patch&quot; operate on text files; indeed, the output of &quot;debdelta&quot; may be used to store and transmit only the changes between Debian packages; but, contrary to the &quot;diff&quot; output, the output of &quot;debdelta&quot; is not human readable, but rather it is intended to be as small as possible (to optimize for less disk usage and/or faster transmission).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--signing-key</b> <i>KEY</i></dt> 
<dd>key used to sign the delta (using GnuPG).</dd> 
<dt><b>--no-md5</b></dt> 
<dd>do not include MD5 info in delta.</dd> 
<dt><b>--needsold</b></dt> 
<dd>create a patch that can only be used if the old .deb is available.</dd> 
<dt><b>--delta-algo</b> <i>ALGO</i></dt> 
<dd>use a specific backend for computing binary diffs; possible values are: xdelta xdelta-bzip xdelta3 bsdiff</dd> 
<dt><b>-M </b><i>Mb</i></dt> 
<dd>maximum memory to use (for 'bsdiff' or 'xdelta').</dd> 
<dt><b>-v</b></dt> 
<dd>verbose (can be added multiple times).</dd> 
<dt><b>-d</b></dt> 
<dd>print full traceback on Python errors; save useful info in temporary files in case that a backend crashes. <p>(If '-d' is added multiple times, it also adds to the patches other extra debugging checks: only for advanced bug tracking).</p> </dd> 
<dt><b>-k</b></dt> 
<dd>keep temporary files (use for debugging).</dd> 
<dt><b>--gpg-home</b></dt> 
<dd>specify a different home for GnuPG, default for root is <i>/etc/debdelta/gnupg</i> while for other users is unset. See <i>--homedir</i> in <b><a href="/docs/linux/man/1-gpg/">gpg</a>(1)</b> for details.</dd> 
<dt><b>--disable-feature</b><i> FEATURE</i></dt> 
<dd>disable an internal feature. See the documentation in README.features.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The command <br/> <i>debdelta libglib_2.12_all.deb libglib_2.14_all.deb /tmp/glib.debdelta</i> <br/> will express the difference between two versions of libglib in /tmp/glib.debdelta ; the command <br/> <i>debpatch -A /tmp/glib.debdelta libglib_2.12_all.deb /tmp/glib.deb</i> <br/> will create in /tmp/glib.deb a perfect copy of libglib_2.14_all.deb.</p>
 <h2>SECURITY</h2>
<p>A Debian package that is recreated using debpatch is byte-by-byte identical to the original one; so the cryptographic archive authentication support for APT (see <b><a href="/docs/linux/man/8-apt-secure/">apt-secure</a></b>(8) ) may be used to assert that it can be trusted to be installed. Moreover, if a GnuPG key is specified using <b>--signing-key</b> then the delta file itself is cryptograhically protected using GnuPG, MD5 and SHA1 (using the same method as <b>dpkg-sig</b>(1) ). Note that, for non-root users, the master debdelta keyring <i>/usr/share/keyrings/debian-debdelta-archive-keyring.gpg</i> is added to the list of keyrings for gnupg.</p>
 <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>if OK,</dd> 
<dt>1</dt> 
<dd>if there was a retriable problem (e.g., out-of-disk-space, or an auxiliary program such 'lzma' is missing and the user is asked to install the package 'lzma'),</dd> 
<dt>2</dt> 
<dd>if there was a non-retriable problem,</dd> 
<dt>3</dt> 
<dd>if there was an error in a command-line option, or in a configuration file,</dd> 
<dt>4</dt> 
<dd>if there is an internal error, and</dd> 
<dt>5</dt> 
<dd>if exited due to keyboard interrupt.  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mennucc1@debian.org&gt;.</p> <h2>AUTHORS</h2>
<p>Debdelta was written and is copyright © 2006-09 Andrea Mennucci. <br/> This man page was written by Jegou Pierre-yves &lt;pierreyves.jeg@voila.fr&gt;.</p>
 <h2>COPYING</h2>
<p>This is free software. You may redistribute copies of it under the terms of the GNU Library General Public License &lt;http://www.gnu.org/licenses/lgpl-2.0.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p><b>debdelta-upgrade</b>(1), <b>debpatch</b>(1), <b>debdeltas</b>(1), <b>/usr/share/doc/debdelta/README.</b></p>
