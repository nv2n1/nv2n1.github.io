---
title: "gfcksum(1)"
name: "gfcksum"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfcksum/"
description: "gfcksum – print checksum"
---

<p>gfcksum – print checksum</p> <h2>SYNOPSIS</h2>
<p>gfcksum [-rl] [-T | -t] path...</p><p>gfcksum -c [-rlv] [-h host] path...</p><h2>DESCRIPTION</h2>
<p><b>gfcksum</b> prints checksum of specified files. When -r option is specified, it prints checksum of subentries in the specified directories recursively.</p>
<p>When -t option is specified, only checksum type which is currently set to the file is printed. When -T option is specified, which checksum type will be calculated is printed.</p>
<p>When the -c option is specified, it calculates the checksum of the specified files, and compares it with the checksum stored in the metadata. The -h option specifies the location of the file replica to be calculated. With the -v option, the verbose information including modification time of the file replica is displayed.</p>
<p>If the -l option is present, <b>gfcksum</b> displays a path for each file. By default, gfcksum shows its basename only.</p> <h2>OPTIONS</h2>
<p><b>-r</b></p>
<p>Displays subdirectories recursively.</p>
<p><b>-c</b></p>
<p>Calculates the checksum of the specified files, and compares it with the checksum stored in the metadata.</p>
<p><b>-h</b> <i>host</i></p>
<p>Specifies the location of the file replica, when the -c option is specified.</p>
<p><b>-v</b></p>
<p>Displays the verbose information including modification time of the file replica, when the -c option is specified.</p>
<p><b>-l</b></p>
<p>Displays a path for each file. By default, gfcksum shows its basename only.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p>
