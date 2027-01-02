---
title: "extract_compressed_fs(1)"
name: "extract_compressed_fs"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extract_compressed_fs/"
description: "create_compressed_fs, extract_compressed_fs – convert and extract a filesystem to/from a cloop volume"
---

<p>create_compressed_fs, extract_compressed_fs – convert and extract a filesystem to/from a cloop volume</p> <h2>SYNOPSIS</h2>
<p>create_compressed_fs [ OPTIONS ] image outfile</p><p>extract_compressed_fs filename</p><h2>DESCRIPTION</h2>
<p><b>create_compressed_fs</b> compresses a filesystem image to a compressed image suitable for mounting with the cloop driver.</p>
<p><b>extract_compressed_fs</b> uncompresses a filesystem image created by create_compressed_fs.</p> <h2>OPTIONS</h2>
<p>Run the <b>create_compressed_fs</b> command with &quot;-h&quot; to get a list of available options and description of data storages modes and advanced usage (eg. with a network cluster). Blocksize must be a multiple of 512 bytes.</p>
<p>There is an alternative set of options which is supported for compatibility with the original version of create_compressed_fs. When it's called with a pure number as output, it assumes the old syntax and maps the default options to memory mode and the block size to the number. -b for best mode is recognized as well.</p> <h2>EXAMPLES</h2>
<p>create_compressed_fs image.ext2 image.ext2.cloop</p>
<p>extract_compressed_fs image.ext2.cloop | cmp image.ext2 -</p>
<p>mkcmd=&quot;genisoimage -joliet-long -D -r data&quot;</p>
<p>$mkcmd | create_compressed_fs -s $($mkcmd --print-size)i - file.cloop</p>
<p>create_compressed_fs image.iso -S image.cloop.a0 - | split -b 1024m - image.cloop.</p>
<p>cat image.cloop.* | cdrskin -</p> <h2>NOTES</h2>
<p>For optimal performance, create_compressed_fs should be used with real input and output files.</p>
<p>Operation with STDIN or STDOUT is complicated. create_compressed_fs cannot operate as a simple pipe filter because it needs to know some things in advance: a) the data length, b) the block lengths calculated during the compression. This meta data needs to be stored in the header AFTER the compression is trough, therefore it is not possible to push all generated data to STDOUT on-the-fly.</p>
<p>And so compromises need to be made. The simpliest method (used by the ancient create_compressed_fs) is a big temporary memory buffer (option <b>-m</b>) to keep compressed data in RAM. However, the overall system performance suffers from such usage and this may drive other applications into OOM conditions.</p>
<p>The next alternative to this is storing the temprorary data in an extra file aside (the <b>-f</b> option). This improves the overall system performance but create_compressed_fs operation is slower because it needs to copy data back when it's finished. Plus, double disk space for the output is required. If disk space is limited, the <b>-r</b> option could be used (reusing output file for temporary data), however the speed of the copy-back step may decrease significantly.</p>
<p>There are strategies to avoid the temporary data storage completely. First, only files should be used. If that is not possible, then the output should be a (seekable) file and the input data length should be known (either specified with the <b>-s</b> option or detected from the input file size).</p>
<p>Second, it is possible to store the header of the cloop volume in a separate file. After the work, header can be merged together with the compressed data with the cat command. The output data can be written to stdout. Since the header is stored too late, this method is not very usefull for immediate data transfer. However, it allows to do some tricks like piping to the split utility (to store DVD images in smaller files on VFAT) or piping data trough ssh if the local system has no disk space (and copying the header separately).</p> <h2>MOUNTING</h2>
<p>You can pass an option to the cloop module on loading, or use losetup or losetup functionality of the mount command. Examples:</p>
<p>insmod cloop.o file=/path/to/compressed/image</p>
<p>losetup /dev/cloop1 /path/to/compressed/image</p>
<p>mount -o ro -t whatever /dev/cloop /mnt/compressed</p>
<p>mount cl /mnt/misc -oloop=/dev/cloop0</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/cloop-utils/*</b>, <b>/usr/share/doc/cloop-src/*</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Eduard Bloch &lt;blade@debian.org&gt; for the Debian GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU GPLv2.</p>
