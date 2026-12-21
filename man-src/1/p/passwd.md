---

title: "passwd(1)"
name: "passwd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-passwd/"
description: "passwd – change user password"
---

<p>passwd – change user password</p> <h2>SYNOPSIS</h2>
<pre><code>passwd [options] [LOGIN]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>passwd</b> command changes passwords for user accounts. A regular user can only change the password for their own account, while the superuser can change the password for any account. The <b>passwd</b> also changes the account or associated password validity period.</p> <h3>Password Changes</h3>
<p>If the account has a non-empty password, the user is first prompted to enter their current password. The entered password is encrypted and compared to the stored value. The user has only one attempt to enter the correct password. The superuser can bypass this step to allow changing forgotten passwords.</p>
<p>After the password has been entered, password aging information is checked to determine if the user is permitted to change the password at this time. If not, <b>passwd</b> refuses to change the password and exits.</p>
<p>The user is then prompted twice for a replacement password. The second entry is compared against the first and both are required to match for the password to be changed.</p>
<p>Then, the password is tested for complexity. <b>passwd</b> rejects passwords that do not meet the complexity requirements. Do not include the system default erase or kill characters.</p> <h3>Hints for user passwords</h3>
<p>The security of a password depends on the strength of the encryption algorithm and the size of the key space. The legacy <i>UNIX</i> System encryption method is based on the NBS DES algorithm. More recent methods are now recommended (see <b>ENCRYPT_METHOD</b>). The size of the key space depends on the randomness of the selected password.</p>
<p>Compromises in password security normally result from careless password selection or handling. For this reason, you should not select a password which appears in a dictionary or one that must be written down. The password should also not be a proper name, your license number, birth date, or street address. Any of these may be used as guesses to violate system security.</p>
<p>As a general guideline, passwords should be long and random. It's fine to use simple character sets, such as passwords consisting only of lowercase letters, if that helps memorizing longer passwords. For a password consisting only of lowercase English letters randomly chosen, and a length of 32, there are 26^32 (approximately 2^150) different possible combinations. Being an exponential equation, it's apparent that the exponent (the length) is more important than the base (the size of the character set).</p>
<p>You can find advice on how to choose a strong password on https://en.wikipedia.org/wiki/Password_strength</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>passwd</b> command are:</p>
<p><b>-a</b>, <b>--all</b></p>
<p>This option can be used only with <b>-S</b> and causes show status for all users.</p>
<p><b>-d</b>, <b>--delete</b></p>
<p>Deletes a user's password, making it empty. This command sets the account to be passwordless.</p>
<p><b>-e</b>, <b>--expire</b></p>
<p>Immediately expire an account's password. This in effect can force a user to change their password at the user's next login.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-i</b>, <b>--inactive</b> <i>INACTIVE</i></p>
<p>This option is used to disable an account after the password has been expired for a number of days. After a user account has had an expired password for <i>INACTIVE</i> days, the user may no longer sign on to the account.</p>
<p><b>-k</b>, <b>--keep-tokens</b></p>
<p>Indicate password change should be performed only for expired authentication tokens (passwords). The user wishes to keep their non-expired tokens as before.</p>
<p><b>-l</b>, <b>--lock</b></p>
<p>Lock the password of the named account. This option disables a password by changing it to a value which matches no possible encrypted value (it adds a ´!´ at the beginning of the password).</p><p>Note that this does not disable the account. The user may still be able to login using another authentication token (e.g. an SSH key). To disable the account, administrators should use <b>usermod --expiredate 1</b> (this sets the account's expire date to 1970-01-02).</p>
<p>Users with a locked password are not allowed to change their password.</p> <p><b>-n</b>, <b>--mindays</b> <i>MIN_DAYS</i></p>
<p>Set the minimum number of days between password changes to <i>MIN_DAYS</i>. A value of zero for this field indicates that the user may change their password at any time.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet mode.</p>
<p><b>-r</b>, <b>--repository</b> <i>REPOSITORY</i></p>
<p>change password in <i>REPOSITORY</i> repository</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes to configuration files under the root filesystem found under the directory <i>PREFIX_DIR</i>. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. No PAM support. No SELINUX support.</p>
<p><b>-S</b>, <b>--status</b></p>
<p>Display account status information. The status information consists of 7 fields. The first field is the user's login name. The second field indicates if the user account has a locked password (L), has no password (NP), or has a usable password (P). The third field gives the date of the last password change. The next four fields are the minimum age, maximum age, warning period, and inactivity period for the password. These ages are expressed in days.</p>
<p><b>-u</b>, <b>--unlock</b></p>
<p>Unlock the password of the named account. This option re-enables a password by changing the password back to its previous value (to the value before using the <b>-l</b> option).</p>
<p><b>-w</b>, <b>--warndays</b> <i>WARN_DAYS</i></p>
<p>Set the number of days of warning before a password change is required. The <i>WARN_DAYS</i> option is the number of days prior to password expiration during which the user is warned that their password is about to expire.</p>
<p><b>-x</b>, <b>--maxdays</b> <i>MAX_DAYS</i></p>
<p>Set the maximum number of days a password remains valid. After <i>MAX_DAYS</i>, the password is required to be changed.</p><p>Passing the number <i>-1</i> as <i>MAX_DAYS</i> will remove checking a password's validity.</p> <p><b>-s</b>, <b>--stdin</b></p>
<p>This option is used to indicate that passwd should read the new password from standard input, which can be a pipe.</p> <h2>CAVEATS</h2>
<p>Password complexity checking may vary from site to site. The user is urged to select a password as complex as he or she feels comfortable with.</p>
<p>Users may not be able to change their password on a system if NIS is enabled and they are not logged into the NIS server.</p>
<p><b>passwd</b> uses PAM to authenticate users and to change their passwords.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p>
<p>/etc/pam.d/passwd</p>
<p>PAM configuration for <b>passwd</b>.</p> <h2>EXIT VALUES</h2>
<p>The <b>passwd</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>1</i></p>
<p>permission denied</p>
<p><i>2</i></p>
<p>invalid combination of options</p>
<p><i>3</i></p>
<p>unexpected failure, nothing done</p>
<p><i>4</i></p>
<p>unexpected failure, passwd file missing</p>
<p><i>5</i></p>
<p>passwd file busy, try again</p>
<p><i>6</i></p>
<p>invalid argument to option</p>
<p><i>10</i></p>
<p>an error was returned by <a href="/docs/linux/man/3-pam/">pam</a>(3)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-chpasswd/">chpasswd</a></b>(8), <b>makepasswd</b>(1), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
<p>The following web page comically (yet correctly) compares the strength of two different methods for choosing a password: &quot;https://xkcd.com/936/&quot;</p>
