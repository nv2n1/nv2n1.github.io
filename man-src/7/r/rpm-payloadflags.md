---
title: "rpm-payloadflags(7)"
name: "rpm-payloadflags"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-payloadflags/"
description: "rpm-payloadflags – RPM payload flags"
---

<p><b>rpm-payloadflags</b> - RPM payload flags</p> <h2>SYNOPSIS</h2>
<pre><code>w[FLAGS].TYPE</code></pre><h2>DESCRIPTION</h2>
<p>The payload flags determine how the payload of an RPM package is compressed when the package is built. The flags are stored in the <b>Payloadcompressor</b> and <b>Payloadflags</b> tags of the package header, which are used to determine how to uncompress the payload contents during installation.</p>
<p>The peculiar syntax is directly inherited from librpm's <b>Fopen()</b> IO API, where <b>w</b> means opening a file for writing.</p>
<p>The following compression types are supported, but availability may vary depending on how RPM was compiled.</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><i>TYPE</i></td> <td>Description</td> </tr> <tr> <td style="text-align: center;"><b>ufdio</b></td> <td>uncompressed</td> </tr> <tr> <td style="text-align: center;"><b>gzdio</b></td> <td>gzip (aka zlib)</td> </tr> <tr> <td style="text-align: center;"><b>bzdio</b></td> <td>bzip2</td> </tr> <tr> <td style="text-align: center;"><b>xzdio</b></td> <td>xz</td> </tr> <tr> <td style="text-align: center;"><b>lzdio</b></td> <td>legacy lzma</td> </tr> <tr> <td style="text-align: center;"><b>zstdio</b></td> <td>zstd</td> </tr>
</table>
<p>The compression <i>FLAGS</i> must be listed in the following order and can be any of:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><i>FLAGS</i></td> <td>Description</td> <td style="text-align: center;">Types</td> </tr> <tr> <td style="text-align: center;">&lt;0-9&gt;</td> <td>compression level</td> <td style="text-align: center;">all (<b>ufdio</b> ignores)</td> </tr> <tr> <td style="text-align: center;">T[0-N]</td> <td>number of threads (no number or 0 = autodetect)</td> <td style="text-align: center;"><b>xzdio</b>, <b>zstdio</b></td> </tr> <tr> <td style="text-align: center;">L&lt;0-9&gt;</td> <td>window size(see <b>--long</b> in <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1))</td> <td style="text-align: center;"><b>zstdio</b></td> </tr>
</table>
<p>If a flag is omitted, the compressor's default value will be used.</p>
<p>A higher compression level generally means better compression ratio at the cost of increased resource use and compression times.</p>
<p><b>T</b> is equivalent to <b>T0</b> and causes the number of threads to be automatically detected. Note that while using threads can speed up compression considerably, it typically causes the compression ratio to go down, and make the output less predictable.</p> <h2>EXAMPLES</h2>
<table border="1" style="border-style: solid;"> <tr> <td>Mode</td> <td>Description</td> </tr> <tr> <td><b>w9.gzdio</b></td> <td>gzip level 9, default for package payload</td> </tr> <tr> <td><b>w9.bzdio</b></td> <td>bzip2 level 9, bzip2's default</td> </tr> <tr> <td><b>w.xzdio</b></td> <td>xz default level</td> </tr> <tr> <td><b>w7T16.xzdio</b></td> <td>xz level 7 using 16 threads</td> </tr> <tr> <td><b>w7T0.xzdio</b></td> <td>xz level 7, autodetect no. of threads</td> </tr> <tr> <td><b>w6.lzdio</b></td> <td>lzma (legacy) level 6, lzma's default</td> </tr> <tr> <td><b>w19T8.zstdio</b></td> <td>zstd level 19 using 8 threads</td> </tr> <tr> <td><b>w7T.zstdio</b></td> <td>zstd level 7, autodetect no. of threads</td> </tr> <tr> <td><b>w.ufdio</b></td> <td>uncompressed</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>rpmbuild-config</b>(5), <b>rpm-config</b>(5)</p>
<p><b>http://www.rpm.org/</b></p>
