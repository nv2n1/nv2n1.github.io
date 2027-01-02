---
title: "fs_getfid(1)"
name: "fs_getfid"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_getfid/"
description: "fs_getfid – Display the fid for a given path in AFS"
---

<p>fs_getfid – Display the fid for a given path in AFS</p> <h2>SYNOPSIS</h2>
<pre><code>fs getfid [-path] path [-literal] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The fs getfid command displays the FID for a given path in AFS. The FID is the internal identifier used by AFS encoding the volume name and the file within a volume.</p> <h2>CAUTIONS</h2>
<p>This command is not available on Windows prior to version 1.5.60.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> <i>path</i></dt> 
<dd>The path of the file (or directory).</dd> 
<dt><b>-literal</b></dt> 
<dd>For a symlink or mount point, evaluates the specified object rather than the object it refers to.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output contains the name of the file or directory, the FID, and the cell containing the FID. The Windows version also outputs the object type instead of using &quot;File&quot; to describe all objects.</p> <h2>EXAMPLES</h2>
<p>On Unix:</p>

<pre>   % fs getfid .
   File . (536870918.1.1) located in cell example.com
   % fs getfid /afs/example.com/foo 
   File /afs/example.com/foo (536870918.20404.20997) located in cell example.com
</pre>
<p>On Windows:</p>

<pre>   % fs.exe getfid \\afs\example.edu\user\b\o\bob \
       \\afs\example.org\usr\bob\linktests\broken
   Directory \\afs\example.edu\user\b\o\bob (537235559.1.1) contained in cell example.edu
   fs: File '\\afs\example.org\usr\bob\linktests\broken' doesn't exist
   % fs.exe getfid \\afs\example.edu\user\b\o\bob \
       \\afs\example.org\usr\bob\linktests\broken -literal
   Mountpoint \\afs\example.edu\user\b\o\bob (536873032.1162.16997) contained in cell example.edu
   Symlink \\afs\example.org\usr\bob\linktests\broken (536874416.27618.488969) contained in cell example.org
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be have read access in the directory containing the path to be resolved.</p> <h2>COPYRIGHT</h2>
<p>This document was written by Steven Jenkins, and is released under the IBM Public License Version 1.0. Jeffrey Altman made several suggestions and additions.</p>
