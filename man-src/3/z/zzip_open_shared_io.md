---
title: "zzip_open_shared_io(3)"
name: "zzip_open_shared_io"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_open_shared_io/"
description: "zzip_open, zzip_open_ext_io, zzip_open_shared_io – start usage."
---

<p>zzip_open, zzip_open_ext_io, zzip_open_shared_io – start usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_FILE*
zzip_open(zzip_char_t* filename, int o_flags)
ZZIP_FILE*
zzip_open_ext_io(zzip_char_t* filename, int o_flags, int o_modes, zzip_strings_t* ext,
                 zzip_plugin_io_t io)
ZZIP_FILE*
zzip_open_shared_io(ZZIP_FILE* stream, zzip_char_t* filename, int o_flags, int o_modes,
                    zzip_strings_t* ext, zzip_plugin_io_t io)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_open</i> function will <i><a href="/docs/linux/man/2-open/">open</a>(2)</i> a real/zipped file</p>
<p> <br/> It has some magic functionality builtin - it will first try to open the given &lt;emphasis&gt;filename&lt;/emphasis&gt; as a normal file. If it does not exist, the given path to the filename (if any) is split into its directory-part and the file-part. A &quot;.zip&quot; extension is then added to the directory-part to create the name of a zip-archive. That zip-archive (if it exists) is being searched for the file-part, and if found a zzip-handle is returned.</p>
<p> <br/> Note that if the file is found in the normal fs-directory the returned structure is mostly empty and the <i>zzip_read</i> call will use the libc <i><a href="/docs/linux/man/2-read/">read</a>(2)</i> to obtain data. Otherwise a <i>zzip_file_open</i> is performed and any error mapped to <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>
<p> <br/> There was a possibility to transfer zziplib-specific openmodes through o_flags but you should please not use them anymore and look into <i>zzip_open_ext_io</i> to submit them down. The <i>zzip_open</i> function is shallow in that it just extracts the zzipflags and calls</p>
<p> <br/> <i>zzip_open_ext_io(filename, o_flags, zzipflags|0664, 0, 0) </i></p>
<p> <br/> you must stop using this extra functionality (not well known anyway) since zzip_open might be later usable to open files for writing in which case the _EXTRAFLAGS will get in conflict.</p>
<p> <br/> compare with <i><a href="/docs/linux/man/2-open/">open</a>(2)</i> and <i>zzip_fopen</i></p>
<p> <br/> The <i>zzip_open_ext_io</i> function uses explicit ext and io instead of the internal defaults, setting them to zero is equivalent to <i>zzip_open</i></p>
<p> <br/> note that the two flag types have been split into an o_flags (for fcntl-like openflags) and o_modes where the latter shall carry the zzip_flags and possibly accessmodes for unix filesystems. Since this version of zziplib can not write zipfiles, it is not yet used for anything else than zzip-specific modeflags.</p>
<p> <br/> The <i>zzip_open_ext_io</i> function returns a new zzip-handle (use <i>zzip_close</i> to return it). On error the <i>zzip_open_ext_io</i> function will return null setting <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>
<p> <br/> If any ext_io handlers were used then the referenced structure should be static as the allocated ZZIP_FILE does not copy them.</p>
<p> <br/> The <i>zzip_open_shared_io</i> function takes an extra stream argument - if a handle has been then ext/io can be left null and the new stream handle will pick up the ext/io. This should be used only in specific environment however since <i>zzip_file_real</i> does not store any ext-sequence.</p>
<p> <br/> The benefit for the <i>zzip_open_shared_io</i> function comes in when the old file handle was openened from a file within a zip archive. When the new file is in the same zip archive then the internal zzip_dir structures will be shared. It is even quicker, as no check needs to be done anymore trying to guess the zip archive place in the filesystem, here we just check whether the zip archive's filepath is a prefix part of the filename to be opened.</p>
<p> <br/> Note that the <i>zzip_open_shared_io</i> function is also used by <i>zzip_freopen</i> that will unshare the old handle, thereby possibly closing the handle.</p>
<p> <br/> The <i>zzip_open_shared_io</i> function returns a new zzip-handle (use <i>zzip_close</i> to return it). On error the <i>zzip_open_shared_io</i> function will return null setting <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
