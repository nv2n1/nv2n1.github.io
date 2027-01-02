---
title: "libnet-config(1)"
name: "libnet-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnet-config/"
description: "libnet-config – Get information about a libnet installation"
---

<p>libnet-config – Get information about a libnet installation</p> <h2>SYNOPSIS</h2>
<pre><code>libnet-config [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>libnet-config</b> displays information about a previous libnet installation.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--cflags</dt> 
<dd>Set of compiler options (CFLAGS) to use when compiling files that use libnet.</dd> 
<dt>--libs</dt> 
<dd>Shows the complete set of libs and other linker options you will need in order to link your application with libnet.</dd> 
<dt>--defines</dt> 
<dd>Set of compiler defines used to compile libnet.</dd>
</dl> <h2>EXAMPLES</h2>
<p>What linker options do I need when I link with libnet?</p>
<p> <br/> libnet-config --libs</p>
<p>What compiler options do I need when I compile using libnet functions?</p>
<p> <br/> libnet-config --cflags</p> <h2>SEE ALSO</h2>
<p><b>libnet</b>(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Domenico Andreoli &lt;cavok@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
