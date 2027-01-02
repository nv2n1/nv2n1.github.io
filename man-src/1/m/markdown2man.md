---
title: "markdown2man(1)"
name: "markdown2man"
section: "1"
letter: "m"
url: "/docs/linux/man/1-markdown2man/"
description: "mkd2man – convert a markdown document into an mdoc manual page"
---

<p><code>mkd2man</code> – convert a markdown document into an mdoc manual page</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mkd2man</code></td> <td>[<code>-h</code>] [<code>-d</code> <var>date</var>] [<code>-s</code> <var>section</var>] [<code>-t</code> <var>title</var>] [<var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mkd2man</code> utility reads <var>file</var> and generates <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) input from markdown source. If unspecified, <var>file</var> is taken to be standard input.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-d</code>, <code>--date</code></dt> 
<dd>set the document date (‘Dd’) to <var>date</var> (preferrably in &quot;Month Day, Year&quot; format). If unspecified, <code>mkd2man</code> uses the file modification date or current date if reading is from standard input or if <a href="/docs/linux/man/2-stat/">stat</a>(2) fails.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>display help text.</dd> 
<dt><code>-s</code>, <code>--section</code></dt> 
<dd>set the document section (‘Dt’) to <var>section</var>. If unspecified, <code>mkd2man</code> uses <var>1</var>.</dd> 
<dt><code>-t</code>, <code>--title</code></dt> 
<dd>set the document title (‘Dt’) to <var>title</var>. If unspecified, <code>mkd2man</code> uses the suffix-stripped filename part of <var>file</var>. When reading is from stdin the title must be specified.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mkd2man</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mkd2html/">mkd2html</a>(1), mkd2latex(1), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7)</p> <h2>AUTHORS</h2>
<p><code>mkd2man</code> was written by Natasha &quot;Kerensikova&quot; Porte &lt;<a href="mailto:natacha@instinctive.eu">natacha@instinctive.eu</a>&gt; and Baptiste Daroussin &lt;<a href="mailto:bapt@freebsd.org">bapt@freebsd.org</a>&gt;. Manual page was originally written by Massimo Manghi &lt;<a href="mailto:mxmanghi@apache.org">mxmanghi@apache.org</a>&gt;, and rewritten to mdoc format by Svyatoslav Mishyn &lt;<a href="mailto:juef@openmailbox.org">juef@openmailbox.org</a>&gt;.</p>
