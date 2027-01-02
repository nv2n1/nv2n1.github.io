---
title: "gnatinspect(1)"
name: "gnatinspect"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnatinspect/"
description: "gnatinspect – Query cross-references on source code"
---

<p>gnatinspect – Query cross-references on source code</p> <h2>SYNOPSIS</h2>
<pre><code>gnatinspect -Pproject [switches]</code></pre><h2>DESCRIPTION</h2>
<p>The reference source of information about <b>gnatinspect</b>, the GNATColl manual, should be available in various formats under the <i>/usr/share/doc/libgnatcoll-doc</i> directory. Else, please install the <b>libgnatcoll-doc</b> package.</p>
<p>When manipulating source code, programmers needs to know where the various symbols are defined, where they are used, and so on. Computing this information is tricky, especially for languages that support overloading of subprograms. By definition, a compiler understands the program and where each part comes from. Some compilers like GNAT and gcc can then generate extra output files (<b>.ali</b> and <b>.gli</b> respectively) which contain this information.</p>
<p>The <b>GNATCOLL.Xref</b> Ada library can aggregate all those files into a single sqlite database, answering queries such as: Give me the declaration for this entity, List all places where this entity is used, Show all subprograms that could be called in practice at this dispatching call, What files does this file depend on, Show me the call graph for this application... Instead of a direct access to the sqlite database, <b>gnatinspect</b> displays an interactive prompt that lets you perform various queries.</p>
<p><i>gnatinspect --help</i> will display the list of commands and their syntax.</p> <h2>SEE ALSO</h2>
<p>gnatcoll_db2ada(1) This manual page has been written by Nicolas Boulenguez &lt;nicolas@debian.org&gt; for the Debian project (and may be used by others).</p>
