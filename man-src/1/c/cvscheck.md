---

title: "cvscheck(1)"
name: "cvscheck"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvscheck/"
description: "cvscheck – Offline status report for files in a checked-out CVS module."
---

<p>cvscheck – Offline status report for files in a checked-out CVS module.</p> <h2>SYNOPSIS</h2>
<pre><code>cvscheck [dir]</code></pre><h2>DESCRIPTION</h2>
<p><b>cvscheck</b> prints information about the status of your local CVS checkout without communicating with the server. This means it is extremely fast and does not require a network connection.</p>
<p>The given directory and all of its subdirectories will be processed recursively. If no directory is given, the current directory and its recursed subdirectories will be used.</p>
<p>Each file with an interesting status will be printed with a status character in front of its name. The status characters are as follows.</p>
<p>? foobar.c</p>
<p>The file is not known to CVS</p>
<p>M foobar.c</p>
<p>The file is definitely locally modified</p>
<p>m foobar.c</p>
<p>The file <i>might</i> have local changes. You should <b>diff</b> with the server to make sure.</p>
<p>C foobar.c</p>
<p>The file has a CVS conflict and therefore cannot be committed.</p>
<p>U foobar.c</p>
<p>This file is in CVS but is missing in your local checkout.</p>
<p>T foobar.c</p>
<p>This file has an unusual sticky CVS tag.</p>
<p>A foobar.c</p>
<p>You have done a <b></b><b>cvs</b><b> </b><b></b><b>add</b> for this file, but have not yet committed it.</p>
<p>R foobar.c</p>
<p>You have done a <b></b><b>cvs</b><b> </b><b></b><b>rm</b> for this file, but have not yet committed it.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cvs/">cvs</a>(1)</p> <h2>AUTHORS</h2>
<p>cvscheck was written by Dirk Müller &lt;mueller@kde.org&gt; and Sirtaj Singh Kang &lt;taj@kde.org&gt;</p>
<p>This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
