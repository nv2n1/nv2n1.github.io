---
title: "ldbashconfig(8)"
name: "ldbashconfig"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ldbashconfig/"
description: "ldbashconfig – Creates or updates cache file for libbash(7) libraries."
---

<p><code>ldbashconfig</code> – Creates or updates cache file for libbash(7) libraries.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ldbashconfig</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ldbashconfig</code> Creates and/or updates libbash(7) cache file. This file is used by ldbash(1) at run time.</p><p>Run this command each time you add new bash library or change interface of existing one - ldbash(1) highly depends on consistency of the cache file.</p> <h2>FILES</h2> <dl> 
<dt>/etc/ldbash.cache</dt> 
<dd>Cache file that contains information about libraries dependencies and list of exported symbols. See ldbashconfig((8)) for further details.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@gmail.com⟩ <br/> Gil Ran ⟨gil@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), libbash(7)</p>
