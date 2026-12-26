---

title: "dh_dwz(1)"
name: "dh_dwz"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_dwz/"
description: "dh_dwz – optimize DWARF debug information in ELF binaries via dwz"
---

<p>dh_dwz – optimize DWARF debug information in ELF binaries via dwz</p> <h2>SYNOPSIS</h2>
<pre><code>dh_dwz [debhelper options] [-Xitem] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_dwz</b> is a debhelper program that will optimize the (uncompressed) size of the DWARF debug information in ELF binaries. It does so by running <b><a href="/docs/linux/man/1-dwz/">dwz</a></b>(1) on all the ELF binaries in the package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dwz-multifile</b>, <b>--no-dwz-multifile</b></dt> 
<dd>Whether <b><a href="/docs/linux/man/1-dwz/">dwz</a></b>(1) should generate a <i>multifile</i> from the ELF binaries in the same package. When enabled, if a package ships at least 2 ELF binaries, <b>dh_dwz</b> will instruct <b><a href="/docs/linux/man/1-dwz/">dwz</a></b>(1) to generate a multifile for the package. <p>By default, <b>dh_dwz</b> will attempt to create a multifile but will continue without if <b><a href="/docs/linux/man/1-dwz/">dwz</a></b>(1) does not create one (but succeeds anyway). This commonly happens when the debug files do not contain debug symbols (e.g. a missing -g to the compiler) or when the debug symbols are compressed (see Debian bug #931891). If <b>--dwz-multifile</b> is passed, then <b>dh_dwz</b> will abort with an error if <b><a href="/docs/linux/man/1-dwz/">dwz</a></b>(1) does not create a multifile.</p> <p>Note this options may not work if a package contains more ELF binaries than can fit on a single command line. If this becomes a problem, please pass <b>--no-dwz-multifile</b> to work around the issue.</p> <p>The generated multifile will be compressed with <b>objcopy</b> <b>--compress-debug-sections</b>.</p> <p>Note for <b>udeb</b> packages: <b>dh_dwz</b> will never generate multifiles for <b>udeb</b> packages. It will still use <b>dwz</b> to reduce the file size of debug files if it finds any.</p> </dd> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being stripped. You may use this option multiple times to build up a list of things to exclude.</dd> 
<dt><b>--</b> <i>params</i></dt> 
<dd>Pass <i>params</i> to <b><a href="/docs/linux/man/1-dwz/">dwz</a></b>(1) when it processes ELF binaries. This is mostly useful for setting memory related parameters (e.g. -l and -L).</dd>
</dl> <h2>NOTES</h2>
<p>If the <b>DEB_BUILD_OPTIONS</b> environment variable contains <b>nostrip</b>, nothing will be stripped, in accordance with Debian policy (section 10.1 &quot;Binaries&quot;).</p>
<p>While this tool technically does not remove debug information from binaries, it is still skipped when the <b>DEB_BUILD_OPTIONS</b> environment variable contains <b>nostrip</b>. This is because <b>nostrip</b> is often used to optimize build times (e.g. for &quot;build and test&quot;-cycles) rather than optimizing for size.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
