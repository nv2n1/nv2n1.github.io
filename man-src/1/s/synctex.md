---

title: "synctex(1)"
name: "synctex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-synctex/"
description: "synctex – command line client tool to support the Synchronize TeXnology available in most TeX engines."
---

<p><code>synctex</code> – command line client tool to support the Synchronize TeXnology available in most TeX engines.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>synctex</code></td> <td><i>command</i> [<i>options</i>] [<i>args</i>]</td> </tr>
</table><h2>OVERVIEW</h2>
<p>The Synchronization TeXnology is a feature of recent TeX engines. It allows one to synchronize between input and output, which means to navigate from the source document to the typeset material and vice versa.</p>
<p>Run `synctex help' to access the built-in tool documentation.</p> <h2>TEX ENGINE OPTION -synctex=NUMBER</h2>
<ul> <li>If NUMBER=0 or no option is given, no synctex file is created.</li> <li>If NUMBER&lt;0, synctex files are text files.</li> <li>If NUMBER&gt;0, synctex files are compressed with gz.</li> <li>If NUMBER&amp;2, no .gz extension is used.</li> <li>If NUMBER&amp;4, activate form support, useful for pdftex.</li> <li>If NUMBER&amp;8, better file compression.</li>
</ul>
<p>Use for example `pdftex -synctex=15 foo.tex' to activate all the options.</p>
<p>Notice that LuaTeX option is `--synctex=NUMBER' with two dashes.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-synctex/">synctex</a>(5) <a href="/docs/linux/man/1-tex/">tex</a>(1)</p> <h2>AUTHOR</h2>
<p>The Synchronize TeXnology is essentially due to Jerome Laurens, with useful suggestions by some well known actors of the TeX world. SyncTeX is maintained as part of TeX Live.</p> <h2>HISTORY</h2>
<p>Revised on Sun Apr 23 09:54:20 UTC 2017.</p>
