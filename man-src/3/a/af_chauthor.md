---
title: "af_chauthor(3)"
name: "af_chauthor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_chauthor/"
description: "af_chowner, af_chauthor, af_chmod – AtFS protection handling"
---

<p>af_chowner, af_chauthor, af_chmod – AtFS protection handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
int af_chowner (Af_key *aso, Af_user *owner)
int af_chauthor (Af_key *aso, Af_user *author)
int af_chmod (Af_key *aso, int mode)</code></pre><h2>DESCRIPTION</h2>
<p><i>af_chowner</i> and <i>af_chauthor</i> modify the owner and author attribute of an ASO. Only the superuser may change the owner of an object history. The author attribute of an ASO can only be changed by it's owner. The Af_user structure has the following form</p>
 <pre>typedef struct {
	char	af_username[MAXUSERNAMELEN];
	char	af_userhost[MAXHOSTNAMELEN];
	char	af_userdomain[MAXDOMAIN+1];
	} Af_user;</pre> <p><i>af_chmod</i> changes the mode of an ASO. See <a href="/docs/linux/man/3-chmod/">chmod</a>(3) for further details.</p> <h2>SEE ALSO</h2>
<p>chown (2), chmod (2)</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 is returned and <i>af_errno</i> is set to the corresponding error number.</p> <h2>BUGS</h2>
<p><i>af_chowner</i> does not work.</p>
