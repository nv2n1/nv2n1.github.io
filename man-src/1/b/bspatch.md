---

title: "bspatch(1)"
name: "bspatch"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bspatch/"
description: "bspatch – apply a patch built with bsdiff(1)"
---

<p><code>bspatch</code> – apply a patch built with <a href="/docs/linux/man/1-bsdiff/">bsdiff</a>(1)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bspatch</code></td> <td>⟨<var>oldfile</var>⟩ ⟨<var>newfile</var>⟩ ⟨<var>patchfile</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bspatch</code> generates ⟨<var>newfile</var>⟩ from ⟨<var>oldfile</var>⟩ and ⟨<var>patchfile</var>⟩ where ⟨<var>patchfile</var>⟩ is a binary patch built by <a href="/docs/linux/man/1-bsdiff/">bsdiff</a>(1).</p>
<p><code>bspatch</code> uses memory equal to the size of ⟨<var>oldfile</var>⟩ plus the size of ⟨<var>newfile</var>⟩, but can tolerate a very small working set without a dramatic loss of performance.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bsdiff/">bsdiff</a>(1)</p> <h2>AUTHORS</h2>
<p>Colin Percival ⟨cperciva@freebsd.org⟩</p>
