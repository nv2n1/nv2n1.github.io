---
title: "sync-available(8)"
name: "sync-available"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sync-available/"
description: "sync-available – sync dpkg's available database with apt's database"
---

<p>sync-available – sync dpkg's available database with apt's database</p> <h2>SYNOPSIS</h2>
<p>sync-available</p><p>sync-available --version</p><p>sync-available --help</p><h2>DESCRIPTION</h2>
<p>This program updates the <b>dpkg</b>(8) <i>available</i> database with the data in the <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) package database. This is required for <b><a href="/docs/linux/man/1-grep-available/">grep-available</a></b>(1) and other similar programs to give up-to-date results.</p>
<p>The same functionality is available through <b>dselect</b>(8), when it is configured to use <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) as its acquisition method. However, this program does not require that <b>dselect</b>(8) is installed.</p> <h2>EXIT STATUS</h2>
<p>The program exits with status code <b>0</b> if all went well, and a non-zero status code otherwise.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Output the name and version of the program onto standard output stream.</dd> 
<dt><b>--help</b></dt> 
<dd>Give a brief usage statement on the standard output stream.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>The name of the directory where temporary files are created. Default is <i>/tmp</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>The program and this manual page were written by Antti-Juhani Kaijanaho &lt;ajk@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep-available/">grep-available</a></b>(1), <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8), <b>dpkg</b>(8), <b>dselect</b>(8)</p>
