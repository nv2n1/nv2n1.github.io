---
title: "otcldoc(1)"
name: "otcldoc"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otcldoc/"
description: "otcldoc – simple script for translating otcl classes into an html hyperlinked document"
---

<p>otcldoc – simple script for translating otcl classes into an html hyperlinked document</p> <h2>SYNOPSIS</h2>
<pre><code>otcldoc [-h index-header-file] [ -d output-dir ] [ -i index-file-name ] [ -c class-string ] files ...</code></pre><h2>DESCRIPTION</h2>
<p><b>otcldoc</b> simple script for translating otcl classes into an html hyperlinked document. Inspired by javadoc.</p>
<p>Basic algorithm: for a given set of input files, find all Class definitions. Put the text in the comment immediately preceding the class def in the &quot;description&quot; section of the doc. Parse the Class definition to locate superclasses and at that to the &quot;superclasses&quot; section. Locate each method labeled as instproc, public, or private, and enter desriptions in the &quot;Public/Private Methods&quot; sections of the html doc.</p>
 <h2>AUTHOR</h2>
<p>YunQiang Su &lt;wzssyqa@gmail.com&gt;</p>
