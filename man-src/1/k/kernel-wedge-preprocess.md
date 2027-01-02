---
title: "kernel-wedge-preprocess(1)"
name: "kernel-wedge-preprocess"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel-wedge-preprocess/"
description: "kernel-wedge-preprocess – process a module list file"
---

<p>kernel-wedge-preprocess – process a module list file</p> <h2>SYNOPSIS</h2>
<pre><code>kernel-wedge preprocess module-list module-dir</code></pre><h2>DESCRIPTION</h2>
<p>Preprocesses the <i>module-list</i>, performing list includes and module excludes, removing blank lines and comments, and expanding wildcards. Emits a list of filenames to stdout.</p>
<p>Return 1 if a required module or directory is missing, unless $KW_CHECK_NONFATAL is non-empty.</p>
<p>The supported wildcards are:</p>

<table> <tr> <td><b>?</b></td> <td>Match a single character within a path component</td> </tr> <tr> <td><b>*</b></td> <td>Match any number of characters within a path component</td> </tr> <tr> <td><b>**</b></td> <td>Match any number of characters including multiple path components</td> </tr>
</table>
<p>On Linux, '-' and '_' also match each other since the kernel and kmod treat them as equivalent in module names.</p> <h2>AUTHOR</h2>
<p>Joey Hess, Ben Hutchings &lt;ben@decadent.org.uk&gt;</p>
