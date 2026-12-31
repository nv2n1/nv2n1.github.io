---
title: "amarchiver(8)"
name: "amarchiver"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amarchiver/"
description: "amarchiver – Create, extract or list amanda archive"
---

<p>amarchiver – Create, extract or list amanda archive</p> <h2>SYNOPSIS</h2>
<pre><code>amarchiver --version|--create|--extract|--list [--verbose] [--file file] [filename]...</code></pre><h2>DESCRIPTION</h2>
<p><b>Amarchiver</b> manipulates amanda archive file. On creation, amarchiver doesn't recurse into directories. If a filename specifies a directory, it will be ignored. If it specifies a character device, amarchiver reads the device and archives the data. If a filename specifies a named pipe, amarchiver reads the named pipe and archives the data.</p>
<p>Note that this tool is more limited than the Amanda archive library, and may not be appropriate for some archive files -- particularly those which use non-strings in their filenames.</p> <h2>OPTIONS</h2>
<p><b>--version</b></p>
<p>print the amarchiver version</p>
<p><b>--create</b></p>
<p>Create an amanda archive. Only the supplied filenames are included. With one <b>--verbose</b>, lists the filenames. With two, lists the filenames and sizes.</p>
<p><b>--list</b></p>
<p>List the filenames in an amanda archive. No additional filenames are allowed on the command line.</p>
<p><b>--extract</b></p>
<p>Extract an amanda archive. If filenames are supplied, only those files are extracted. Files are created in the current directory, suffixed with a dot ('.') and the attribute ID.</p>
<p><b>--verbose</b></p>
<p>Give more information.</p>
<p><b>--file</b> file</p>
<p>Create, list or extract from the given file instead of stdin/stdout.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-archive-format/">amanda-archive-format</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
