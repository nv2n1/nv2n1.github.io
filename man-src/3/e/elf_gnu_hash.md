---
title: "elf_gnu_hash(3)"
name: "elf_gnu_hash"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_gnu_hash/"
description: "elf_hash, elf_gnu_hash – Compute the standard ELF hash or GNU hash of a string."
---

<p>elf_hash, elf_gnu_hash – Compute the standard ELF hash or GNU hash of a string.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
unsigned long int elf_hash(const char *string);
unsigned long int elf_gnu_hash(const char *string);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_hash</b> function computes the standard ELF hash value for a null-terminated string. The hash values are typically used in ELF object files for symbol table hashing. The hash function is used in SHT_HASH sections as it avoids generating architecture-dependent values and is suitable for use across architectures.</p>
<p>The <b>elf_gnu_hash</b> function computes the GNU-style hash value of a null-terminated string, used in the <b>SHT_GNU_HASH</b> section.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>string</i></dt> 
<dd>NULL-terminated string to be hashed.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>These functions return a hash value for <i>string</i>. Only the lower 32 bits of the return value are used.</p>
 <h2>SEE ALSO</h2>
<p><b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_hash (), elf_gnu_hash ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf_gnu_hash</b> first appeared in elfutils 0.122. This function is a elfutils libelf extension and may not be available in other libelf implementations.</p>
