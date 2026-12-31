---
title: "backup-manager-purge(8)"
name: "backup-manager-purge"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup-manager-purge/"
description: "backup-manager-purge – backup-manager's wrapper for outdating files"
---

<p>backup-manager-purge – backup-manager's wrapper for outdating files</p> <h2>SYNOPSIS</h2>
<pre><code>backup-manager-purge [TTL] &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>backup-manager-purge</b> is the only authorized entity that can say if an archive should be purged or not. Any tasks used by backup-manager may have to know if an archive is deprecated (eg: the purging phase of an upload method). This tool is here to fulfill that need.</p>
<p>Given a <i>time to live (TTL)</i> and a list of archives, <b>backup-manager-purge</b> will return another list of archives, corresponding to the ones that are outdated by the TTL.</p> <h2>REQUIRED ARGS</h2>
<dl> 
<dt><b>--ttl=</b><i>time-to-live</i></dt> 
<dd>Specify the time to live (in days) for the archives. Any archive that is older than <i>ttl</i> days will be outdated.</dd>
</dl> <h2>OPTIONAL ARGS</h2>
<dl> 
<dt><b>--files-from=</b>file</dt> 
<dd>A file containing a list of archives to parse, one archive per line. If this option is not used, STDIN will be used for catching the files to parse.</dd>
</dl> <h2>RETURN</h2>
<p><b>backup-manager-purge</b> will return the list of outdated files on STDOUT, one file per line.</p> <h2>ERROR CODES</h2>
<p>If an error occurs, it will print the error message on stderr and will exit with an error code greater than 0.</p>
<p>Here are the possible error codes:</p>
<dl> 
<dt>bad command line (wrong arguments) : 10</dt> 
 
<dt>internal error (should be reported as a bug) : 20</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-backup-manager/">backup-manager</a></b>(8) <b><a href="/docs/linux/man/8-backup-manager-upload/">backup-manager-upload</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Concept and design by Alexis Sukrieh and Jan Metzger.</p>
