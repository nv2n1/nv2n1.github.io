---
title: "yphelper(8)"
name: "yphelper"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yphelper/"
description: "yphelper – helper application for internal use"
---

<p>yphelper – helper application for internal use</p> <h2>DESCRIPTION</h2>
<p><b>yphelper</b> is a internal helper application for ypserv and should not be used by the normal user or system administrator.</p> <h2>OPTIONS</h2>
<p><b>-d </b><i>domainname</i></p>
<p>Use <i>domainname</i> as default domain.</p>
<p><b>-h</b></p>
<p>Print the canonical hostname.</p>
<p><b>-i </b><i>map</i></p>
<p>Return '0' if we are the NIS master of <i>map</i> or '1' if not.</p>
<p><b>-m </b><i>master</i></p>
<p>Print the name of all NIS maps where <i>master</i> is the NIS master server.</p>
<p><b>-p </b><i>passwd</i><i>shadow</i></p>
<p>Merge the <i>passwd</i> and <i>shadow</i> files.</p>
<p><b>-g </b><i>group</i><i>gshadow</i></p>
<p>Merge the <i>group</i> and <i>gshadow</i> files.</p> <h2>AUTHOR</h2>
<p><b>yphelper</b> was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
