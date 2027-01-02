---
title: "r_fs(3)"
name: "r_fs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_fs/"
description: "r_fs – radare2 filesystem library"
---

<p><code>r_fs</code> – radare2 filesystem library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_fs.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_fs</code> library provides filesystem support for radare2, allowing analysis and manipulation of various filesystem types within binary images. It supports mounting, reading, writing, and navigating filesystems embedded in disk images or memory dumps.</p>
<p>Typical usage in the radare2 core allocates a filesystem context with <var>RFS *</var> <var>fs</var> via <code>r_fs_new</code>(<var>void</var>), and mounts a filesystem with <code>r_fs_mount</code>(<var>RFS *fs</var>, <var>const char *fstype</var>, <var>const char *path</var>, <var>ut64 delta</var>), so that commands in the core can list directories, open files and read their contents through the unified API. The core keeps a reference to the returned <var>RFS</var> context (see `libr/core/core.c`), and calls <code>r_fs_free</code>(<var>RFS *fs</var>) when tearing down.</p>
<p>The core structure is <var>RFS</var>, which manages plugins, mounted roots and binds I/O and console operations (see `libr/include/r_fs.h` for fields and types).</p> <h2>INITIALIZATION</h2>
<p><var>RFS *</var> <code>r_fs_new</code>(<var>void</var>)</p>
<p>Creates a new filesystem context with built-in plugins loaded.</p>
<p><var>void</var> <code>r_fs_free</code>(<var>RFS *fs</var>)</p>
<p>Frees all resources associated with the filesystem context.</p> <h2>MOUNTING</h2>
<p><var>RFSRoot *</var> <code>r_fs_mount</code>(<var>RFS *fs</var>, <var>const char *fstype</var>, <var>const char *path</var>, <var>ut64 delta</var>)</p>
<p>Attachs a filesystem implementation (plugin) to a virtual mount point. The `delta` argument is commonly used when the filesystem is found at an offset inside a disk image or memory buffer. In the radare2 core this is typically invoked as:</p> <pre>RFS *fs = r_fs_new();
RFSRoot *root = r_fs_mount (fs, &quot;auto&quot;, &quot;/root&quot;, core-&gt;addr /* offset */);</pre> <p><var>bool</var> <code>r_fs_umount</code>(<var>RFS *fs</var>, <var>const char *path</var>)</p>
<p>Unmounts the filesystem at the specified path.</p> <h2>FILE OPERATIONS</h2>
<p><var>RFSFile *</var> <code>r_fs_open</code>(<var>RFS *fs</var>, <var>const char *path</var>, <var>bool create</var>)</p>
<p>Open a file relative to mounted roots; when multiple roots match the path the first matching root is used. Callers in the core often do:</p> <pre>RFSFile *f = r_fs_open (core-&gt;fs, &quot;/some/path&quot;, false);
if (f) {
    r_fs_read (core-&gt;fs, f, 0, f-&gt;size);
    r_fs_close (core-&gt;fs, f);
}</pre> <p><var>void</var> <code>r_fs_close</code>(<var>RFS *fs</var>, <var>RFSFile *file</var>)</p>
<p>Closes an open file handle.</p>
<p><var>int</var> <code>r_fs_read</code>(<var>RFS *fs</var>, <var>RFSFile *file</var>, <var>ut64 addr</var>, <var>int len</var>)</p>
<p>Reads data from a file at the specified offset.</p>
<p><var>int</var> <code>r_fs_write</code>(<var>RFS *fs</var>, <var>RFSFile *file</var>, <var>ut64 addr</var>, <var>const ut8 *data</var>, <var>int len</var>)</p>
<p>Writes data to a file at the specified offset.</p> <h2>DIRECTORY OPERATIONS</h2>
<p><var>RList *</var> <code>r_fs_dir</code>(<var>RFS *fs</var>, <var>const char *path</var>)</p>
<p>Returns a `RList` of `RFSFile` objects for the given virtual directory. The core uses this to implement the `md` command and directory listings; for example:</p> <pre>RList *files = r_fs_dir (core-&gt;fs, &quot;/&quot;);
// iterate and inspect file-&gt;name, file-&gt;size, file-&gt;type</pre> <p><var>bool</var> <code>r_fs_dir_dump</code>(<var>RFS *fs</var>, <var>const char *path</var>, <var>const char *name</var>)</p>
<p>Dumps the contents of a directory to disk.</p> <h2>FILE SLURPING</h2>
<p><var>RFSFile *</var> <code>r_fs_slurp</code>(<var>RFS *fs</var>, <var>const char *path</var>)</p>
<p>Convenience helper that opens and reads a file fully into memory returning an `RFSFile` whose `data` and `size` fields are populated. This is useful when a single buffer is required by consumers (e.g. analysis or dumping).</p> <h2>SEARCHING</h2>
<p><var>RList *</var> <code>r_fs_find_name</code>(<var>RFS *fs</var>, <var>const char *name</var>, <var>const char *glob</var>)</p>
<p>Finds files by name using glob patterns.</p>
<p><var>RList *</var> <code>r_fs_find_off</code>(<var>RFS *fs</var>, <var>const char *name</var>, <var>ut64 off</var>)</p>
<p>Finds files containing data at a specific offset.</p> <h2>PARTITIONS</h2>
<p><var>RList *</var> <code>r_fs_partitions</code>(<var>RFS *fs</var>, <var>const char *ptype</var>, <var>ut64 delta</var>)</p>
<p>Enumerates partitions using the built-in partition detectors or a specific partition type. The returned list contains `RFSPartition` entries describing start and length; callers often use this to discover filesystems inside disk images before mounting them.</p> <h2>PLUGINS</h2>
<p><var>bool</var> <code>r_fs_plugin_add</code>(<var>RFS *fs</var>, <var>RFSPlugin *p</var>)</p>
<p>Adds a filesystem plugin to the context.</p>
<p><var>bool</var> <code>r_fs_plugin_remove</code>(<var>RFS *fs</var>, <var>RFSPlugin *p</var>)</p>
<p>Removes a filesystem plugin from the context.</p> <h2>SHELL</h2>
<p><var>bool</var> <code>r_fs_shell</code>(<var>RFSShell *shell</var>, <var>RFS *fs</var>, <var>const char *root</var>)</p>
<p>Starts an interactive filesystem shell.</p> <h2>FILE TYPES</h2>
<p><var>const RFSType *</var> <code>r_fs_type_index</code>(<var>int i</var>)</p>
<p>Retrieves filesystem type information by index.</p> <h2>EXAMPLES</h2>
<p>Common patterns used by the radare2 core and plugins:</p> <pre>// create and mount a filesystem at a given offset
RFS *fs = r_fs_new();
RFSRoot *root = r_fs_mount (fs, &quot;fat&quot;, &quot;/mnt/fat&quot;, 0x1000);

// open, read full contents and close
RFSFile *file = r_fs_open (fs, &quot;/README.txt&quot;, false);
if (file) {
    r_fs_read (fs, file, 0, file-&gt;size);
    r_fs_close (fs, file);
}

// list a directory
RList *files = r_fs_dir (fs, &quot;/&quot;);

// slurp a file into memory (single call)
RFSFile *s = r_fs_slurp (fs, &quot;/config.bin&quot;);
if (s) {
    // use s-&gt;data and s-&gt;size
    r_fs_file_free (s);
}

// find files by name or containing an offset
RList *matches = r_fs_find_name (fs, &quot;/&quot;, &quot;*.so&quot;);
RList *byoff = r_fs_find_off (fs, &quot;/&quot;, 0x2000);</pre> <h2>SEE ALSO</h2>
<p>r_io(3), r_core(3)</p>
