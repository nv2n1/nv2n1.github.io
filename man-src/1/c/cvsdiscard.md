---
title: "cvsdiscard(1)"
name: "cvsdiscard"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvsdiscard/"
description: "cvsutils – CVS utilities for use in working directories"
---

<p>cvsutils – CVS utilities for use in working directories</p> <h2>SYNOPSIS</h2>
<pre><code>cvsu [options]
cvsco [ options ]
cvsdiscard [ options ]
cvspurge [ options ]
cvstrim [ options ]
cvschroot [ options ]
cvsdo [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The idea of <b>cvsutils</b> is to facilitate working with the files in the working directory of a developer using CVS (Concurrent Versions System).</p>
<p>From the point of view of CVS, working directories have low value, since they can easily be recreated using the <b>cvs checkout</b> command. Also the <b>cvs update</b> command will show the status of the files, i.e. whether they have been modified, added or removed.</p>
<p>CVS in it's current state is a client-server system that does most of its work on the server side. CVS provides only few (if any) means for managing the working directory without communicating with the server.</p>
<p>There are, however, several reasons why such means are necessary:</p>
<ul> <li>There is enough information on the client side to create fast tools for sorting and purging the working directory without contacting the CVS server.</li> <li>Checking out a big module over a slow line can take too much time.</li> <li>There should be support for disconnected operations.</li> <li>CVS poses certain unnecessary restrictions on read-only users, e.g. <b>cvs add</b> command doesn't work for them.</li>
</ul> <h2>CVSU</h2>
<p><b>cvsu</b> is &quot;cvs update offline&quot;. It lists the files found in the current directory (or in the directories which you specify). Following is taken into account:</p>
<ul> <li>Attributes of the file.</li> <li>Information about the file in CVS/Entries.</li> <li>Timestamp of the file compared to the timestamp stored in CVS/Entries.</li>
</ul>
<p>Run <b>cvsu --help</b> to see supported command line options. The options can be abbreviated. This functionality is provided by Perl, and can vary from one machine to another.</p> <h2>CVSCO</h2>
<p><b>cvsco</b> is a &quot;cruel checkout&quot;. In other words, it removes results of compilation and discards local changes. It deletes all the files except listed unmodified ones and checks out everything which seems to be missing. Please note, that <b>cvsco</b> doesn't update files which haven't been modified locally. It only reloads missing files and files which it erases.</p> <h2>CVSDISCARD</h2>
<p><b>cvsdiscard</b> is &quot;discard my changes&quot;. In other words, it discards local changes but keeps results of compilation. It works like <b>cvsco</b>, but it only deletes files which are likely to cause merge conflicts.</p> <h2>CVSPURGE</h2>
<p><b>cvspurge</b> leaves all files known to CVS, but removes the rest. Unlike cvsco, it doesn't remove local changes. It is useful to test local changes in the otherwise clean source tree.</p> <h2>CVSTRIM</h2>
<p><b>cvstrim</b> removes files and directories unknown to CVS. Files listed in <b>.cvsignore</b> are not removed. The idea is to remove the files that are not resulted from the normal build process - backups, coredumps etc. <b>cvstrim</b> relies on <b>.cvsignore</b> files being correct. Note that the backups for modified files are removed.</p> <h2>CVSCHROOT</h2>
<p><b>cvschroot</b> makes it possible to change CVS/Root in all subdirectories to the given value. Currently the only argument accepted is the new CVSROOT value. Old-style CVS/Repository files that contain the full path to the repository are updated to reflect the change. New-style CVS/Repository don't need to be changed. If the environment variable CVSROOT is defined, it overrides the contents of CVS/Root. In other words, it is treated as the <b>old</b> CVS root.</p> <h2>CVSDO</h2>
<p><b>cvsdo</b> simulates some of the CVS commands (currently add, remove and diff) without any access to the CVS server. Using <b>cvsdo add</b> and <b>cvsdo remove</b> allows you to create diffs with <b>cvs diff -N</b>, and all removed and added files will appear in the diff correctly, as if you had used <b>cvs add</b> and <b>cvs remove</b> respectively.</p>
<p><b>cvsdo diff</b> tries to locate the backup copies of the modified files. If they can be found, they are compared with the current version using <b>diff</b>. Only those backup copies are used that have the modification date equal the date listed in CVS/Entries for the modified file. <b>cvsdo diff</b> patches the diff output to make it more robust to apply. An exception is made for files named &quot;ChangeLog&quot; - in this case <b>diff</b> will be instructed to omit all context lines, so that the patch can be applied even if other changes have been written to the ChangeLog. Also the added files are handled properly. The header of the <b>diff</b> output is patched in such way that at least GNU patch will create a new file when the resulting patch is applied and remove that file when the patch is reverted.</p> <h2>LICENCE</h2>
<p><b>cvsutils</b> is covered by the GNU General Public License (GPL).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cvs/">cvs</a></b>(1), <b>cvs2cl</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Hermann &lt;uwe@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
