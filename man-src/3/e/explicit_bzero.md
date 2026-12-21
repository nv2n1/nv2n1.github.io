---

title: "explicit_bzero(3)"
name: "explicit_bzero"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explicit_bzero/"
description: "explicit_bzero – explicit byte-array zero"
---

<p>explicit_bzero – explicit byte-array zero</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
void explicit_bzero(size_t n;
           void s[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is similar to <b><a href="/docs/linux/man/3-bzero/">bzero</a></b>(3), but guarantees that compiler optimizations will not remove the erase operation if the compiler deduces that the operation is &quot;unnecessary&quot;.</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>explicit_bzero ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.25.</p>
<p>The <b>explicit_bzero</b>() function is a nonstandard extension that is also present on some of the BSDs. Some other implementations have a similar function, such as <b>memset_explicit</b>() or <b>memset_s</b>().</p> <h2>CAVEATS</h2>
<p>The <b>explicit_bzero</b>() function addresses a problem that security-conscious applications may run into when using <b>bzero</b>(): if the compiler can deduce that the location to be zeroed will never again be touched by a <i>correct</i> program, then it may remove the <b>bzero</b>() call altogether. This is a problem if the intent of the <b>bzero</b>() call was to erase sensitive data (e.g., passwords) to prevent the possibility that the data was leaked by an incorrect or compromised program. Calls to <b>explicit_bzero</b>() are never optimized away by the compiler.</p>
<p>The <b>explicit_bzero</b>() function does not solve all problems associated with erasing sensitive data:</p>
<dl> 
<dt>•</dt> 
<dd>The <b>explicit_bzero</b>() function does <i>not</i> guarantee that sensitive data is completely erased from memory. (The same is true of <b>bzero</b>().) For example, there may be copies of the sensitive data in a register and in &quot;scratch&quot; stack areas. The <b>explicit_bzero</b>() function is not aware of these copies, and can't erase them.</dd> 
<dt>•</dt> 
<dd>In some circumstances, <b>explicit_bzero</b>() can <i>decrease</i> security. If the compiler determined that the variable containing the sensitive data could be optimized to be stored in a register (because it is small enough to fit in a register, and no operation other than the <b>explicit_bzero</b>() call would need to take the address of the variable), then the <b>explicit_bzero</b>() call will force the data to be copied from the register to a location in RAM that is then immediately erased (while the copy in the register remains unaffected). The problem here is that data in RAM is more likely to be exposed by a bug than data in a register, and thus the <b>explicit_bzero</b>() call creates a brief time window where the sensitive data is more vulnerable than it would otherwise have been if no attempt had been made to erase the data.</dd>
</dl>
<p>Note that declaring the sensitive variable with the <b>volatile</b> qualifier does <i>not</i> eliminate the above problems. Indeed, it will make them worse, since, for example, it may force a variable that would otherwise have been optimized into a register to instead be maintained in (more vulnerable) RAM for its entire lifetime.</p>
<p>Notwithstanding the above details, for security-conscious applications, using <b>explicit_bzero</b>() is generally preferable to not using it. The developers of <b>explicit_bzero</b>() anticipate that future compilers will recognize calls to <b>explicit_bzero</b>() and take steps to ensure that all copies of the sensitive data are erased, including copies in registers or in &quot;scratch&quot; stack areas.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bstring/">bstring</a></b>(3), <b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-bzero/">bzero</a></b>(3)</p>
