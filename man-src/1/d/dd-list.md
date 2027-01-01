---
title: "dd-list(1)"
name: "dd-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dd-list/"
description: "dd-list – nicely list .deb packages and their maintainers"
---

<p>dd-list – nicely list .deb packages and their maintainers</p> <h2>SYNOPSIS</h2>
<pre><code>dd-list [-hiusV] [--help] [--stdin] [--sources Sources_file] [--dctrl] [--version] [--uploaders] [package ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dd-list</b> produces nicely formatted lists of Debian (.deb) packages and their maintainers.</p>
<p>Input is a list of source or binary package names on the command line (or the standard input if <b>--stdin</b> is given). Output is a list of the following format, where package names are source packages by default:</p>
 <pre>J. Random Developer &lt;jrandom@debian.org&gt;</pre> <pre>j-random-package
j-random-other</pre> <pre>Diana Hacker &lt;diana@example.org&gt;</pre> <pre>fun-package
more-fun-package</pre> 
<p>This is useful when you want, for example, to produce a list of packages that need to attention from their maintainers, e.g., to be rebuilt when a library version transition happens.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print brief help message.</dd> 
<dt><b>-i</b>, <b>--stdin</b></dt> 
<dd>Read package names from the standard input, instead of taking them from the command line. Package names are whitespace delimited.</dd> 
<dt><b>-d</b>, <b>--dctrl</b></dt> 
<dd>Read package list from standard input in the format of a Debian package control file. This includes the status file, or output of apt-cache. This is the fastest way to use dd-list, as it uses the maintainer information from the input instead of looking up the maintainer of each listed package.</dd>
<dd>If no <i>Source:</i> line is given, the <i>Package:</i> name is used for output, which might be a binary package name.</dd></dl>
<dl> 
<dt><b>-z</b>, <b>--uncompress</b></dt> 
<dd>Try to uncompress the --dctrl input before parsing. Supported compression formats are gz, bzip2 or xz.</dd> 
<dt><b>-s</b>, <b>--sources</b> <i>Sources_file</i></dt> 
<dd>Read package information from the specified <i>Sources_file</i>s. This can be given multiple times. The files can be gz, bzip2 or xz compressed. If the filename does not end in <i>.gz</i>, <i>.bz2</i> or <i>.xz</i>, then the <b>-z</b> option must be used.</dd>
<dd>If no <i>Sources_file</i>s are specified, dd-list will ask apt-get for an appropriate set of sources (if <i>apt</i> is at version greater than 1.1.8), else any files matching <i>/var/lib/apt/lists/*_source_Sources</i> will be used.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--uploaders</b></dt> 
<dd>Also list developers who are named as uploaders of packages, not only the maintainers; this is the default behaviour, use --nouploaders to prevent it. Uploaders are indicated with &quot;(U)&quot; appended to the package name.</dd> 
<dt><b>-nou</b>, <b>--nouploaders</b></dt> 
<dd>Only list package Maintainers, do not list Uploaders.</dd> 
<dt><b>-b</b>, <b>--print-binary</b></dt> 
<dd>Use binary package names in the output instead of source package names (has no effect with <b>--dctrl</b> if the <i>Package:</i> line contains source package names).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version.</dd>
</dl> <h2>AUTHOR</h2>
<p>Lars Wirzenius &lt;liw@iki.fi&gt;</p>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
