---
title: "tar2sqfs(1)"
name: "tar2sqfs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tar2sqfs/"
description: "tar2sqfs – create a SquashFS image from a tar archive"
---

<p>tar2sqfs – create a SquashFS image from a tar archive</p> <h2>SYNOPSIS</h2>
<pre><code>tar2sqfs [OPTIONS...] &lt;sqfsfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Quickly and painlessly turn a tar ball into a SquashFS filesystem image.</p>
<p>By default, the program reads the archive from standard input. Compressed archives are supported.</p>
<p>Possible options:</p>
<dl> 
<dt><b>--root-becomes</b>, <b>-r</b> &lt;dir&gt;</dt> 
<dd>If set, only pack entries that are underneath the specified directory. The prefix is stripped and the meta data for the directory itself is copied to the root inode (i.e. the ownership, permissions, extended attributes, modification time). <p>If this option is not set, tar2sqfs implicitly treats <b>./</b> or absolute paths this way, i.e. if the archive contains an entry for <b>./</b>, it becomes the root node and the prefix is stripped from all paths (and similar for absolute paths and <b>/</b>).</p> </dd> 
<dt><b>--no-symlink-retarget</b>, <b>-S</b></dt> 
<dd>If --root-becomes is used, link targets are adjusted if they are prefixed by the root path. By default, this is also done on symbolic links, that have a target that is prefixed by the root path and they are converted to aboluste paths with the prefix removed. However, because symlinks can point across mount points, this may actually be intended for some use cases. <p>This flag allows changing the default behaviour, so only hard links are retargeted.</p> </dd> 
<dt><b>--exclude</b>, <b>-E</b> &lt;pattern&gt;</dt> 
<dd>Test paths against a given shell-style globbing pattern and exclude all matches, e.g. <b>--exclude boot/*</b> keeps the <b>boot</b> directory in the final SquashFS archive, but drops all of its contents.</dd> 
<dt><b>--compressor</b>, <b>-c</b> &lt;name&gt;</dt> 
<dd>Select the compressor to use. Run <b>tar2sqfs --help</b> to get a list of all available compressors and the default selection.</dd> 
<dt><b>--comp-extra</b>, <b>-X</b> &lt;options&gt;</dt> 
<dd>A comma separated list of extra options for the selected compressor. Specify <b>help</b> to get a list of available options.</dd> 
<dt><b>--num-jobs</b>, <b>-j</b> &lt;count&gt;</dt> 
<dd>If libsquashfs was compiled with a thread pool based, parallel data compressor, this option can be used to set the number of compressor threads. If not set, the default is the number of available CPU cores.</dd> 
<dt><b>--queue-backlog</b>, <b>-Q</b> &lt;count&gt;</dt> 
<dd>Maximum number of data blocks in the thread worker queue before the packer starts waiting for the block processors to catch up. Higher values result in higher memory consumption. Defaults to 10 times the number of workers.</dd> 
<dt><b>--block-size</b>, <b>-b</b> &lt;size&gt;</dt> 
<dd>Block size to use for SquashFS image. Defaults to 131072.</dd> 
<dt><b>--dev-block-size</b>, <b>-B</b> &lt;size&gt;</dt> 
<dd>Device block size to padd the image to. Defaults to 4096.</dd> 
<dt><b>--defaults</b>, <b>-d</b> &lt;options&gt;</dt> 
<dd>A comma separated list of default values for implicitly created directories. The following values can be set: <table border="1" style="border-style: solid;"> <tr> <td><b>Option</b></td> <td><b>Default</b></td> </tr> <tr> <td>uid=&lt;value&gt;</td> <td>0</td> </tr> <tr> <td>gid=&lt;value&gt;</td> <td>0</td> </tr> <tr> <td>mode=&lt;value&gt;</td> <td>0755</td> </tr> <tr> <td>mtime=&lt;value&gt;</td> <td><b>$SOURCE_DATE_EPOCH</b> if set, 0 otherwise</td> </tr> </table> </dd> 
<dt><b>--no-keep-time</b>, <b>-k</b></dt> 
<dd>Replace the time stamps from the tar archive with default time stamps for all entries. <p>The default behavior is to preserve the time stamps from the archive to the extent possible (SquashFS has second resolution and 32 bit time stamps; tar can use extensions to specify much larger timestamps with arbitrary precision). The root inode (unless <b>--root-becomes</b> is used) and the modification time on the SquashFS image itself will still be set to defaults.</p> </dd> 
<dt><b>--no-xattr</b>, <b>-x</b></dt> 
<dd>Do not copy extended attributes from archive. Default behaviour is to copy all extended attributes and skip the ones that cannot be encoded in SquashFS.</dd> 
<dt><b>--no-skip</b>, <b>-s</b></dt> 
<dd>Abort if a tar record cannot be read instead of skipping it.</dd> 
<dt><b>--exportable</b>, <b>-e</b></dt> 
<dd>Generate an export table for NFS support.</dd> 
<dt><b>--no-tail-packing</b>, <b>-T</b></dt> 
<dd>Do not perform tail end packing on files that are larger than the specified block size.</dd> 
<dt><b>--no-pad</b></dt> 
<dd>Do not pad the resulting image to device block size. May result in an image that cannot be loop mounted.</dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Overwrite the output file if it exists.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Do not print out progress reports.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print help text and exit.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Currently the program can process v7 format, pre-POSIX ustar, POSIX tar and GNU tar archives. PAX extension headers are also supported. Global PAX headers are ignored.</p>
<p>The support for GNU tar is limited to a commonly used subset (i.e. some legacy extensions that GNU tar itself no longer generates are not supported; neither are multi volume archives).</p>
<p>The input tar file can either be uncompressed, or stream compressed using <b>gzip</b>, <b>xz</b>, <b>zstd</b> or <b>bzip2</b>. The program transparently auto-detects and unpacks any stream compressed archive. The exact list of supported compressors depends on the compile configuration.</p>
<p>Extended attributes are supported through the <b>SCHILY.xattr</b> extension (favoured by GNU tar and star) or through the <b>LIBARCHIVE.xattr</b> extension.</p>
<p>If any unsupported section or extended attribute key is encountered in an archive, a warning message is written to stderr. If the <b>--no-skip</b> option is set, processing aborts. By default, unknown sections and unsupported extended attributes are simply skipped after issuing a warning.</p> <h2>ENVIRONMENT</h2>
<p>If the command line switch <b>--defaults</b> is not used or no default mtime is specified, the value of the environment variable <b>SOURCE_DATE_EPOCH</b> is used for all file and filesystem timestamps.</p>
<p>If <b>SOURCE_DATE_EPOCH</b> is not set, not a parsable number or it is out of range, the timestamps default to 0.</p>
<p>Environment variables are only used if no explicit command line switches are set. Explicit command line switches are always preferred over the environment variables.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Turn an uncompressed tar archive into a SquashFS image:</dt> 

<dd>tar2sqfs rootfs.sqfs &lt; rootfs.tar.gz</dd></dl> <h2>SEE ALSO</h2>
<p>gensquashfs(1), rdsquashfs(1), sqfs2tar(1)</p> <h2>AUTHOR</h2>
<p>Written by David Oberhollenzer.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 David Oberhollenzer License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
