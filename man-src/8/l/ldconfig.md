---
title: "ldconfig(8)"
name: "ldconfig"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ldconfig/"
description: "ldconfig – configure dynamic linker run-time bindings"
---

<p>ldconfig – configure dynamic linker run-time bindings</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>/sbin/ldconfig</code></td> <td>[<b>-nNvVX</b>] [<b>-C </b><i>cache</i>] [<b>-f </b><i>conf</i>] [<b>-r </b><i>root</i>] [<b>-t </b><i>tunconf</i>] <i>directory</i> ...</td> </tr>
</table><table> <tr> <td><code>/sbin/ldconfig</code></td> <td><b>-l</b> [<b>-v</b>] <i>library</i> ...</td> </tr>
</table><table> <tr> <td><code>/sbin/ldconfig</code></td> <td><b>-p</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>ldconfig</b> creates the necessary links and cache to the most recent shared libraries found in the directories specified on the command line, in the file <i>/etc/ld.so.conf</i>, and in the trusted directories, <i>/lib</i> and <i>/usr/lib</i>. On some 64-bit architectures such as x86-64, <i>/lib</i> and <i>/usr/lib</i> are the trusted directories for 32-bit libraries, while <i>/lib64</i> and <i>/usr/lib64</i> are used for 64-bit libraries.</p>
<p>The cache is used by the run-time linker, <i>ld.so</i> or <i>ld-linux.so</i>. <b>ldconfig</b> checks the header and filenames of the libraries it encounters when determining which versions should have their links updated. <b>ldconfig</b> should normally be run by the superuser as it may require write permission on some root owned directories and files.</p>
<p><b>ldconfig</b> will look only at files that are named <i>lib*.so*</i> (for regular shared objects) or <i>ld-*.so*</i> (for the dynamic loader itself). Other files will be ignored. Also, <b>ldconfig</b> expects a certain pattern to how the symbolic links are set up, like this example, where the middle file (<b>libfoo.so.1</b> here) is the SONAME for the library:</p>

<pre>libfoo.so -&gt; libfoo.so.1 -&gt; libfoo.so.1.12
</pre><p>Failure to follow this pattern may result in compatibility issues after an upgrade.</p>
<p>If the file <i>/etc/tunables.conf</i> exists, it contains tunables to be applied to all processes. These tunables are stored in the cache and applied to every process at its startup.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--format=</b><i>fmt</i></dt> 
 
<dt><b>-c </b><i>fmt</i></dt> 
<dd>(Since glibc 2.2) Use cache format <i>fmt</i>, which is one of <b>old</b>, <b>new</b>, or <b>compat</b>. Since glibc 2.32, the default is <b>new</b>. Before that, it was <b>compat</b>.</dd> 
<dt><b>-C </b><i>cache</i></dt> 
<dd>Use <i>cache</i> instead of <i>/etc/ld.so.cache</i>.</dd> 
<dt><b>-f </b><i>conf</i></dt> 
<dd>Use <i>conf</i> instead of <i>/etc/ld.so.conf</i>.</dd> 
<dt><b>--ignore-aux-cache</b></dt> 
 
<dt><b>-i</b></dt> 
<dd>(Since glibc 2.7) Ignore auxiliary cache file.</dd> 
<dt><b>-l</b></dt> 
<dd>(Since glibc 2.2) Interpret each operand as a library name and configure its links. Intended for use only by experts.</dd> 
<dt><b>-n</b></dt> 
<dd>Process only the directories specified on the command line; don't process the trusted directories, nor those specified in <i>/etc/ld.so.conf</i>. Implies <b>-N</b>.</dd> 
<dt><b>-N</b></dt> 
<dd>Don't rebuild the cache. Unless <b>-X</b> is also specified, links are still updated.</dd> 
<dt><b>--print-cache</b></dt> 
 
<dt><b>-p</b></dt> 
<dd>Print the lists of directories and candidate libraries stored in the current cache.</dd> 
<dt><b>-r </b><i>root</i></dt> 
<dd>Change to and use <i>root</i> as the root directory.</dd> 
<dt><b>-t </b><i>tunconf</i></dt> 
<dd>Use <i>tunconf</i> instead of <i>/etc/tunables.conf</i>.</dd> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Print current version number, the name of each directory as it is scanned, and any links that are created. Overrides quiet mode.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Print program version.</dd> 
<dt><b>-X</b></dt> 
<dd>Don't update links. Unless <b>-N</b> is also specified, the cache is still rebuilt.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/lib/ld.so</i></dt> 
<dd>is the run-time linker/loader.</dd> 
<dt><i>/etc/ld.so.conf</i></dt> 
<dd>See <b>ld.so.conf</b>(5).</dd> 
<dt><i>/etc/tunables.conf</i></dt> 
<dd>See <b>tunables.conf</b>(5).</dd> 
<dt><i>/etc/ld.so.cache</i></dt> 
<dd>contains an ordered list of libraries found in the directories specified in <i>/etc/ld.so.conf</i>, as well as those found in the trusted directories, and any tunables listed in <i>/etc/tunables.conf</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1), <b>ld.so</b>(8), <b>ld.so.conf</b>(5)</p>
