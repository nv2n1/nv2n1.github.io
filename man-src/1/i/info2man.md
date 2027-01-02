---
title: "info2man(1)"
name: "info2man"
section: "1"
letter: "i"
url: "/docs/linux/man/1-info2man/"
description: "info2man – generate man pages from info documents"
---

<p>info2man – generate man pages from info documents</p> <h2>SYNOPSIS</h2>
<pre><code>info2man info-file</code></pre><h2>DESCRIPTION</h2>
<p><b>info2man</b> converts a GNU info file to a man page. It first generates a POD (Plain Old Documentation) file using <b>info2pod</b>(1), then converts this to a man page using <b><a href="/docs/linux/man/1-pod2man/">pod2man</a></b>(1).</p>
<p><i>info-file</i> should be the full path to the info file (probably in <i>/usr/share/info</i> or similar).</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>NOTES</h2>
<p>The style of info documentation and man pages differs considerably. Info documentation is generally written as a book, making full use of chapters, hyperlinks, footnotes, and the like. By contrast, man pages are often intended as something closer to a reference card.</p>
<p>That said, many people prefer the interface used to view man pages (a normal pager) to the available info browsers. This program will convert the form, but not the content; don't expect it to possess the artificial intelligence necessary to turn a lengthy interconnected info file into a man page that is a model of conciseness!</p> <h2>AUTHOR</h2>
<p>Cameron Simpson &lt;cs@zip.com.au&gt; wrote <b>info2man</b>.</p>
<p>Colin Watson &lt;cjwatson@debian.org&gt; wrote this manual page.</p> <h2>SEE ALSO</h2>
<p><b>info2pod</b>(1), <b><a href="/docs/linux/man/1-pod2man/">pod2man</a></b>(1).</p>
