---

title: "mono-symbolicate(1)"
name: "mono-symbolicate"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mono-symbolicate/"
description: "mono-symbolicate – Mono Symbolicate Tool"
---

<p>mono-symbolicate – Mono Symbolicate Tool</p> <h2>SYNOPSIS</h2>
<p>mono-symbolicate &lt;msym dir&gt; &lt;input file&gt;</p><p>mono-symbolicate store-symbols &lt;msym dir&gt; [&lt;dir&gt;]+</p><h2>DESCRIPTION</h2>
<p>mono-symbolicate is a tool that converts a stack trace with &lt;filename unknown&gt;:0 into one with file names and line numbers.</p>
<p>When mono-symbolicate is called with a symbol directory and a file containing a stacktrace:</p>
<p><b>mono-symbolicate &lt;msym dir&gt; &lt;input file&gt;</b></p>
<p>The tool writes into stdout the file contents while adding file location to stack frames when it is possible to symbolicate with the symbols available on the symbol directory.</p>
<p>Managed symbols .exe/.dll can be added to the symbol directory by doing:</p>
<p><b>mono-symbolicate store-symbols &lt;msym dir&gt; [&lt;dir&gt;]+</b></p> <h2>AUTHOR</h2>
<p>Written by Marcos Henrich</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 Xamarin.</p> <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-devel-list for details.</p> <h2>WEB SITE</h2>
<p>Visit http://www.mono-project.com for details</p>
