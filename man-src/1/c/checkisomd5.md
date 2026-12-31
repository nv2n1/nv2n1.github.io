---

title: "checkisomd5(1)"
name: "checkisomd5"
section: "1"
letter: "c"
url: "/docs/linux/man/1-checkisomd5/"
description: "checkisomd5 – check an MD5 checksum implanted by implantisomd5"
---

<p>checkisomd5 – check an MD5 checksum implanted by <b>implantisomd5</b></p> <h2>SYNOPSIS</h2>
<pre><code>checkisomd5 [--md5sumonly] [--verbose] [--gauge] [isofilename | blockdevice ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>checkisomd5</b> command. <b>checkisomd5</b> is a program that checks an embedded MD5 checksum in a ISO9660 image (.iso), or block device. The checksum is embedded by the corresponding <b>implantisomd5</b> command.</p>
<p>The check can be aborted by pressing Esc key.</p> <h2>EXIT STATUS</h2>
<p>Program returns exit status 0 if the checksum is correct, 1 if the checksum is incorrect or non-existent, or 2 if the check was aborted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--md5sumonly</b></dt> 
<dd>Do not check the target. Instead, output human-readable information about the target's checksums.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display human-readable progress as the target is checked. Without this option, nothing is outputted except errors.</dd> 
<dt><b>--gauge</b></dt> 
<dd>Display a series of numbers from 0 to 100, corresponding to check progress. This output can be piped to <b>dialog --gauge</b> for a user-friendly progress bar.</dd>
</dl> <h2>SEE ALSO</h2>
<p>implantisomd5 (1).</p>
