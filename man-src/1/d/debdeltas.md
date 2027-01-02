---
title: "debdeltas(1)"
name: "debdeltas"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debdeltas/"
description: "debdeltas – compute deltas between Debian packages"
---

<p>debdeltas – compute deltas between Debian packages</p>
 <h2>SYNOPSIS</h2>
<pre><code>debdeltas [OPTION]... ARGS ...</code></pre><h2>DESCRIPTION</h2>
<p><b>debdeltas</b> computes deltas between the old and new versions of Debian packages.</p>
<p>The explanation of what a delta is is in <b>debdelta</b>(1).</p>
 <h2>COMMAND ARGUMENTS</h2>
<p>In all of the following, <i>ARGS</i> can be, a Debian binary file (usually, a file ending in <i>.deb</i>), or a directory containing such files, or a <i>Packages</i> file (that is, an index file such as those found in Debian mirrors - even the zipped ones - see <b><a href="/docs/linux/man/1-apt-ftparchive/">apt-ftparchive</a></b>(1) ). We will call <i>cmdline</i> all such args that are not related to an option.</p>
<p>As a first step, <i>debdeltas</i> builds an internal list of Debian packages. To this end, it parses all <i>ARGS</i> of the options <b>--alt</b> , <b>--old </b>, and those <i>ARGS</i> given as non-option arguments (the aforementioned cmdline args). If the argument is a Debian package, <i>debdeltas</i> adds it to the list; if the argument is a directory, <i>debdeltas</i> scans it for Debian packages to be added to the list; if the argument is <i>Packages</i> files, <i>debdeltas</i> parses it and adds all Debian packages to the list.</p>
<p>Then debdeltas groups all found Debian packages by name and architecture.</p>
<p>For each group, the newest cmdline version is isolated, and then deltas are computed from all --old versions to that version.</p>
<p>These deltas are stored in many delta files with appropriate names of the form <i>name_oldversion_newversion_architecture.debdelta</i> ; the location of the delta files is specified by the &quot;--dir&quot; option.</p>
<p>Note that the location of files in a <i>Packages</i> index is specified relative to the base of the mirror, e.g. <i>Filename: pool/main/x/xxx/xxx_3_i386.deb</i> For this reason, any <i>Packages</i> argument must presented with a long path (that contains at least the <i>dists</i> directory).</p>
<p>Note also that the same directory or index can be provided many times, as --old, as --alt, and as cmdline argument.</p>
<p>Note also that debdeltas will skip all packages that are smaller than 10KB.</p>
 <h2>MAIN OPTIONS</h2>
<dl> 
<dt><b>--dir </b><i>DIR</i></dt> 
<dd>force saving of deltas in this DIR (otherwise they go in the dir of the newer deb_file).</dd> 
<dt><b>--alt </b><i>ARGS</i></dt> 
<dd>this is parsed as the non-option command line, but the found packages are never considered for a delta. They are considered though when --clean-deltas is used, to decide if to delete a delta; and are useful to find debs that are deleted from indexes and moved elsewhere. Multiple --alt can be specified.</dd> 
<dt><b>--old </b><i>ARGS</i></dt> 
<dd>this is parsed as the non-option command line, and the found packages are considered as the older versions. Multiple --old can be specified. Moreover, when scanning a <i>Packages</i> index, it is not an error if files do not exist, as long as they have been moved in a --alt directory. Note that, if no --old is specified, then no deltas will be generated.</dd> 
<dt><b>--forensicdir </b><i>DIR</i></dt> 
<dd>write hashes files; these are to be compared with those produced by <i>debdelta-upgrade --forensic=...</i> when a delta fails  </dd>
</dl> <h2>The double slash</h2>
<p>If a directory path is provided as argument to --dir, and it ends in // , then this triggers a specific behaviour related to files found in <i>Packages</i> indexes (as presented in the commandline). If a package in a index is stored in <i>pool/main/x/xxx/xxx_3_i386.deb</i> , and --dir is <i>/tmp/foobar//</i> , then the delta will be saved in <i>/tmp/foobar/pool/main/x/xxx/xxx_2_3_i386.debdelta</i>. The same is true for --alt (and is useful to find old versions of a package).</p>
 <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--signing-key <i> KEY</i></b></dt> 
<dd>key used to sign the deltas (using GnuPG)</dd> 
<dt><b>-n </b><i>N</i></dt> 
<dd>how many deltas to produce at maximum for each unique package/arch (default unlimited)</dd> 
<dt><b>--clean-deltas</b></dt> 
<dd>delete deltas that upgrade to packages versions that are not found in the cmdline ARGS, and are at least two days old (according to mtime).</dd> 
<dt><b>--no-md5</b></dt> 
<dd>do not include MD5 info in debdelta.</dd> 
<dt><b>--needsold</b></dt> 
<dd>create a patch that can only be used if the old .deb is available.</dd> 
<dt><b>--delta-algo</b> <i>ALGO</i></dt> 
<dd>use a specific backend for computing binary diffs; possible values are: xdelta xdelta-bzip xdelta3 bsdiff</dd> 
<dt><b>-M </b><i>Mb</i></dt> 
<dd>maximum memory to use (for 'bsdiff' or 'xdelta').</dd> 
<dt><b>--test</b></dt> 
<dd>check that the patch does apply.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose (can be added multiple times).</dd> 
<dt><b>-d</b></dt> 
<dd>print traceback on errors; save useful info in temporary files in case that a backend crashes. <p>(If '-d' is added multiple times, it also adds to the patches other extra debugging checks: only for advanced bug tracking).</p> </dd> 
<dt><b>-k</b></dt> 
<dd>keep temporary files (use for debugging).</dd> 
<dt><b>--gpg-home</b></dt> 
<dd>specify a different home for GnuPG, default for root is <i>/etc/debdelta/gnupg</i> while for other users is unset. See <i>--homedir</i> in <b><a href="/docs/linux/man/1-gpg/">gpg</a>(1)</b> for details.</dd> 
<dt><b>--disable-feature</b><i> FEATURE</i></dt> 
<dd>disable an internal feature. See the documentation in README.features.</dd> 
<dt><b>--no-act</b></dt> 
<dd>Just list the deltas that would be created.  </dd>
</dl> <h2>SECURITY</h2>
<p>See <b>debdelta</b>(1)</p>
 <h2>EXIT STATUS</h2>
<p>See <b>debdelta</b>(1)</p>
 <h2>EXAMPLES</h2>
<p><i>debdeltas --dir /tmp/ --old ~/mydebs ~/mydebs</i> will generate all deltas to upgrade from the old versions in ~/mydebs to the newest version in ~/mydebs , and store the deltas in /tmp/</p>
<p><i>debdeltas --dir /tmp// --old /mirror/debian/dists/lenny/main/binary-i386/Packages.gz /mirror/debian/dists/squeeze/main/binary-i386/Packages.gz</i> will generate all deltas to upgrade main/i386 from lenny to squeeze, and store the deltas in a pool structure under /tmp/</p>
<p>See also the example scripts <i>/usr/share/debdelta/debmirror-delta-security</i> and <i>/usr/share/debdelta/debmirror-deltas</i></p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mennucc1@debian.org&gt;.</p>
 <h2>AUTHORS</h2>
<p>Debdelta was written and is copyright © 2006-09 Andrea Mennucci. <br/> This man page was written by Jegou Pierre-yves &lt;pierreyves.jeg@voila.fr&gt;.</p>
 <h2>COPYING</h2>
<p>This is free software. You may redistribute copies of it under the terms of the GNU Library General Public License &lt;http://www.gnu.org/licenses/lgpl-2.0.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p><b>debpatch</b>(1), <b>debdelta</b>(1), <b>/usr/share/doc/debdelta/README</b>.</p>
