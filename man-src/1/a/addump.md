---
title: "addump(1)"
name: "addump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-addump/"
description: "addump – Dump AppleSingle/AppleDouble format data"
---

<p>addump - Dump AppleSingle/AppleDouble format data</p> <h2>Synopsis</h2>
<p>addump [-a] [FILE | DIR]</p><p>addump [-e] [FILE | DIR]</p><p>addump [-f] [FILE]</p><p>addump [-d] [FILE]</p><p>addump [-h | -help | --help]</p><p>addump [-v | -version | --version]</p><h2>Description</h2>
<p><b>addump</b> dumps AppleSingle/AppleDouble format data.</p>
<p>It can dump various AppleSingle/AppleDouble data created by mailers, archivers, Mac OS X, Netatalk and so on.</p>
<p>With no <i>FILE</i> | <i>DIR</i>, or when <i>FILE</i> | <i>DIR</i> is ‘-’, read standard input.</p> <h2>Options</h2>
<p><b>-a</b> <i>FILE</i> | <i>DIR</i></p> <p>This is the default. Dump AppleSingle/AppleDouble data for <i>FILE</i> or <i>DIR</i> automatically. If <i>FILE</i> is not in AppleSingle/AppleDouble format, look for extended attributes, <i>.AppleDouble/FILE</i> and <i>._FILE</i>. If <i>DIR</i>, look for extended attributes, <i>DIR/.AppleDouble/.Parent</i> and <i>._DIR</i>.</p> <p><b>-e</b> <i>FILE</i> | <i>DIR</i></p> <p>Dump extended attributes of <i>FILE</i> or <i>DIR</i>.</p> <p><b>-f</b> <i>FILE</i></p> <p>Dump <i>FILE</i>. Assume FinderInfo to be FileInfo.</p> <p><b>-d</b> <i>FILE</i></p> <p>Dump <i>FILE</i>. Assume FinderInfo to be DirInfo.</p> <p><b>-h</b>, <b>-help</b>, <b>--help</b></p> <p>Display the help and exit</p> <p><b>-v</b>, <b>-version</b>, <b>--version</b></p> <p>Show version and exit</p> <h2>Note</h2>
<p>There is no way to detect whether FinderInfo is FileInfo or DirInfo. By default, addump examines whether the file, directory or parent directory is .AppleDouble, filename is ._*, filename is .Parent, and so on.</p>
<p>When setting option <b>-e</b>, <b>-f</b> or <b>-d</b>, assume FinderInfo and don’t look for other data.</p> <h2>See Also</h2>
<p>nad(1), <a href="/docs/linux/man/1-getfattr/">getfattr</a>(1), <a href="/docs/linux/man/1-attr/">attr</a>(1), runat(1), getextattr(8), lsextattr(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
