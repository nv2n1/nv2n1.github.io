---
title: "vis-complete(1)"
name: "vis-complete"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vis-complete/"
description: "vis-complete – Interactively complete file or word"
---

<p><code>vis-complete</code> – Interactively complete file or word</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vis-complete</code></td> <td>[<code>--file</code> | <code>--word</code>] [<var>--</var>] <var>pattern</var></td> </tr>
</table><table> <tr> <td><code>vis-complete</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vis-complete</code> takes a pattern on the command-line and completes file or word and displays them in a menu for the user to select one. Once the user has selected a completion, the completion (excluding the pattern) is printed to standard output.</p>
<p><code>vis-complete</code> uses vis-menu(1) as its user-interface, so see that page for more details.</p>
<dl> 
<dt><code>--file</code></dt> 
<dd>This passes <var>pattern</var> to <code>find</code> to obtain a list of matching file names (this is the default).</dd> 
<dt><code>--word</code></dt> 
<dd>This reads standard input to obtain a list of lines matching <var>pattern</var>.</dd> 
<dt><code>--</code></dt> 
<dd>An argument following this token will be treated as pattern, even if it would otherwise be a valid command-line option. <p>If encountered after a previous instance of <code>--</code> it is treated as a pattern.</p> </dd> 
<dt><var>pattern</var></dt> 
<dd>The pattern to be completed by file or word.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>If present, <code>vis-complete</code> prints a usage summary and exits, ignoring any other flag and arguments.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>vis-complete</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>In particular, like vis-menu(1), <code>vis-complete</code> prints nothing and sets its exit status to 1 if the user refused to select a file.</p> <h2>SEE ALSO</h2>
<p>vis(1), vis-menu(1)</p> <h2>BUGS</h2>
<p>Because <code>vis-complete</code> uses <a href="/docs/linux/man/1-find/">find</a>(1) to obtain the list of files, weird things might happen if you have control-characters in your filenames.</p>
