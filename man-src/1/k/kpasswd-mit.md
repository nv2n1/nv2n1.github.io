---
title: "kpasswd.mit(1)"
name: "kpasswd-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpasswd-mit/"
description: "kpasswd – change a user's Kerberos password"
---

<p>kpasswd – change a user's Kerberos password</p> <h2>SYNOPSIS</h2>
<pre><code>kpasswd [principal]</code></pre><h2>DESCRIPTION</h2>
<p>The kpasswd command is used to change a Kerberos principal's password. kpasswd first prompts for the current Kerberos password, then prompts the user twice for the new password, and the password is changed.</p>
<p>If the principal is governed by a policy that specifies the length and/or number of character classes required in the new password, the new password must conform to the policy. (The five character classes are lower case, upper case, numbers, punctuation, and all other characters.)</p> <h2>OPTIONS</h2> <dl> 
<dt><b><i>principal</i></b></dt> 
<dd>Change the password for the Kerberos principal principal. Otherwise, kpasswd uses the principal name from an existing ccache if there is one; if not, the principal is derived from the identity of the user invoking the kpasswd command.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kadmin</i>, <i>kadmind</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
