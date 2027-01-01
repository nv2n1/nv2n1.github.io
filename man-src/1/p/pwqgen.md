---

title: "pwqgen(1)"
name: "pwqgen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwqgen/"
description: "pwqgen – Generate quality controllable random passphrase"
---

<p><code>pwqgen</code> – Generate quality controllable random passphrase</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pwqgen [<var>options</var>]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>pwqgen</code> program generates a random passphrase using the libpasswdqc library. Strength of the generated passphrase depends on the amount of randomness read from /dev/urandom.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>random</code>=<var>N</var></dt> 
<dd>(default: <code>random</code>=47) The size of randomly-generated passphrase in bits (24 to 136).</dd> 
<dt><code>config</code>=<var>FILE</var></dt> 
<dd>Load config <var>FILE</var> in the <code>passwdqc.conf</code> format. This file may define any options described in <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5), but only the <code>random</code> and <code>config</code> options are honored by <code>pwqgen</code>.</dd> 
<dt><code>--version</code></dt> 
<dd>Output <code>pwqgen</code> program version and exit.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Output <code>pwqgen</code> help text and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>pwqgen</code> exits with non-zero status when it encounters invalid config file, invalid option, invalid parameter value, when it fails to obtain enough randomness, and in any case when it fails to generate a passphrase.</p> <h2>FILES</h2>
<p>/etc/passwdqc.conf (not read unless this suggested file location is specified with the <code>config=/etc/passwdqc.conf</code> option).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pwqcheck/">pwqcheck</a>(1), libpasswdqc(3), <a href="/docs/linux/man/4-urandom/">urandom</a>(4), <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5), <a href="/docs/linux/man/8-pam_passwdqc/">pam_passwdqc</a>(8).</p>
<p>https://www.openwall.com/passwdqc/</p> <h2>AUTHORS</h2>
<p>The pam_passwdqc module was written for Openwall GNU/*/Linux by Solar Designer. The <code>pwqgen</code> program was originally written for ALT GNU/*/Linux by Dmitry V. Levin, indirectly reusing code from pam_passwdqc (via libpasswdqc). This manual page was written for Openwall GNU/*/Linux by Dmitry V. Levin.</p>
