---
title: "trash-put(1)"
name: "trash-put"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trash-put/"
description: "trash-put – Command line trash utility."
---

<p>trash-put – Command line trash utility.</p>
 <h2>SYNOPSIS</h2>
<pre><code>trash [OPTION] ... [ARGUMENTS] ...
trash-put [OPTION] ... [ARGUMENTS] ...</code></pre><h2>DESCRIPTION</h2>
<p>Trash-cli package provides a command line interface trashcan utility compliant with the FreeDesktop.org Trash Specification. It remembers the name, original path, deletion date, and permissions of each trashed file.</p>
<p>Files trashed from the home partition will be in either $XDG_DATA_HOME/Trash or ~/.local/share/Trash/ (if $XDG_DATA_HOME is not defined or empty).</p>
<p>Files trashed from other partitions will be in one of the two places:</p>
<p> <br/> - $top_dir/.Trash/$uid <br/> - $top_dir/.Trash-$uid</p>
<p>Where: <br/> - $top_dir is the mount point of the volume containing the file to be removed <br/> - $uid is the numeric ID of the deleting user</p>
<p>The first option $top_dir/.Trash/$uid works only when .Trash dir has the sticky bit set. The second option is used when the first is not viable.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>Names of files or directories to move to the trash can.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>Silently ignore any files or directories that do not exist. Do not print error messages, and do not return a nonzero status to the caller, because of any such nonexistent arguments.  </dd> 
<dt>-h, --help</dt> 
<dd>Show help message and exit.  </dd> 
<dt>--trash-dir=TRASHDIR</dt> 
<dd>Use TRASHDIR as the trash folder.  </dd> 
<dt>-v, --verbose</dt> 
<dd>Explain what is being done.  </dd> 
<dt>--version</dt> 
<dd>Show the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ trash-put foo   # trashes foo </pre>
 <h2>BUGS</h2>
<p>Please, report bugs to https://github.com/andreafrancia/trash-cli/issues</p>
 <h2>IF YOU WANT SAY THANKS</h2>
<p>Tweet (to @andreafrancia or #trash-cli) or donate 1, 2 or 5 euros using paypal: https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=93L6PYT4WBN5A</p>
 <h2>CREDITS</h2>
<p>Trash was written by Andrea Francia &lt;andrea@andreafrancia.it&gt;. The original version of trash-empty was contributed by Einar Orn Olason &lt;eoo@hi.is&gt;. The first version of manual pages was written by Steve Stalcup &lt;vorian@ubuntu.com&gt; and was modified by Massimo Cavalleri &lt;submax@tiscalinet.it&gt;.</p>
 <h2>SEE ALSO</h2>
<p>trash-list(1), trash-restore(1), trash-empty(1), trash-rm(1), and the FreeDesktop.org Trash Specification at https://specifications.freedesktop.org/trash-spec/trashspec-1.0.html.</p>
<p>Both are released under the GNU General Public License, version 2 or later.</p>
