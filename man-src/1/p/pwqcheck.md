---

title: "pwqcheck(1)"
name: "pwqcheck"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwqcheck/"
description: "pwqcheck – Check passphrase quality"
---

<p><code>pwqcheck</code> – Check passphrase quality</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pwqcheck [<var>options</var>]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>pwqcheck</code> program checks passphrase quality using the libpasswdqc library. By default, it expects to read 3 lines from standard input:</p>

<ul> <li>first line is a new password,</li> <li>second line is an old password, and</li> <li>third line is either an existing account name or a <a href="/docs/linux/man/5-passwd/">passwd</a>(5) entry.</li>
</ul>
<p>There are a number of supported options, which can be used to control the <code>pwqcheck</code> behavior.</p>
<p><code>pwqcheck</code> prints <var>OK</var> on success. Scripts invoking <code>pwqcheck</code> are suggested to check for both a zero exit status and the <var>OK</var> line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>min</code>=<var>N0</var>,<var>N1</var>,<var>N2</var>,<var>N3</var>,<var>N4</var></dt> 
<dd> (default: min=disabled,24,11,8,8) The minimum allowed password lengths for different kinds of passwords/passphrases. The keyword <code>disabled</code> can be used to disallow passwords of a given kind regardless of their length. Each subsequent number is required to be no larger than the preceding one. <p><var>N0</var> is used for passwords consisting of characters from one character class only. The character classes are: digits, lower-case letters, upper-case letters, and other characters. There is also a special class for non-ASCII characters, which could not be classified, but are assumed to be non-digits.</p> <p><var>N1</var> is used for passwords consisting of characters from two character classes that do not meet the requirements for a passphrase.</p> <p><var>N2</var> is used for passphrases. Note that besides meeting this length requirement, a passphrase must also consist of a sufficient number of words (see the <code>passphrase</code> option below).</p> <p><var>N3</var> and <var>N4</var> are used for passwords consisting of characters from three and four character classes, respectively.</p> <p>When calculating the number of character classes, upper-case letters used as the first character and digits used as the last character of a password are not counted.</p> <p>In addition to being sufficiently long, passwords are required to contain enough different characters for the character classes and the minimum length they have been checked against.</p> </dd> 
<dt><code>max</code>=<var>N</var></dt> 
<dd>(default: <code>max</code>=72) The maximum allowed password length. This can be used to prevent users from setting passwords that may be too long for some system services. The value 8 is treated specially: if <code>max</code> is set to 8, passwords longer than 8 characters will not be rejected, but will be truncated to 8 characters for the strength checks and the user will be warned. This is to be used with the traditional DES-based password hashes, which truncate the password at 8 characters. <p>It is important that you do set <code>max</code>=8 if you are using the traditional hashes, or some weak passwords will pass the checks.</p> </dd> 
<dt><code>passphrase</code>=<var>N</var></dt> 
<dd>(default: <code>passphrase</code>=3) The number of words required for a passphrase.</dd> 
<dt><code>match</code>=<var>N</var></dt> 
<dd>(default: <code>match</code>=4) The length of common substring required to conclude that a password is at least partially based on information found in a character string, or 0 to disable the substring search. Note that the password will not be rejected once a weak substring is found; it will instead be subjected to the usual strength requirements with the weak substring partially discounted. <p>The substring search is case-insensitive and is able to detect and remove a common substring spelled backwards.</p> </dd> 
<dt><code>similar</code>=<code>permit</code>|<code>deny</code></dt> 
<dd>(default: <code>similar</code>=<code>deny</code>) Whether a new password is allowed to be similar to the old one. The passwords are considered to be similar when there is a sufficiently long common substring and the new password with the substring partially discounted would be weak.</dd> 
<dt><code>wordlist</code>=<var>FILE</var></dt> 
<dd>Deny passwords that are based on lines of the tiny external text <var>FILE</var>, which can reasonably include common passwords, dictionary words in a local language other than English, and longer English words. <p>passwdqc includes built-in lists of a few thousand common English words mostly of lengths from 3 to 6, a handful of common character sequences such as keyboard walks, and many common passwords of length 7 and above. Any word list possibly specified with this option is used in addition to the lists of English words and character sequences, but replaces the list of common passwords.</p> <p>Substring matching and discounting will be used if the <code>match</code> setting above is non-zero. Please note that this isn't to be used with large wordlists for performance reasons.</p> </dd> 
<dt><code>denylist</code>=<var>FILE</var></dt> 
<dd>Deny passwords or passphrases directly appearing in the tiny external text <var>FILE</var>. That file can reasonably be e.g. a list of common passwords if only a relaxed policy is desired and stricter checks are thus disabled (using their separate options). Such policy would only be somewhat effective against online/remote attacks, but not against offline attacks on hashed passwords.</dd> 
<dt><code>filter</code>=<var>FILE</var></dt> 
<dd>Deny passwords or passphrases directly appearing in a maybe huge binary filter <var>FILE</var> created with pwqfilter. This is very efficient, needing at most two random disk reads per query. A filter created from millions of leaked passwords can reasonably be used on top of passwdqc's other checks to further reduce the number of passing yet weak passwords without causing unreasonable inconvenience (as e.g. higher minimum lengths and character set requirements could).</dd> 
<dt><code>config</code>=<var>FILE</var></dt> 
<dd>Load config <var>FILE</var> in the <code>passwdqc.conf</code> format. This file may define any options described in <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5), but only the <code>min</code>, <code>max</code>, <code>passphrase</code>, <code>match</code>, and <code>config</code> options are honored by <code>pwqcheck</code>.</dd> 
<dt><code>-1</code></dt> 
<dd>Read just 1 line (new passphrase). This is needed to use <code>pwqcheck</code> as the passwordcheck program on OpenBSD - e.g., with &quot;:passwordcheck=/usr/bin/pwqcheck -1:\&quot; (without the quotes, but with the trailing backslash) in the &quot;default&quot; section in <code>/etc/login.conf</code>.</dd> 
<dt><code>-2</code></dt> 
<dd>Read just 2 lines (new and old passphrases).</dd> 
<dt><code>--multi</code></dt> 
<dd>Check multiple passphrases (until EOF). This option may be used on its own or along with the <code>-1</code> or <code>-2</code> options. <code>pwqcheck</code> will read 1, 2, or 3 lines and will output one line per passphrase to check. The lines will start with either <var>OK</var> or a message explaining why the passphrase did not pass the checks, followed by a colon and a space, and finally followed by the passphrase. The explanatory message is guaranteed to not include a colon. With this option, the exit status of <code>pwqcheck</code> depends solely on whether there were any errors preventing the strength of passphrases from being fully checked or not. A primary use for this option is to test different policies and/or different versions of passwdqc on large passphrase lists.</dd> 
<dt><code>--version</code></dt> 
<dd>Output <code>pwqcheck</code> program version and exit.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Output <code>pwqcheck</code> help text and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>pwqcheck</code> exits with non-zero status when it encounters invalid config file, invalid option, invalid parameter value, invalid data in standard input, and in any case when it fails to check passphrase strength. Without the <code>--multi</code> option, <code>pwqcheck</code> also exits with non-zero status when it detects a weak passphrase.</p> <h2>FILES</h2>
<p>/etc/passwdqc.conf (not read unless this suggested file location is specified with the <code>config=/etc/passwdqc.conf</code> option).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pwqgen/">pwqgen</a>(1), libpasswdqc(3), <a href="/docs/linux/man/5-passwd/">passwd</a>(5), <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5), <a href="/docs/linux/man/8-pam_passwdqc/">pam_passwdqc</a>(8).</p>
<p>https://www.openwall.com/passwdqc/</p> <h2>AUTHORS</h2>
<p>The pam_passwdqc module was written for Openwall GNU/*/Linux by Solar Designer. The <code>pwqcheck</code> program was originally written for ALT GNU/*/Linux by Dmitry V. Levin, indirectly reusing code from pam_passwdqc (via libpasswdqc). This manual page (derived from the pam_passwdqc documentation) was written for Openwall GNU/*/Linux by Dmitry V. Levin.</p>
