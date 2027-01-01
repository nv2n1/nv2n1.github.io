---

title: "bsdiff(1)"
name: "bsdiff"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsdiff/"
description: "bsdiff – generate a patch between two binary files"
---

<p><code>bsdiff</code> – generate a patch between two binary files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bsdiff</code></td> <td>⟨<var>oldfile</var>⟩ ⟨<var>newfile</var>⟩ ⟨<var>patchfile</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bsdiff</code> compares ⟨<var>oldfile</var>⟩ to ⟨<var>newfile</var>⟩ and writes to ⟨<var>patchfile</var>⟩ a binary patch suitable for use by <a href="/docs/linux/man/1-bspatch/">bspatch</a>(1). When ⟨<var>oldfile</var>⟩ and ⟨<var>newfile</var>⟩ are two versions of an executable program, the patches produced are on average a factor of five smaller than those produced by any other binary patch tool known to the author.</p>
<p><code>bsdiff</code> uses memory equal to 17 times the size of ⟨<var>oldfile</var>⟩, and requires an absolute minimum working set size of 8 times the size of oldfile.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bspatch/">bspatch</a>(1)</p> <h2>AUTHORS</h2>
<p>Colin Percival ⟨cperciva@freebsd.org⟩</p>
