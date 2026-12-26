---

title: "ocamlobjinfo(1)"
name: "ocamlobjinfo"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlobjinfo/"
description: "ocamlobjinfo – dump information about OCaml compiled objects"
---

<p>ocamlobjinfo – dump information about OCaml compiled objects</p> <h2>SYNOPSIS</h2>
<pre><code>ocamlobjinfo file ...</code></pre><h2>DESCRIPTION</h2>
<p>Dump information contained in OCaml compiled objects. It works on .cmi, .cmo, .cma, .cmx, .cmxa, .cmxs files and pure bytecode executables.</p>
<p><b>ocamlobjinfo</b> is able to show information regarding: <br/>
</p>
<dl> 
 
<dd>module names <p>unit names</p> <p>declared primitives</p> <p>imported interfaces</p> <p>md5sums of imported interfaces</p> <p>forced custom mode</p> <p>extra C libraries needed</p> <p>extra C flags needed</p> <p>use of unsafe features</p> </dd>
</dl>
<p>depending on its arguments.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1), <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Stefano Zacchiroli &lt;zack@debian.org&gt; and Stéphane Glondu &lt;glondu@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
