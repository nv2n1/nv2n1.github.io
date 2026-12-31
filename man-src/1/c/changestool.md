---

title: "changestool(1)"
name: "changestool"
section: "1"
letter: "c"
url: "/docs/linux/man/1-changestool/"
description: "changestool – verify, dump, modify, create or fix Debian .changes files"
---

<p>changestool – verify, dump, modify, create or fix Debian .changes files</p> <h2>SYNOPSIS</h2>
<p>changestool --help</p><p>changestool [ options ] .changes-filename command [ per-command-arguments ]</p><h2>DESCRIPTION</h2>
<p>changestool is a little program to operate on Debian .changes files, as they are produced by <b><a href="/docs/linux/man/1-dpkg-genchanges/">dpkg-genchanges</a></b>(1) and used to feed built Debian packages into Debian repository managers like <b><a href="/docs/linux/man/1-reprepro/">reprepro</a></b>(1) or <b>dak</b>.</p>
 <h2>EXAMPLES</h2>
<p><b>changestool <i>bloat.changes</i> setdistribution <i>local</i></b> <br/> will modify the <b>Distribution:</b> header inside <i>bloat.changes</i> to say <i>local</i> instead of what was there before.</p>
<p><b>changestool <i>reprepro_1.2.0-1.local_sparc.changes</i> includeallsources</b> <br/> will modify the given file to also list <b>.orig.tar.gz</b> it does not list because you forgot to build it with <b>dpkg-buildpackage -sa</b>.</p>
<p><b>changestool <i>blafasel_1.0_abacus.changes</i> updatechecksums</b> <br/> will update the md5sums to those of the files referenced by this file. (So one can do quick'n'dirty corrections to them before uploading to your private package repository)</p>
<p><b>changestool --create <i>test.changes</i> add <i>bla_1-1.dsc bla_1-1_abacus.deb</i></b> <br/> will add the specified files (format detected by filename, use <b>adddeb</b> or <b>adddsc</b> if you know it). If the file <i>test.changes</i> does not exist yet, a minimal one will be generated. Though that might be too minimal for most direct uses.</p>
 <h2>GLOBAL OPTIONS</h2>
<p>Options can be specified before the command. Each affects a different subset of commands and is ignored by other commands.</p>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Displays a short list of options and commands with description.</dd> 
<dt><b>-o --outputdir <i>dir</i></b></dt> 
<dd>Not yet implemented.</dd> 
<dt><b>-s --searchpath <i>path</i></b></dt> 
<dd>A colon-separated list of directories to search for files if they are not found in the directory of the .changes file.</dd> 
<dt><b>--create</b></dt> 
<dd>Flag for the commands starting with <b>add</b> to create the <b>.changes</b> file if it does not yet exists.</dd> 
<dt><b>--create-with-all-fields</b></dt> 
<dd>Flag for the commands starting with <b>add</b> to create the <b>.changes</b> file if it does not yet exists. Unlike <b>--create</b>, this creates more fields to make things like dupload happier. Currently that creates fake <b>Urgency</b> and <b>Changes</b> fields.</dd> 
<dt><b>--unlzma <i>command</i></b></dt> 
<dd>External uncompressor used to uncompress lzma files to look into .diff.lzma, .tar.lzma or .tar.lzma within .debs.</dd> 
<dt><b>--unxz <i>command</i></b></dt> 
<dd>External uncompressor used to uncompress xz files to look into .diff.xz, .tar.xz or .tar.xz within .debs.</dd> 
<dt><b>--lunzip <i>command</i></b></dt> 
<dd>External uncompressor used to uncompress lzip files to look into .diff.lz, .tar.lz or .tar.lz within .debs.</dd> 
<dt><b>--bunzip2 <i>command</i></b></dt> 
<dd>External uncompressor used to uncompress bz2 when compiled without libbz2.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>verify</b></dt> 
<dd>Check for inconsistencies in the specified <b>.changes</b> file and the files referenced by it.</dd> 
<dt><b>updatechecksums</b> [ <b><i>filename</i></b> ]</dt> 
<dd>Update the checksum (md5sum and size) information within the specified <b>.changes</b> file and all <b>.dsc</b> files referenced by it. Without arguments, all files will be updated. To only update specific files, give their filename (without path) as arguments.</dd> 
<dt><b>setdistribution</b> [ <b><i>distributions</i></b> ]</dt> 
<dd>Change the <b>Distribution:</b> header to list the remaining arguments.</dd> 
<dt><b>includeallsources</b> [ <b><i>filename</i></b> ]</dt> 
<dd>List all files referenced by <b>.dsc</b> files mentioned in the <b>.changes</b> file in said file. Without arguments, all missing files will be included. To only include specific files, give their filename (without path) as arguments. <p>Take a look at the description of <b>-si</b>, <b>-sa</b> and <b>-sd</b> in the manpage of <b>dpkg-genchanges</b>/<b>dpkg-buildpackage</b> how to avoid to have to do this at all.</p> <p>Note that while <b>reprepro</b> will just ignore files listed in a <b>.changes</b> file when it already has the file with the same size and md5sum, <b>dak</b> might choke in that case.</p> </dd> 
<dt><b>adddeb <i>filenames</i></b></dt> 
<dd>Add the <b>.deb</b> and <b>.udeb</b> files specified by their filenames to the <b>.changes</b> file. Filenames without a slash will be searched in the current directory, the directory the changes file resides in and in the directories specified by the <b>--searchpath</b>.</dd> 
<dt><b>adddsc <i>filenames</i></b></dt> 
<dd>Add the <b>.dsc</b> files specified by their filenames to the <b>.changes</b> file. Filenames without a slash will be searched in the current directory, in the directory the changes file resides in and in the directories specified by the <b>--searchpath</b>.</dd> 
<dt><b>addrawfile <i>filenames</i></b></dt> 
<dd>Add the files specified by their filenames to the <b>.changes</b> file. Filenames without a slash will be searched in the current directory, in the directory the changes file resides in and in the directories specified by the <b>--searchpath</b>.</dd> 
<dt><b>add <i>filenames</i></b></dt> 
<dd>Behave like <b>adddsc</b> for filenames ending in <b>.dsc</b>, like <b>adddeb</b> for filenames ending in <b>.deb</b> or <b>.udeb</b>, and like <b>addrawfile</b> for all other filenames</dd> 
<dt><b>dumbremove <i>filenames</i></b></dt> 
<dd>Remove the specified files from the .changes file. No other fields (Architectures, Binaries, ...) are updated and no related files is removed. Just the given files (which must be specified without any <b>/</b>) are no longer listen in the .changes file (and only no longer in the changes file).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-reprepro/">reprepro</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-genchanges/">dpkg-genchanges</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1), <b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs or wishlist requests the Debian BTS (e.g. by using <b>reportbug reperepro</b>) or directly to &lt;brlink@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2009 Bernhard R. Link <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
