---

title: "libspectrum(3)"
name: "libspectrum"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libspectrum/"
description: "libspectrum – Sinclair ZX Spectrum support library"
---

<p>libspectrum – Sinclair ZX Spectrum support library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libspectrum.h&gt;
libspectrum_error libspectrum_init( void );
void libspectrum_end( void );
libspectrum_error libspectrum_identify_file( libspectrum_id_t *type, const char *filename, const unsigned char *buffer, size_t length );
libspectrum_error libspectrum_snap_read( libspectrum_snap *snap, const libspectrum_byte *buffer, size_t length, libspectrum_id_t type, const char *filename );
libspectrum_error libspectrum_tape_read( libspectrum_tape *tape, const libspectrum_byte *buffer, size_t length, libspectrum_id_t type, const char *filename );
libspectrum_error libspectrum_rzx_read( libspectrum_rzx *rzx, const libspectrum_byte *buffer, size_t length );</code></pre><p>Additional public helper APIs are documented in `libspectrum.txt', including the zlib helpers libspectrum_zlib_inflate() and libspectrum_zlib_compress(), the allocation helper macros libspectrum_new, libspectrum_new0 and libspectrum_renew, the growable buffer API libspectrum_buffer_alloc() through libspectrum_buffer_append(), RZX signature inspection helpers such as libspectrum_rzx_get_keyid() and libspectrum_rzx_get_signature(), and state/query helpers such as libspectrum_tape_state() and libspectrum_ide_dirty().</p><h2>DESCRIPTION</h2>
<p><i>libspectrum</i> is a library for reading and writing some of the file formats used by emulators of the Sinclair ZX Spectrum. It also contains routines providing information about the various Spectrum clones which were available.</p>
<p>The file formats currently supported by <i>libspectrum</i> are:</p>
<ul> <li>Snapshots: .z80, .szx, .sna (all read/write), .zxs, .sp., .snp and +D snapshots (read only).</li> <li>Tape images: .tzx, .tap, .spc, .sta, .ltp (read/write) and .pzx, Warajevo .tap, Z80Em and CSW version 1 (read only).</li> <li>Input recordings: .rzx (read/write).</li> <li>Disk images: .dsk (both plain and extended), .d40, .d80, .fdi, .img, .mgt, .opd, .sad, .scl, .td0, .trd and .udi (identification only).</li> <li>Timex cartridges: .dck (read only).</li> <li>IDE hard disk images: .hdf (read/write).</li> <li>Microdrive cartridge images: .mdr (read/write).</li>
</ul>
<p>Additionally, any files compressed with <i><a href="/docs/linux/man/3-bzip2/">bzip2</a></i>(3), <i><a href="/docs/linux/man/3-gzip/">gzip</a></i>(3) or <i>zip</i>(3) can be read and will be transparently decompressed.</p>
<p>Full documentation for <i>libspectrum</i> is provided in `<i>libspectrum.txt</i>'.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-bzip2/">bzip2</a></i>(3), <i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-gzip/">gzip</a></i>(3), <i>zip</i>(3).</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk)</p>
