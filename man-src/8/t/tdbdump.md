---
title: "tdbdump(8)"
name: "tdbdump"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tdbdump/"
description: "tdbdump – tool for printing the contents of a TDB file"
---

<p>tdbdump – tool for printing the contents of a TDB file</p> <h2>SYNOPSIS</h2>
<pre><code>tdbdump [-k keyname] [-e] [-h] [-x]
    {filename}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b>samba</b>(1) suite.</p>
<p><b>tdbdump</b> is a very simple utility that 'dumps' the contents of a TDB (Trivial DataBase) file to standard output in a human-readable format.</p>
<p>This tool can be used when debugging problems with TDB files. It is intended for those who are somewhat familiar with Samba internals.</p> <h2>OPTIONS</h2>
<p>-h</p>
<p>Get help information.</p>
<p>-k <i>keyname</i></p>
<p>The <b>-k</b> option restricts dumping to a single key, if found.</p>
<p>-e</p>
<p>The <b>-e</b> tries to dump out from a corrupt database. Naturally, such a dump is unreliable, at best.</p>
<p>-x</p>
<p>The <b>-x</b> changes the output data to a hex dump, from the default mix of ASCII and hex dump.</p> <h2>VERSION</h2>
<p>This man page is correct for version 3 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The tdbdump man page was written by Jelmer Vernooij.</p>
