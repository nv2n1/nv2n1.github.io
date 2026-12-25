---
title: "sd_id128_from_string(3)"
name: "sd_id128_from_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_id128_from_string/"
description: "sd_id128_to_string, SD_ID128_TO_STRING, SD_ID128_STRING_MAX, sd_id128_to_uuid_string, SD_ID128_TO_UUID_STRING, SD_ID128_UUID_STRING_MAX, sd_id128_from_string – Format or parse 128-bit IDs as strings"
---

<p>sd_id128_to_string, SD_ID128_TO_STRING, SD_ID128_STRING_MAX, sd_id128_to_uuid_string, SD_ID128_TO_UUID_STRING, SD_ID128_UUID_STRING_MAX, sd_id128_from_string – Format or parse 128-bit IDs as strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-id128.h&gt;
#define SD_ID128_STRING_MAX 33U
#define SD_ID128_UUID_STRING_MAX 37U
#define SD_ID128_TO_STRING(id) ...
#define SD_ID128_TO_UUID_STRING(id) ...
char
    *sd_id128_to_string(sd_id128_t id, char s[static SD_ID128_STRING_MAX]);
char
    *sd_id128_to_uuid_string(sd_id128_t id, char s[static SD_ID128_UUID_STRING_MAX]);
int
    sd_id128_from_string(const char *s, sd_id128_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_id128_to_string()</b> formats a 128-bit ID as a character string. It expects the ID and a string array capable of storing 33 characters (<b>SD_ID128_STRING_MAX</b>). The ID will be formatted as 32 lowercase hexadecimal digits and be terminated by a <b>NUL</b> byte.</p>
<p><b>SD_ID128_TO_STRING()</b> is a macro that wraps <b>sd_id128_to_string()</b> and passes an appropriately sized buffer as second argument, allocated as C99 compound literal. Each use will thus implicitly acquire a suitable buffer on the stack which remains valid until the end of the current code block. This is usually the simplest way to acquire a string representation of a 128-bit ID in a buffer that is valid in the current code block.</p>
<p><b>sd_id128_to_uuid_string()</b> and <b>SD_ID128_TO_UUID_STRING()</b> are similar to these two functions/macros, but format the 128-bit values as RFC4122 UUIDs, i.e. a series of 36 lowercase hexadecimal digits and dashes, terminated by a <b>NUL</b> byte.</p>
<p><b>sd_id128_from_string()</b> implements the reverse operation: it takes a 33 character string with 32 hexadecimal digits (either lowercase or uppercase, terminated by <b>NUL</b>) and parses them back into a 128-bit ID returned in <i>ret</i>. Alternatively, this call can also parse a 37-character string with a 128-bit ID formatted as RFC UUID. If <i>ret</i> is passed as <b>NULL</b> the function will validate the passed ID string, but not actually return it in parsed form.</p>
<p>Note that when formatting and parsing 36 character UUIDs this is done strictly in Big Endian byte order, i.e. according to <b>RFC4122</b>[1] Variant 1 rules, even if the UUID encodes a different variant. This matches behaviour in various other Linux userspace tools. It's probably wise to avoid UUIDs of other variant types.</p>
<p>For more information about the &quot;sd_id128_t&quot; type see <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3). Note that these calls operate the same way on all architectures, i.e. the results do not depend on endianness.</p>
<p>When formatting a 128-bit ID into a string, it is often easier to use a format string for <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). This is easily done using the <b>SD_ID128_FORMAT_STR</b> and <b>SD_ID128_FORMAT_VAL()</b> macros. For more information see <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>sd_id128_to_string()</b> always succeeds and returns a pointer to the string array passed in. <b>sd_id128_from_string()</b> returns 0 on success, in which case <i>ret</i> is filled in, or a negative errno-style error code.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_id128_to_string()</b> and <b>sd_id128_from_string()</b> were added in version 187.</p>
<p><b>sd_id128_to_uuid_string()</b> was added in version 251.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC4122</dd>
</dl>
<p>https://tools.ietf.org/html/rfc4122</p>
