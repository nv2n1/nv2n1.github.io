---

title: "aptitude-create-state-bundle(1)"
name: "aptitude-create-state-bundle"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aptitude-create-state-bundle/"
description: "aptitude-create-state-bundle – bundle the current aptitude state"
---

<p>aptitude-create-state-bundle – bundle the current aptitude state</p> <h2>SYNOPSIS</h2>
<pre><code>aptitude-create-state-bundle [&lt;options&gt;...] &lt;output-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Note</b>
</p><p>This command is mostly for internal use and bug reporting in exceptional cases, it is not intended for end-users under normal circumstances.</p>
 <p><b>aptitude-create-state-bundle</b> produces a compressed archive storing the files that are required to replicate the current package archive state. The following files and directories are included in the bundle:</p>

<p>•<b>$HOME</b>/.aptitude</p>

<p>•/var/lib/aptitude</p>

<p>•/var/lib/apt</p>

<p>•/var/cache/apt/*.bin</p>

<p>•/etc/apt</p>

<p>•/var/lib/dpkg/status</p>
<p>The output of this program can be used as an argument to <b><a href="/docs/linux/man/1-aptitude-run-state-bundle/">aptitude-run-state-bundle</a></b>(1).</p> <h2>OPTIONS</h2>
<p><b>--force-bzip2</b></p>
<p>Override the autodetection of which compression algorithm to use. By default, <b>aptitude-create-state-bundle</b> uses <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) if it is available, and <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) otherwise. Passing this option forces the use of <b>bzip2</b> even if it doesn't appear to be available.</p>
<p><b>--force-gzip</b></p>
<p>Override the autodetection of which compression algorithm to use. By default, <b>aptitude-create-state-bundle</b> uses <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) if it is available, and <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) otherwise. Passing this option forces the use of <b>gzip</b> even if <b>bzip2</b> is available.</p>
<p><b>--help</b></p>
<p>Print a brief usage message, then exit.</p>
<p><b>--print-inputs</b></p>
<p>Instead of creating a bundle, display a list of the files and directories that the program would include if it generated a bundle.</p> <h2>FILE FORMAT</h2>
<p>The bundle file is simply a <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) file compressed with <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) or <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), with each of the input directory trees rooted at “.”.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aptitude-run-state-bundle/">aptitude-run-state-bundle</a></b>(1), <b>aptitude</b>(8), <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8)</p> <h2>AUTHORS</h2>
<p><b>Daniel Burrows</b> &lt;dburrows@debian.org&gt;</p>
<p>Main author of the document.</p>
<p><b>Manuel A. Fernandez Montecelo</b> &lt;mafm@debian.org&gt;</p>
<p>Main maintainer after Daniel Burrows, documentation about new features, corrections and formatting.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Daniel Burrows.</p>
<p>This manual page is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This manual page is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
