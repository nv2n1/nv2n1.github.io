---
title: "partimagedusers(5)"
name: "partimagedusers"
section: "5"
letter: "p"
url: "/docs/linux/man/5-partimagedusers/"
description: "partimagedusers – list of allowed users."
---

<p>partimagedusers – list of allowed users.</p> <h2>DESCRIPTION</h2>
<p>The <b>partimagedusers</b> This file lists all local users that are allowed to connect to partimaged. This file must belong to user &quot;partimag&quot; and must have permissions -rw------- or -r-------.</p>
<p>The configuration file consists of a set of lines. All empty lines will be ignored. Comments begin with a #, and everything on the line afterwards is ignored.</p>
<p>Put all allowed users on the remaining lines, one login per line.</p> <h2>EXAMPLE</h2> <pre>#
# Sample users list for partimaged
# We only allow user2 and user6 to connect partimaged
# from partimage
user2
user6
# end of list
</pre> <h2>SEE ALSO</h2>
<p><b>partimage(1)</b>, <b>partimaged(8),</b> <b>partimaged-passwd(5)</b></p> <h2>AUTHOR</h2>
<pre>Franck Ladurelle &lt;ladurelf@partimage.org&gt;
</pre>
