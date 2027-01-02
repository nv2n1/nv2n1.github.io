---
title: "tina-convert(1)"
name: "tina-convert"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tina-convert/"
description: "tina-convert – convert Tina database files from one format to another"
---

<p><code>tina-convert</code> – convert Tina database files from one format to another</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tina-convert</code></td> <td>[<code>-d</code> | <code>--debug</code>] [<code>-v</code> | <code>--verbose</code>] <code>convert</code> [<code>-I</code> <var>infmt</var>] [<code>-O</code> <var>outfmt</var>] [<code>-o</code> <var>target</var>] <var>source</var></td> </tr>
</table><table> <tr> <td><code>tina-convert</code></td> <td>[<code>-d</code> | <code>--debug</code>] [<code>-v</code> | <code>--verbose</code>] <code>list</code> <code>formats</code></td> </tr>
</table><table> <tr> <td><code>tina-convert</code></td> <td>[<code>-h</code> | <code>--help</code>] [<code>-V</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>tina-convert</code> tool is used to read a tree of <code>tina</code> database items and represent it in a different format. It currently supports three formats passed via the <code>-I</code> and/or <code>-O</code> command-line options:</p>
<dl> 
<dt><var>tina</var></dt> 
<dd>The native <code>tina</code> database format.</dd> 
<dt><var>json</var></dt> 
<dd>A hierarchical structure represented as a JSON object.</dd> 
<dt><var>yaml</var></dt> 
<dd>A hierarchical structure represented as a YAML object.</dd>
</dl> <h2>FILES</h2>
<p>If the source filename is specified as “-”, <code>tina-convert</code> will read the data from its standard input stream. If a target filename is not specified via the <code>-o</code> command-line option, or if it is specified as “-”, <code>tina-convert</code> will write the converted entries to its standard output stream.</p> <h2>EXIT STATUS</h2>
<p>The <code>tina-convert</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Read the <code>tina</code> database, represent it as JSON:</p>

<p><code>tina-convert convert -O json ~/.tina</code></p>
<p>Do the same and save the result as a file:</p>

<p><code>tina-convert convert -O json -o tina.json ~/.tina</code></p>
<p>Read that file and convert it back to the native format, needlessly specifying the output format since <var>tina</var> is the default for both input and output:</p>

<p><code>tina-convert convert -I json -O tina tina.json</code></p> <h2>AUTHORS</h2>
<p>The <code>tina-convert</code> tool, along with its documentation, is developed as part of the <code>tina</code> tool by Peter Pentchev ⟨roam@ringlet.net⟩.</p>
