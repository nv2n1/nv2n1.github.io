---
title: "r_magic(3)"
name: "r_magic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_magic/"
description: "r_magic – File type detection library using magic numbers"
---

<p><code>r_magic</code> – File type detection library using magic numbers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_magic.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_magic</code> library provides file type detection using magic number patterns. It can identify file types by examining the content of files or buffers, similar to the Unix <a href="/docs/linux/man/1-file/">file</a>(1) command.</p>
<p>The library uses a database of magic patterns that describe how to recognize different file formats based on their binary signatures, text patterns, and structural characteristics.</p> <h2>INITIALIZATION</h2>
<p>A magic context holds the parsed magic database and runtime state; allocate one before attempting to probe files or buffers and free it when finished.</p> <pre>/* allocate and free a magic context */
RMagic *r_magic_new(int flags);
void r_magic_free(RMagic *ms);

/* example */
RMagic *magic = r_magic_new(R_MAGIC_NONE);
if (!magic) { /* handle allocation error */ }</pre> <p>After creating the instance you must load a magic database (or a buffer containing a magic database) before asking it to identify content.</p> <pre>/* load a database from a path or from memory */
bool r_magic_load(RMagic *ms, const char *magicfile);
bool r_magic_load_buffer(RMagic *ms, const ut8 *buf, size_t len);</pre> <h2>FILE TYPE DETECTION</h2>
<p>Once a magic instance is loaded it can inspect in-memory buffers. The function returns a pointer to an internal, NUL-terminated string describing the matching type (do not free it). If no match is found it returns NULL and you may call <code>r_magic_error</code>() to obtain diagnostics.</p> <pre>/* signatures */
const char *r_magic_buffer(RMagic *ms, const void *buf, size_t nb);</pre> <p>Use the buffer API when the data is already in memory (for example a block read from a file or a memory map). `libr/core` uses this approach when detecting the type of the current block being inspected (see `libr/core/cmd_magic.inc.c`), then combines the returned description with further actions (flags, printing or nested probes using offsets).</p> <pre>/* example: probe a memory buffer */
const char *type = r_magic_buffer(magic, data, data_len);
if (type) {
    printf(&quot;Buffer type: %s0, type);
} else {
    const char *err = r_magic_error(magic);
    fprintf(stderr, &quot;magic failed: %s0, err ? err : &quot;unknown&quot;);
}</pre> <h2>CONFIGURATION FLAGS</h2>
<p>Flags control how the magic engine behaves (what it searches for and the format of the output). Set flags when creating the instance or at runtime with <code>r_magic_setflags</code>():</p> <pre>void r_magic_setflags(RMagic *ms, int flags);</pre> <p>Common flags include MIME-only output or enabling debug diagnostics; many others tune which checks are performed (compressed files, ELF details, etc.).</p>
<dl> 
<dt><code>R_MAGIC_NONE</code></dt> 
<dd>No special flags</dd> 
<dt><code>R_MAGIC_DEBUG</code></dt> 
<dd>Enable debugging output</dd> 
<dt><code>R_MAGIC_MIME_TYPE</code></dt> 
<dd>Return only MIME type</dd> 
<dt><code>R_MAGIC_MIME_ENCODING</code></dt> 
<dd>Return only MIME encoding</dd> 
<dt><code>R_MAGIC_CONTINUE</code></dt> 
<dd>Return all matches, not just first</dd> 
<dt><code>R_MAGIC_RAW</code></dt> 
<dd>Do not translate unprintable characters</dd>
</dl> <h2>ERROR HANDLING</h2>
<p>The magic API reports human-readable error messages and an errno-like value when operations fail (for example, inability to open the magic file or parse its contents). Query these functions after an operation returns NULL/false.</p> <pre>const char *r_magic_error(RMagic *ms);
int r_magic_errno(RMagic *ms);</pre> <p>Callers should always check the return value of load/probe functions and then inspect `r_magic_error` for diagnostics. In long-running programs keep the magic instance around and reload only when the database changes (this is the pattern used in `libr/core`).</p> <h2>DATABASE MANAGEMENT</h2>
<p>The magic database can be loaded from the system default path, from a specific file, or from a buffer in memory. `r_magic_load_buffer` accepts either text magic source or compiled `.mgc` bytes already resident in memory. Helper functions also allow compiling and syntax-checking magic files.</p> <pre>/* signatures */
bool r_magic_load(RMagic *ms, const char *magicfile);
bool r_magic_load_buffer(RMagic *ms, const ut8 *buf, size_t len);
bool r_magic_compile(RMagic *ms, const char *magicfile);
bool r_magic_check(RMagic *ms, const char *magicfile);</pre> <p>In practice `libr/core` will call `r_magic_load` once (using the `dir.magic` configuration key) and reuse the returned context for multiple buffer probes. If you wish to supply a custom database at runtime use `r_magic_load_buffer` and keep the database itself out of the filesystem path.</p> <pre>/* example: load custom magic then probe a buffer */
if (!r_magic_load_buffer(magic, magic_db, magic_db_len)) {
    fprintf(stderr, &quot;failed to load magic: %s0, r_magic_error(magic));
}
const char *t = r_magic_buffer(magic, data, data_len);</pre> <h2>SUPPORTED FORMATS</h2>
<p>The library can detect hundreds of file formats including:</p>
<ul> <li>Executable formats (ELF, PE, Mach-O)</li> <li>Archives (ZIP, TAR, RAR)</li> <li>Images (JPEG, PNG, GIF, BMP)</li> <li>Documents (PDF, DOC, XLS)</li> <li>Audio/Video (MP3, MP4, AVI)</li> <li>Compressed files (GZ, BZ2, XZ)</li> <li>And many others</li>
</ul><p>The following examples demonstrate common, practical usages of the API.</p><p>1) Simple command-line file probe using an application-managed file read and <br/> `r_magic_buffer`.</p> <pre>#include &lt;r_magic.h&gt;
#include &lt;r_util/r_file.h&gt;
#include &lt;stdio.h&gt;

int main(int argc, char **argv) {
    size_t len = 0;
    char *data;
    if (argc &lt; 2) { return 1; }
    RMagic *m = r_magic_new(R_MAGIC_NONE);
    if (!m) { perror(&quot;r_magic_new&quot;); return 1; }
    if (!r_magic_load(m, &quot;/usr/share/radare2/magic.mgc&quot;)) {
        fprintf(stderr, &quot;load failed: %s0, r_magic_error(m));
        r_magic_free(m);
        return 1;
    }
    data = r_file_slurp(argv[1], &amp;len);
    if (!data) {
        perror(argv[1]);
        r_magic_free(m);
        return 1;
    }
    const char *t = r_magic_buffer(m, data, len);
    if (t) printf(&quot;%s: %s0, argv[1], t);
    free(data);
    r_magic_free(m);
    return 0;
}</pre> <p>2) Inspecting an in-memory block and reacting to generic &quot;data&quot; results. <br/> `libr/core` probes the current block and, when the result is generic <br/> (for example &quot;data&quot;), it may choose to continue searching at a different <br/> alignment or attempt more specific heuristics.</p> <pre>RMagic *m = r_magic_new(0);
r_magic_load(m, &quot;/usr/share/radare2/magic.mgc&quot;);
const char *info = r_magic_buffer(m, block, block_len);
if (info) {
    if (!strcmp(info, &quot;data&quot;)) {
        /* fallback: try different alignments or other detectors */
    } else {
        printf(&quot;info: %s0, info);
    }
}
r_magic_free(m);</pre> <p>3) Request MIME-only output — useful when integrating magic into <br/> automated pipelines.</p> <pre>r_magic_setflags(m, R_MAGIC_MIME_TYPE);
const char *mime = r_magic_buffer(m, data, size);
printf(&quot;MIME: %s0, mime ? mime : &quot;unknown&quot;);</pre> <h2>SEE ALSO</h2>
<p>r_bin(3), r_util(3)</p>
