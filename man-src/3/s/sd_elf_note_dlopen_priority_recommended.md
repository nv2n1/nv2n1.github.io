---
title: "SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED(3)"
name: "sd_elf_note_dlopen_priority_recommended"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_elf_note_dlopen_priority_recommended/"
description: "SD_ELF_NOTE_DLOPEN, SD_ELF_NOTE_DLOPEN_VENDOR, SD_ELF_NOTE_DLOPEN_TYPE, SD_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED, SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED, SD_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED – Embed ELF .note.dlopen metadata for shared library dependencies"
---

<p>SD_ELF_NOTE_DLOPEN, SD_ELF_NOTE_DLOPEN_VENDOR, SD_ELF_NOTE_DLOPEN_TYPE, SD_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED, SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED, SD_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED – Embed ELF .note.dlopen metadata for shared library dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-dlopen.h&gt;
SD_ELF_NOTE_DLOPEN(feature, description, priority, soname...)
#define SD_ELF_NOTE_DLOPEN_VENDOR "FDO"
#define SD_ELF_NOTE_DLOPEN_TYPE UINT32_C(0x407c0c0a)
#define SD_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED    "required"
#define SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED "recommended"
#define SD_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED   "suggested"</code></pre><h2>DESCRIPTION</h2>
<p><b>SD_ELF_NOTE_DLOPEN()</b> is a macro that embeds a .note.dlopen ELF note section in the compiled binary, declaring a weak dependency on a shared library loaded via <b>dlopen()</b>. This implements the <b>ELF dlopen metadata</b>[1] specification, allowing package managers and build systems to discover runtime dependencies that are not visible through regular ELF <b>DT_NEEDED</b> entries.</p>
<p>The macro takes the following parameters:</p>
<p><i>feature</i></p>
<p>A short string identifying the feature this library provides (e.g. &quot;XKB&quot;, &quot;PCRE2&quot;).</p><p>Added in version 261.</p> <p><i>description</i></p>
<p>A human-readable description of what the library is used for.</p><p>Added in version 261.</p> <p><i>priority</i></p>
<p>One of <b>SD_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED</b>, <b>SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED</b>, or <b>SD_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED</b>, indicating how important the dependency is.</p><p>Added in version 261.</p> <p><i>soname...</i></p>
<p>One or more shared object names (sonames) for the library, e.g. &quot;libfoo.so.1&quot;. Multiple sonames may be specified as separate arguments (up to 5) for libraries that have changed soname across versions.</p><p>Added in version 261.</p> <p>The embedded metadata can be read from a compiled ELF binary using:</p>
 <pre>systemd-analyze dlopen-metadata <i>binary</i></pre> <h2>EXAMPLES</h2>
<p><b>Example 1. Single soname</b></p>
 <pre>#include &lt;systemd/sd-dlopen.h&gt;
SD_ELF_NOTE_DLOPEN(&quot;XKB&quot;, &quot;Keyboard layout support&quot;,
                    SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED,
                    &quot;libxkbcommon.so.0&quot;);</pre> <p><b>Example 2. Multiple sonames for different library versions</b></p>
 <pre>SD_ELF_NOTE_DLOPEN(&quot;crypt&quot;, &quot;Support for hashing passwords&quot;,
                    SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED,
                    &quot;libcrypt.so.2&quot;, &quot;libcrypt.so.1&quot;, &quot;libcrypt.so.1.1&quot;);</pre> <h2>NOTES</h2>
<p>The macros described here are header-only and do not require runtime linkage against <b>libsystemd</b>(3). Only the installed header and include path (as provided by <b>pkg-config --cflags libsystemd</b>) are needed.</p> <h2>HISTORY</h2>
<p><b>SD_ELF_NOTE_DLOPEN()</b>, <b>SD_ELF_NOTE_DLOPEN_VENDOR</b>, <b>SD_ELF_NOTE_DLOPEN_TYPE</b>, <b>SD_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED</b>, <b>SD_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED</b>, and <b>SD_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED</b> were added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-dlopen</b>(3), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>ELF dlopen metadata</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/elf_dlopen_metadata/</p>
