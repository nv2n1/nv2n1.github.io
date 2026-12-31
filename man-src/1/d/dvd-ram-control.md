---

title: "dvd-ram-control(1)"
name: "dvd-ram-control"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvd-ram-control/"
description: "dev-ram-control – checks features of DVD-RAM discs"
---

<p>dev-ram-control – checks features of DVD-RAM discs</p>
 <h2>SYNOPSIS</h2>
<pre><code>dvd-ram-control [-arre] [-awre] [-rdonly|-rdwr] /dev/dvd</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dvd-ram-control</b> command allows the user to check/set features of DVD-RAM discs. One such information is the Persistent Write Protection, controlling if the disc can be in read-only mode or if both reads and writes are enabled. It also allows the user to check and or set if Automatic Write Relocation Enable (AWRE) as well as Automatic Read Relocation Enable (ARRE) are enabled or not for a given media.</p>
 <h2>SEE ALSO</h2>
<p>Most up-to-date information on dvd+rw-tools is available at http://fy.chalmers.se/~appro/linux/DVD+RW/.</p>
<p>The manpage for <b><a href="/docs/linux/man/1-growisofs/">growisofs</a></b>(1), <b>dvd+rw-format</b>(1), <b>dvd+rw-booktype</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>dvd+rw-mediainfo</b> was written by Andy Polyakov &lt;appro@fy.chalmers.se&gt;. This manual page was written by Rogério Brito &lt;rbrito@ime.usp.br&gt; for the Debian project, but it may be used by others.</p>
