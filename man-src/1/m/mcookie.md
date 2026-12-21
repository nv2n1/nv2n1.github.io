---

title: "mcookie(1)"
name: "mcookie"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcookie/"
description: "mcookie – generate magic cookies for xauth"
---

<p>mcookie – generate magic cookies for xauth</p> <h2>SYNOPSIS</h2>
<pre><code>mcookie [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mcookie</b> generates a 128-bit random hexadecimal number for use with the X authority system. Typical usage:</p> <p><b>xauth add :0 . </b>mcookie<b></b> <br/>
</p> <p>The &quot;random&quot; number generated is actually the MD5 message digest of random information coming from one of the sources <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2) system call, <i>/dev/urandom</i>, <i>/dev/random</i>, or the <i>libc pseudo-random functions</i>, in this preference order. See also the option <b>--file</b>.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--file</b> <i>file</i></p>
<p>Use this <i>file</i> as an additional source of randomness (for example <i>/dev/urandom</i>). When <i>file</i> is '-', characters are read from standard input.</p>
<p><b>-m</b>, <b>--max-size</b> <i>number</i></p>
<p>Read from <i>file</i> only this <i>number</i> of bytes. This option is meant to be used when reading additional randomness from a file or device.</p><p>The <i>number</i> argument may be followed by the multiplicative suffixes KiB=1024, MiB=1024*1024, and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB=1000, MB=1000*1000, and so on for GB, TB, PB, EB, ZB and YB.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Inform where randomness originated, with amount of entropy read from each source.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FILES</h2>
<p><i>/dev/urandom</i></p>
<p><i>/dev/random</i></p> <h2>BUGS</h2>
<p>It is assumed that none of the randomness sources will block.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1), <b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1), <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>mcookie</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
