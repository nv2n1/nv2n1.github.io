---
title: "fsapfsinfo(1)"
name: "fsapfsinfo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsapfsinfo/"
description: "fsapfsinfo – determines information about an Apple File System (APFS)"
---

<p><code>fsapfsinfo</code> – determines information about an Apple File System (APFS)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fsapfsinfo</code></td> <td>[<code>-B</code> <var>bodyfile</var>] [<code>-E</code> <var>identifier</var>] [<code>-f</code> <var>file_system_index</var>] [<code>-F</code> <var>path</var>] [<code>-o</code> <var>offset</var>] [<code>-p</code> <var>password</var>] [<code>-r</code> <var>password</var>] [<code>-dhHvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fsapfsinfo</code> is a utility to determine information about an Apple File System (APFS)</p>
<p><code>fsapfsinfo</code> is part of the <code>libfsapfs</code> package. <code>libfsapfs</code> is a library to access the Apple File System (APFS) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-B</code> <var>bodyfile</var></dt> 
<dd>output file system information as a bodyfile</dd> 
<dt><code>-d</code></dt> 
<dd>calculate a MD5 hash of a file entry to include in the bodyfile</dd> 
<dt><code>-E</code> <var>identifier</var></dt> 
<dd>show information about a specific file system entry or &quot;all&quot;</dd> 
<dt><code>-f</code> <var>file_system_index</var></dt> 
<dd>show information about a specific file system or &quot;all&quot;</dd> 
<dt><code>-F</code> <var>path</var></dt> 
<dd>show information about a specific file entry path</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-H</code></dt> 
<dd>shows the file system hierarchy</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specify the volume offset</dd> 
<dt><code>-p</code> <var>password</var></dt> 
<dd>specify the password</dd> 
<dt><code>-r</code> <var>password</var></dt> 
<dd>specify the recovery password</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># fsapfsinfo -o 20480 image.dmg
fsapfsinfo 20220728

Apple File System (APFS) information:

Container information:
        Identifier                      : d08a9fa0-d5a5-458b-813e-ebf9bf5d5338
        Number of volumes               : 1

Volume: 1 information:
        Identifier                      : 458ed10d-8ac3-4af1-8dfd-3954d151a3f3
        Name                            : apfs_test
        Compatible features             : 0x00000002
                (NX_FEATURE_LCFD)

        Incompatible features           : 0x00000001
                (NX_INCOMPAT_VERSION1)

        Read-only compatible features   : 0x00000000

        Number of snapshots             : 0

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libfsapfs/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2022, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>fsapfsmount(1)</p>
