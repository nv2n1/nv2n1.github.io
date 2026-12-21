---
title: "systemd-vpick(1)"
name: "systemd-vpick"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-vpick/"
description: "systemd-vpick – Resolve paths to \".v/\" versioned directories"
---

<p>systemd-vpick – Resolve paths to &quot;.v/&quot; versioned directories</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-vpick [OPTIONS...]
    [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-vpick</b> resolves a file system path referencing a &quot;.v/&quot; versioned directory to a path to the newest (by version) file contained therein. This tool provides a command line interface for the <b>systemd.v</b>(7) logic.</p>
<p>The tool expects a path to a &quot;.v/&quot; directory as argument (either directly, or with a triple underscore pattern as final component). It then determines the newest file contained in that directory, and writes its path to standard output.</p>
<p>Unless the triple underscore pattern is passed as last component of the path, it is typically necessary to at least specify the <b>--suffix=</b> switch to configure the file suffix to look for.</p>
<p>If the specified path does not reference a &quot;.v/&quot; path (i.e. neither the final component ends in &quot;.v&quot;, nor the penultimate does or the final one does contain a triple underscore) its specified path is written unmodified to standard output.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--basename=</b>, <b>-B</b></p>
<p>Overrides the &quot;basename&quot; of the files to look for, i.e. the part to the left of the variable part of the filenames. Normally this is derived automatically from the filename of the &quot;.v&quot; component of the specified path, or from the triple underscore pattern in the last component of the specified path.</p><p>Added in version 256.</p> <p><b>-V</b></p>
<p>Explicitly configures the version to select. If specified, a filename with the specified version string will be looked for, instead of the newest version available.</p><p>Added in version 256.</p> <p><b>-A</b></p>
<p>Explicitly configures the architecture to select. If specified, a filename with the specified architecture identifier will be looked for. If not specified, only filenames with a locally supported architecture are considered, or those without any architecture identifier.</p><p>Added in version 256.</p> <p><b>--suffix=</b>, <b>-S</b></p>
<p>Configures the suffix of the filenames to consider. For the &quot;.v/&quot; logic it is necessary to specify the suffix to look for, and the &quot;.v/&quot; component must also carry the suffix immediately before &quot;.v&quot; in its name.</p><p>Added in version 256.</p> <p><b>--type=</b>, <b>-t</b></p>
<p>Configures the inode type to look for in the &quot;.v/&quot; directory. Takes one of &quot;reg&quot;, &quot;dir&quot;, &quot;sock&quot;, &quot;fifo&quot;, &quot;blk&quot;, &quot;chr&quot;, &quot;lnk&quot; as argument, each identifying an inode type. See <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7) for details about inode types. If this option is used inodes not matching the specified type are filtered and not taken into consideration.</p><p>Added in version 256.</p> <p><b>--print=</b>, <b>-p</b></p>
<p>Configures what precisely to write to standard output. If not specified, prints the full, resolved path of the newest matching file in the &quot;.v/&quot; directory. This switch can be set to one of the following:</p>
<p>•If set to &quot;filename&quot;, will print only the filename instead of the full path of the resolved file.</p>

<p>•If set to &quot;version&quot;, will print only the version of the resolved file.</p>

<p>•If set to &quot;type&quot;, will print only the inode type of the resolved file (i.e. a string such as &quot;reg&quot; for regular files, or &quot;dir&quot; for directories).</p>

<p>•If set to &quot;arch&quot;, will print only the architecture of the resolved file.</p>

<p>•If set to &quot;tries&quot;, will print only the tries left/tries done of the resolved file.</p>

<p>•If set to &quot;all&quot;, will print all of the above in a simple tabular output.</p>
<p>Added in version 256.</p> <p><b>--resolve=</b></p>
<p>Takes a boolean argument. If true the path to the versioned file is fully canonicalized (i.e. symlinks resolved, and redundant path components removed) before it is shown. If false (the default) this is not done, and the path is shown without canonicalization.</p><p>Added in version 256.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXAMPLES</h2>
<p>Use a command like the following to automatically pick the newest raw disk image from a &quot;.v/&quot; directory:</p>
 <pre>$ systemd-vpick --suffix=.raw --type=reg /var/lib/machines/quux.raw.v/</pre> <p>This will enumerate all regular files matching /var/lib/machines/quux.raw.v/quux*.raw, filter and sort them according to the rules described in <b>systemd.v</b>(7), and then write the path to the newest (by version) file to standard output.</p>
<p>Use a command like the following to automatically pick the newest OS directory tree from a &quot;.v/&quot; directory:</p>
 <pre>$ systemd-vpick --type=dir /var/lib/machines/waldo.v/</pre> <p>This will enumerate all directory inodes matching /var/lib/machines/waldo.v/waldo*, filter and sort them according to the rules described in <b>systemd.v</b>(7), and then write the path to the newest (by version) directory to standard output.</p>
<p>For further examples see <b>systemd.v</b>(7).</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.v</b>(7)</p>
