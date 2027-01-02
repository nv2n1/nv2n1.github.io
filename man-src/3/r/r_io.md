---
title: "r_io(3)"
name: "r_io"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_io/"
description: "r_io – Radare2 Input/Output Library API"
---

<p><code>r_io</code> – Radare2 Input/Output Library API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_io.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_io</code> library provides a unified interface for input/output operations in radare2, supporting various backends such as files, memory, network connections, and debuggers. It abstracts file descriptors, memory mappings, caching, and undo functionality.</p>
<p>Key concepts:</p>
<ul> <li><code>RIO</code> is the main structure representing an I/O context.</li> <li><code>RIODesc</code> represents an open file or resource descriptor.</li> <li><code>RIOMap</code> defines memory mappings from file offsets to virtual addresses.</li> <li><code>RIOBank</code> groups maps for banked memory architectures.</li> <li>Caching allows temporary modifications without altering the underlying data.</li>
</ul> <h2>INITIALIZATION</h2>
<p><var>RIO *</var> <code>r_io_new</code>(<var>void</var>)</p>
<p>Creates and initializes a new I/O context. <var>void</var> <code>r_io_init</code>(<var>RIO *io</var>)</p>
<p>Initializes an existing I/O structure. <var>void</var> <code>r_io_free</code>(<var>RIO *io</var>)</p>
<p>Frees an I/O context and all associated resources.</p> <h2>FILE OPERATIONS</h2>
<p><var>RIODesc *</var> <code>r_io_open</code>(<var>RIO *io</var>, <var>const char *uri</var>, <var>int perm</var>, <var>int mode</var>)</p>
<p>Opens a resource specified by URI with given permissions and mode, and maps it at address 0. <var>RIODesc *</var> <code>r_io_open_at</code>(<var>RIO *io</var>, <var>const char *uri</var>, <var>int perm</var>, <var>int mode</var>, <var>ut64 at</var>)</p>
<p>Opens a resource and maps it at the specified address. <var>bool</var> <code>r_io_close</code>(<var>RIO *io</var>)</p>
<p>Closes the current descriptor. <var>bool</var> <code>r_io_read_at</code>(<var>RIO *io</var>, <var>ut64 addr</var>, <var>ut8 *buf</var>, <var>int len</var>)</p>
<p>Reads len bytes from virtual address addr into buf. <var>bool</var> <code>r_io_write_at</code>(<var>RIO *io</var>, <var>ut64 addr</var>, <var>const ut8 *buf</var>, <var>int len</var>)</p>
<p>Writes len bytes from buf to virtual address addr. <var>ut64</var> <code>r_io_seek</code>(<var>RIO *io</var>, <var>ut64 offset</var>, <var>int whence</var>)</p>
<p>Seeks to the specified offset. whence can be R_IO_SEEK_SET, R_IO_SEEK_CUR, or R_IO_SEEK_END.</p> <h2>MEMORY MAPPING</h2>
<p><var>RIOMap *</var> <code>r_io_map_add</code>(<var>RIO *io</var>, <var>int fd</var>, <var>int flags</var>, <var>ut64 delta</var>, <var>ut64 addr</var>, <var>ut64 size</var>)</p>
<p>Creates a new memory map from file descriptor fd at virtual address addr with size size, starting from file offset delta. <var>bool</var> <code>r_io_map_del</code>(<var>RIO *io</var>, <var>ut32 id</var>)</p>
<p>Deletes the map with the given id. <var>RIOMap *</var> <code>r_io_map_get</code>(<var>RIO *io</var>, <var>ut32 id</var>)</p>
<p>Retrieves the map with the given id. <var>RIOMap *</var> <code>r_io_map_get_at</code>(<var>RIO *io</var>, <var>ut64 vaddr</var>)</p>
<p>Gets the map covering the virtual address vaddr.</p> <h2>BANKING</h2>
<p><var>RIOBank *</var> <code>r_io_bank_new</code>(<var>const char *name</var>)</p>
<p>Creates a new bank with the given name. <var>bool</var> <code>r_io_bank_add</code>(<var>RIO *io</var>, <var>RIOBank *bank</var>)</p>
<p>Adds a bank to the I/O context. <var>bool</var> <code>r_io_bank_use</code>(<var>RIO *io</var>, <var>ut32 bankid</var>)</p>
<p>Switches to the specified bank.</p> <h2>CACHING</h2>
<p><var>bool</var> <code>r_io_cache_write_at</code>(<var>RIO *io</var>, <var>ut64 addr</var>, <var>const ut8 *buf</var>, <var>int len</var>)</p>
<p>Writes to the cache at the specified address. <var>bool</var> <code>r_io_cache_read_at</code>(<var>RIO *io</var>, <var>ut64 addr</var>, <var>ut8 *buf</var>, <var>int len</var>)</p>
<p>Reads from the cache at the specified address. <var>void</var> <code>r_io_cache_commit</code>(<var>RIO *io</var>, <var>ut64 from</var>, <var>ut64 to</var>, <var>bool many</var>)</p>
<p>Commits cached changes to the underlying storage.</p> <h2>UNDO FUNCTIONALITY</h2>
<p><var>int</var> <code>r_io_undo_init</code>(<var>RIO *io</var>)</p>
<p>Initializes undo functionality. <var>void</var> <code>r_io_undo_enable</code>(<var>RIO *io</var>, <var>int seek</var>, <var>int write</var>)</p>
<p>Enables seek and/or write undo tracking. <var>void</var> <code>r_io_wundo_new</code>(<var>RIO *io</var>, <var>ut64 off</var>, <var>const ut8 *data</var>, <var>int len</var>)</p>
<p>Records a write operation for undo.</p> <h2>EXAMPLES</h2>
<p>Opening and reading a file:</p> <pre>RIO *io = r_io_new();
RIODesc *desc = r_io_open(io, &quot;/bin/ls&quot;, R_PERM_R, 0);
if (desc) {
    ut8 buf[64];
    r_io_read_at(io, 0, buf, sizeof(buf));
}
r_io_free(io);</pre> <p>Creating a memory map:</p> <pre>RIO *io = r_io_new();
RIODesc *desc = r_io_open_nomap(io, &quot;malloc://1024&quot;, R_PERM_RW, 0);
if (desc) {
    RIOMap *map = r_io_map_add(io, desc-&gt;fd, R_PERM_RW, 0, 0x1000, 1024);
}
r_io_free(io);</pre> <p>Using cache for temporary modifications:</p> <pre>RIO *io = r_io_new();
r_io_open(io, &quot;file.bin&quot;, R_PERM_RW, 0);
ut8 data[] = {0x90, 0x90}; // NOP NOP
r_io_cache_write_at(io, 0x100, data, 2);
// Changes are cached, not written to file yet
r_io_cache_commit(io, 0x100, 0x102, false);
// Now changes are committed
r_io_free(io);</pre> <h2>SEE ALSO</h2>
<p>r_core(3), r_bin(3), r_anal(3)</p> <h2>AUTHORS</h2>
<p>The radare2 project team.</p>
