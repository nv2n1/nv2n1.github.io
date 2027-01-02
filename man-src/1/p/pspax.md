---
title: "pspax(1)"
name: "pspax"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pspax/"
description: "pspax – list ELF/PaX information about running processes"
---

<p>pspax – list ELF/PaX information about running processes</p> <h2>SYNOPSIS</h2>
<pre><code>pspax [options] ELFs</code></pre><h2>DESCRIPTION</h2>
<p><b>pspax</b> is a user-space utility that scans the proc directory and list ELF types, as well as their respective PaX flags and filenames and attributes. Depending on build options, it may additionally display the process running set of capabilities.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>Show all processes</p>
<p><b>-e</b>, <b>--header</b></p>
<p>Print GNU_STACK/PT_LOAD markings</p>
<p><b>-i</b>, <b>--ipaddr</b></p>
<p>Print ipaddr info if supported</p>
<p><b>-p</b>, <b>--pid</b> <i>PID</i></p>
<p>Only process specified process id</p>
<p><b>-u</b>, <b>--user</b> <i>UID</i></p>
<p>Process user/uid #</p>
<p><b>-g</b>, <b>--group</b> <i>GID</i></p>
<p>Process group/gid #</p>
<p><b>-n</b>, <b>--nx</b></p>
<p>Only display w^x processes</p>
<p><b>-w</b>, <b>--wx</b></p>
<p>Only display w|x processes</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose (can be used more than once)</p>
<p><b>-B</b>, <b>--nobanner</b></p>
<p>Don't display the header</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show condensed usage and exit</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and exit</p> <h2>HOMEPAGE</h2>
<p><b>https://wiki.gentoo.org/wiki/Hardened/PaX_Utilities</b></p> <h2>REPORTING BUGS</h2>
<p>Please include as much information as possible (using any available debugging options) and send bug reports to the maintainers (see the <b>AUTHORS</b> section). Please use the Gentoo bugzilla at <b>https://bugs.gentoo.org/</b> if possible.</p> <h2>SEE ALSO</h2>
<p><b>chpax</b>(1), <b>dumpelf</b>(1), <b>paxctl</b>(1), <b>pspax</b>(1), <b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1), <b>scanelf</b>(1), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p> <h2>AUTHORS</h2>
<p><b>Ned Ludd</b> &lt;solar@gentoo.org&gt;</p>
<p>Maintainer</p>
<p><b>Mike Frysinger</b> &lt;vapier@gentoo.org&gt;</p>
<p>Maintainer</p>
<p><b>Fabian Groffen</b> &lt;grobian@gentoo.org&gt;</p>
<p>Mach-O Maintainer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>https://wiki.gentoo.org/wiki/Hardened/PaX_Utilities</dd> 
<dt> 2.</dt> 
<dd>https://bugs.gentoo.org/</dd>
</dl>
