---
title: "get-publicfile-docs(1)"
name: "get-publicfile-docs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-get-publicfile-docs/"
description: "get-publicfile-docs – get and install publicfile documentation"
---

<p>get-publicfile-docs – get and install publicfile documentation</p> <h2>SYNOPSIS</h2>
<pre><code>get-publicfile-docs</code></pre><h2>DESCRIPTION</h2>
<p><b>get-publicfile-docs</b> downloads publicfile documentation from the publicfile upstream website <br/> ⟨URL: https://cr.yp.to/ ⟩ to <i>/var/lib/publicfile/doc</i> and makes it available from <i>/usr/share/doc/publicfile</i> via a symlink.</p>
<p>You are advised to run the script under a non-root useraccount. If needed permissions are lacking, instructions will be given on how to create needed directories. The script uses <b><a href="/docs/linux/man/1-wcurl/">wcurl</a>(1)</b> to do the actual downloading.</p> <h2>BUGS</h2>
<p>The script does not check whether the local copy of the downloaded documentation is up to date.</p>
<p>The script is a zsh shell script. Reimplementing it to use only Bourne shell features, so that it can run with smaller shells (like e.g. dash or the Almquist SHell) is planned.</p> <h2>AUTHOR</h2>
<p>Written by Joost van Baal-Ilić.</p>
<p>No copyright is claimed. The <b>get-publicfile-docs</b> code and this manpage are in the public domain; do with it what you wish.</p> <h2>SEE ALSO</h2>
<p>The authors publicfile website ⟨URL: http://mdcc.cx/publicfile/ ⟩.</p>
