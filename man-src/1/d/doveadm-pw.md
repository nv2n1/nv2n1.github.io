---

title: "doveadm-pw(1)"
name: "doveadm-pw"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-pw/"
description: "doveadm-pw – Dovecot's password hash generator and validator"
---

<p><b>doveadm-pw</b> - Dovecot's password hash generator and validator</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] pw -l</p><p>doveadm [GLOBAL OPTIONS] pw [-p password] [-r rounds] [-s scheme] [-u user] [-V]</p><p>doveadm [GLOBAL OPTIONS] pw -t hash [-p password] [-u user]</p><h2>DESCRIPTION</h2>
<p><b>doveadm pw</b> is used to generate password hashes for different password <i>scheme</i> s and optionally verify the generated hash.</p>
<p>All generated password hashes have a {<i>scheme</i>} prefix, for example {<b>SHA512-CRYPT.HEX</b>}. All passdbs have a default scheme for passwords stored without the {<i>scheme</i>} prefix. The default scheme can be overridden by storing the password with the scheme prefix.</p>
<p>If you want to use this feature to verify or generate passwords without configuring Dovecot first, you can use <b>doveadm -O pw</b> to do so.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 
 <h2>OPTIONS</h2>
<p><b>-l</b></p> <p>List all supported password <i>scheme</i> s and exit successfully.</p>
<p>There are up to three optional password <i>scheme</i>s: <b>BLF-CRYPT</b> (Blowfish crypt), <b>SHA256-CRYPT</b> and <b>SHA512-CRYPT</b>. Their availability depends on the system's currently used libc.</p> 

<p><b>-p</b> <i>password</i></p> <p>The plain text <i>password</i> for which the hash should be generated. If no <i>password</i> was given <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will prompt interactively for one. (Beware that using this option means the plain text password will be in your shell history!)</p> 

<p><b>-r</b> <i>rounds</i></p> <p>The password <i>scheme</i> s <b>BLF-CRYPT</b>, <b>SHA256-CRYPT</b> and <b>SHA512-CRYPT</b> supports a variable number of encryption <i>rounds</i>. The following table shows the minimum/maximum number of encryption <i>rounds</i> per scheme. When the <b>-r</b> option was omitted the default number of encryption rounds will be applied.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Scheme</b></td> <td style="text-align: center;"><b>Minimum</b></td> <td style="text-align: center;"><b>Maximum</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>BLF-CRYPT</td> <td>4</td> <td>31</td> <td>5</td> </tr> <tr> <td>SHA256-CRYPT</td> <td>1000</td> <td>999999999</td> <td>5000</td> </tr> <tr> <td>SHA512-CRYPT</td> <td>1000</td> <td>999999999</td> <td>5000</td> </tr>
</table> 

<p><b>-s</b> <i>scheme</i></p> <p>The password <i>scheme</i> which should be used to generate the hashed password. By default the <b>CRYPT</b> <i>scheme</i> will be used (with the $2y$ bcrypt format). It is also possible to append an encoding suffix to the <i>scheme</i>. Supported encoding suffixes are: <b>.b64</b>, <b>.base64</b> and <b>.hex</b>.</p>
<p>See also password_schemes for more details about password schemes.</p> 

<p><b>-t</b> <i>hash</i></p> <p>Test if the given password <i>hash</i> matches a given plain text password. You should enclose the password <i>hash</i> in single quotes, if it contains one or more dollar signs (<b>$</b>). The plain text password may be passed using the <b>-p</b> option. When no password was specified, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will prompt interactively for one.</p> 

<p><b>-u</b> <i>user</i></p> <p>When the <b>DIGEST-MD5</b> <i>scheme</i> is used, the <i>user</i> name must also be given, because the user name is a part of the generated hash. For more information about Digest-MD5 please read also auth_digest_md5. For other schemes, this is not required.</p> 

<p><b>-V</b></p> <p>When this option is given, the hashed password will be internally verified. The result of the verification will be shown after the hashed password, enclosed in parenthesis.</p> 
 <h2>EXAMPLE</h2>
<p>An ARGON2ID hash (best security at time of this writing, though can be heavy on a busy server):</p>
 <pre># doveadm pw -s ARGON2ID
Enter new password:
Retype new password:
{ARGON2ID}$argon2id$v=19$m=65536,t=3,p=1$AOrrkaFmGxCFtX+NCSHFkg$N3rlzYFqyNkCwrOingnDJ/qDQ09yGHgQa8PQfbu7rIE</pre> <p>Alternatively, a SHA512-CRYPT hash:</p>
 <pre># doveadm pw -s SHA512-CRYPT
Enter new password:
Retype new password:
{SHA512-CRYPT}$6$qAvxfQ2UbA1QTXSg$SB2aMEK76DBObt.KqTjF5.yDMceaD3dkG2UvrKQD0rZ9PKii/VAn.VS0nBsDqJX18kXieMi8AWJr0f7Ae9dAp/</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
