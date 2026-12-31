---

title: "funclose(3)"
name: "funclose"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funclose/"
description: "FunClose – close a Funtools data file"
---

<p>FunClose – close a Funtools data file</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  void FunClose(Fun fun)</code></pre><h2>DESCRIPTION</h2>
<p>The <b></b><b><i>FunClose()</i></b><b></b> routine closes a previously-opened Funtools data file, freeing control structures. If a Funtools reference handle was passed to the <i>FunOpen()</i> call for this file, and if copy mode also was specified for that file, then <i>FunClose()</i> also will copy the remaining extensions from the input file to the output file (if the input file still is open). Thus, we recommend always closing the output Funtools file <b>before</b> the input file. (Alternatively, you can call <i>FunFlush()</i> explicitly).</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
