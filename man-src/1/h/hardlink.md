---

title: "hardlink(1)"
name: "hardlink"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hardlink/"
description: "hardlink – link multiple copies of a file"
---

<p>hardlink – link multiple copies of a file</p> <h2>SYNOPSIS</h2>
<pre><code>hardlink [options] directory|file...</code></pre><h2>DESCRIPTION</h2>
<p><b>hardlink</b> is a tool that replaces copies of a file with either hardlinks or copy-on-write clones, thus saving space.</p>
<p><b>hardlink</b> first creates a binary tree of file sizes and then compares the content of files that have the same size. There are two basic content comparison methods. The <b>memcmp</b> method directly reads data blocks from files and compares them. The other method is based on checksums (like SHA256); in this case for each data block a checksum is calculated by the Linux kernel crypto API, and this checksum is stored in userspace and used for file comparisons.</p>
<p>For each file also an &quot;intro&quot; buffer (32 bytes) is cached. This buffer is used independently from the comparison method and requested cache-size and io-size. The &quot;intro&quot; buffer dramatically reduces operations with data content as files are very often different from the beginning.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--content</b></p>
<p>Consider only file content, not attributes, when determining whether two files are equal. Same as <b>-pot</b>.</p>
<p><b>-b</b>, <b>--io-size</b> <i>size</i></p>
<p>The size of the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) or <b><a href="/docs/linux/man/2-sendfile/">sendfile</a></b>(2) buffer used when comparing file contents. The <i>size</i> argument may be followed by the multiplicative suffixes KiB, MiB, etc. The &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;. The default is 8KiB for memcmp method and 1MiB for the other methods. The only memcmp method uses process memory for the buffer, other methods use zero-copy way and I/O operation is done in the kernel. The size may be altered on the fly to fit a number of cached content checksums.</p>
<p><b>-d</b>, <b>--respect-dir</b></p>
<p>Only try to link files with the same directory name. The top-level directory (as specified on the <b>hardlink</b> command line) is ignored. For example, <b>hardlink --respect-dir /foo /bar</b> will link <i>/foo/some/file</i> with <i>/bar/some/file</i>, but not <i>/bar/other/file</i>. If combined with <b>--respect-name</b>, then entire paths (except the top-level directory) are compared.</p>
<p><b>-f</b>, <b>--respect-name</b></p>
<p>Only try to link files with the same (base)name. It’s strongly recommended to use long options rather than <b>-f</b> which is interpreted in a different way by other <b>hardlink</b> implementations.</p>
<p><b>-F</b>, <b>--prioritize-trees</b></p>
<p>Keep files found in the earliest specified top-level directory if there are multiple identical files in different trees. For example, <b>hardlink foo/ bar/</b> will link files in bar/ to equal files in the foo/ directory.</p>
<p><b>-i</b>, <b>--include</b> <i>regex</i></p>
<p>A regular expression to include files. If the option <b>--exclude</b> has been given, this option re-includes files which would otherwise be excluded. If the option is used without <b>--exclude</b>, only files matched by the pattern are included.</p>
<p><b>-l</b>, <b>--list-duplicates</b></p>
<p>Don’t link anything, but list the absolute path of every duplicate file, one per line, preceded by a unique 16-byte discriminator and a tab.</p>
<p><b>-m</b>, <b>--maximize</b></p>
<p>Among equal files, keep the file with the highest link count.</p>
<p><b>-M</b>, <b>--minimize</b></p>
<p>Among equal files, keep the file with the lowest link count.</p>
<p><b>--mount</b></p>
<p>Do not traverse directories on different filesystems (remain within the same filesystem).</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>Do not act, just print what would happen.</p>
<p><b>-o</b>, <b>--ignore-owner</b></p>
<p>Link and compare files even if their owner information (user and group) differs. Results may be unpredictable.</p>
<p><b>-O</b>, <b>--keep-oldest</b></p>
<p>Among equal files, keep the oldest file (least recent modification time). By default, the newest file is kept. If <b>--maximize</b> or <b>--minimize</b> is specified, the link count has a higher precedence than the time of modification.</p>
<p><b>-p</b>, <b>--ignore-mode</b></p>
<p>Link and compare files even if their mode is different. Results may be slightly unpredictable.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet mode, don’t print anything.</p>
<p><b>-r</b>, <b>--cache-size</b> <i>size</i></p>
<p>The size of the cache for content checksums. All non-memcmp methods calculate checksum for each file content block (see <b>--io-size</b>), these checksums are cached for the next comparison. The size is important for large files or a large sets of files of the same size. The default is 10MiB.</p>
<p><b>--reflink</b>[<b>=</b><i>when</i>]</p>
<p>Create copy-on-write clones (aka reflinks) rather than hardlinks. The reflinked files share only on-disk data, but the file mode and owner can be different. It’s recommended to use this option together with the <b>--ignore-owner</b> and <b>--ignore-mode</b> options. This option implies <b>--skip-reflinks</b> to ignore already cloned files.</p><p>The optional argument <i>when</i> can be <b>never</b>, <b>always</b>, or <b>auto</b>. If the <i>when</i> argument is omitted, it defaults to <b>auto</b>, which means that <b>hardlink</b> checks the filesystem type and uses reflinks on BTRFS, XFS and ZFS only, and falls back to hardlinks when creating a reflink is impossible. The argument <b>always</b> disables filesystem-type detection and the fallback to hardlinks, which means that only reflinks are allowed.</p> <p><b>--skip-reflinks</b></p>
<p>Ignore already cloned files. This option may be used without <b>--reflink</b> when creating classic hardlinks.</p>
<p><b>-s</b>, <b>--minimum-size</b> <i>size</i></p>
<p>The minimum size to consider. By default this is 1, so empty files will not be linked. The <i>size</i> argument may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;).</p>
<p><b>-S</b>, <b>--maximum-size</b> <i>size</i></p>
<p>The maximum size to consider. By default this is 0 and 0 has the special meaning of unlimited. The <i>size</i> argument may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;).</p>
<p><b>-t</b>, <b>--ignore-time</b></p>
<p>Link and compare files even if their time of modification is different. This is usually a good choice.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose output, explain to the user what is being done. If specified once, every hardlinked file is displayed. If specified twice, it also shows every comparison.</p>
<p><b>-x</b>, <b>--exclude</b> <i>regex</i></p>
<p>A regular expression that excludes files from being compared and linked. This option can be used multiple times.</p>
<p><b>--exclude-subtree</b> <i>regex</i></p>
<p>A regular expression that excludes entire directories from being compared and linked. This option can also be used multiple times.</p>
<p><b>-X</b>, <b>--respect-xattrs</b></p>
<p>Only try to link files with the same extended attributes.</p>
<p><b>-y</b>, <b>--method</b> <i>name</i></p>
<p>Set the file content comparison method. The currently supported methods are <b>sha256</b>, <b>sha1</b>, <b>crc32c</b>, and <b>memcmp</b>. The default is <b>sha256</b>, or <b>memcmp</b> if the Linux Crypto API is not available. The methods based on checksums are implemented in a zero-copy way, which means that file contents are not copied to userspace and all calculation is done in the kernel.</p>
<p><b>-z</b>, <b>--zero</b></p>
<p>Separate lines with a NUL byte instead of a newline (for <b>-l</b>).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ARGUMENTS</h2>
<p><b>hardlink</b> takes one or more directories which will be searched for files to be linked.</p> <h2>ENVIRONMENT</h2>
<p><b>ULFILEEQ_DEBUG</b>=all</p>
<p>Enables debug output for file comparisons.</p> <h2>BUGS</h2>
<p>The original <b>hardlink</b> implementation uses the option <b>-f</b> to force hardlinks creation between filesystem. This very rarely usable feature is no more supported by the current <b>hardlink</b>.</p>
<p><b>hardlink</b> assumes that the trees it operates on do not change during operation. If a tree does change, the result is undefined and potentially dangerous. For example, if a regular file is replaced by a device, <b>hardlink</b> may start reading from the device. If a component of a path is replaced by a symbolic link or file permissions change, security may be compromised. Do not run <b>hardlink</b> on a changing tree or on a tree controlled by another user.</p> <h2>AUTHOR</h2>
<p>There are multiple <b>hardlink</b> implementations. The very first implementation is from Jakub Jelinek for Fedora distribution, this implementation has been used in util-linux between versions v2.34 to v2.36. The current implementations is based on Debian version from Julian Andres Klode.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>hardlink</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
