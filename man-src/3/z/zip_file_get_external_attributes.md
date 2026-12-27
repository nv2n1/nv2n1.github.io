---
title: "zip_file_get_external_attributes(3)"
name: "zip_file_get_external_attributes"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_get_external_attributes/"
description: "zip_file_get_external_attributes – get external attributes for file in zip"
---

<p><code>zip_file_get_external_attributes</code> – get external attributes for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_get_external_attributes(zip_t *archive, zip_uint64_t index, zip_flags_t flags, zip_uint8_t *opsys, zip_uint32_t *attributes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_get_external_attributes</code>() function returns the operating system and external attributes for the file at position <var>index</var> in the zip archive. The external attributes usually contain the operating system-specific file permissions. If <var>flags</var> is set to <code>ZIP_FL_UNCHANGED</code>, the original unchanged values are returned. If <var>opsys</var> or <var>attributes</var> are <code>NULL</code>, they are not filled in.</p>
<p>The following operating systems are defined by the zip specification:</p>
<ul> <li><code>ZIP_OPSYS_ACORN_RISC</code></li> <li><code>ZIP_OPSYS_ALTERNATE_MVS</code></li> <li><code>ZIP_OPSYS_AMIGA</code></li> <li><code>ZIP_OPSYS_ATARI_ST</code></li> <li><code>ZIP_OPSYS_BEOS</code></li> <li><code>ZIP_OPSYS_CPM</code></li> <li><code>ZIP_OPSYS_DOS</code></li> <li><code>ZIP_OPSYS_MACINTOSH</code></li> <li><code>ZIP_OPSYS_MVS</code></li> <li><code>ZIP_OPSYS_OPENVMS</code></li> <li><code>ZIP_OPSYS_OS_2</code></li> <li><code>ZIP_OPSYS_OS_400</code></li> <li><code>ZIP_OPSYS_OS_X</code></li> <li><code>ZIP_OPSYS_TANDEM</code></li> <li><code>ZIP_OPSYS_UNIX</code></li> <li><code>ZIP_OPSYS_VFAT</code></li> <li><code>ZIP_OPSYS_VM_CMS</code></li> <li><code>ZIP_OPSYS_VSE</code></li> <li><code>ZIP_OPSYS_WINDOWS_NTFS</code> (uncommon, use <code>ZIP_OPSYS_DOS</code> instead)</li> <li><code>ZIP_OPSYS_Z_SYSTEM</code></li>
</ul>
<p>The defines above follow the PKWARE Inc. Appnote; please note that the InfoZIP Appnote has a slightly different mapping.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, 0 is returned. In case of an error, <code>-1</code> is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>EXAMPLES</h2>
<p>The following code can be used to expand <var>attributes</var> if the operating system is <code>ZIP_OPSYS_DOS</code>.</p> <pre>#include &lt;sys/stat.h&gt;

#define FA_RDONLY       0x01            // FILE_ATTRIBUTE_READONLY
#define FA_DIREC        0x10            // FILE_ATTRIBUTE_DIRECTORY

static mode_t
_zip_dos_attr2mode(zip_uint32_t attr)
{
   mode_t m = S_IRUSR | S_IRGRP | S_IROTH;
   if (0 == (attr &amp; FA_RDONLY))
      m |= S_IWUSR | S_IWGRP | S_IWOTH;

   if (attr &amp; FA_DIREC)
      m = (S_IFDIR | (m &amp; ~S_IFMT)) | S_IXUSR | S_IXGRP | S_IXOTH;

   return m;
}</pre> <h2>ERRORS</h2>
<p><code>zip_file_get_external_attributes</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_set_external_attributes(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_get_external_attributes</code>() was added in libzip 0.11.2.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
