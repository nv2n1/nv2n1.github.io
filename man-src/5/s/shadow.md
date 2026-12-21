---
title: "shadow(5)"
name: "shadow"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shadow/"
description: "shadow – shadowed password file"
---

<p>shadow – shadowed password file</p> <h2>DESCRIPTION</h2>
<p>shadow is a file which contains the password information for the system's accounts and optional aging information.</p>
<p>This file must not be readable by regular users if password security is to be maintained.</p>
<p>Each line of this file contains 9 fields, separated by colons (“:”), in the following order:</p>
<p><b>login name</b></p>
<p>It must be a valid account name, which exists on the system.</p>
<p><b>encrypted password</b></p>
<p>If the password field is empty, the user can log in without a password. However, some applications that read the /etc/shadow file might block access if the password field is empty.</p><p>If the password field begins with an exclamation mark <i>!</i>, the password is locked. The remaining characters on the line represent the password field before the password was locked.</p>
<p>Refer to <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) for details on how this string is interpreted.</p>
<p>If the password field contains a string that is not a valid result of <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), for instance ! or *, the user cannot use a UNIX password to log in. However, the user may log in the system by other means.</p> <p><b>date of last password change</b></p>
<p>The date of the last password change, expressed as the number of days since 1970-01-01 00:00:00 UTC.</p><p>The value 0 indicates that the user must change their password the next time they log in to the system.</p>
<p>An empty field means that password aging features are disabled.</p> <p><b>minimum password age</b></p>
<p>The minimum password age is the number of days the user must wait before they can change their password again.</p><p>An empty field and value 0 mean that there is no minimum password age.</p> <p><b>maximum password age</b></p>
<p>The maximum password age is the number of days after which the user must change their password.</p><p>After this number of days has elapsed, the password may still be valid. The user is prompted to change their password at the next login.</p>
<p>An empty field means that there are no maximum password age, no password warning period, and no password inactivity period (see below).</p>
<p>If the maximum password age is lower than the minimum password age, the user cannot change her password.</p> <p><b>password warning period</b></p>
<p>The number of days before a password expires (see the maximum password age above) during which the user is warned.</p><p>An empty field and value 0 mean that there is no password warning period.</p> <p><b>password inactivity period</b></p>
<p>The number of days after a password expires (see the maximum password age above) during which the password is still accepted, and the user must update their password at the next login.</p><p>After the password expires and the password inactivity period elapses, the user cannot log in and must contact their administrator.</p>
<p>An empty string means that no inactivity period is enforced.</p> <p><b>account expiration date</b></p>
<p>The date when the account expires, expressed as the number of days since 1970-01-01.</p><p>Note that account expiration differs from password expiration. Account expiration prevents the user from logging in, whereas password expiration only prevents users from logging in with their password.</p>
<p>An empty field means that the account never expires.</p>
<p>The value 0 should not be used, as it is interpreted either as an account with no expiration or as an expiration date of 1970-01-01.</p> <p><b>reserved field</b></p>
<p>This field is reserved for future use.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p>
<p>/etc/shadow-</p>
<p>Backup file for /etc/shadow.</p><p>Note that this file is used by the tools of the shadow toolsuite, but not by all user and password management tools.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chage/">chage</a></b>(1), <b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/8-pwck/">pwck</a></b>(8), <b><a href="/docs/linux/man/8-pwconv/">pwconv</a></b>(8), <b><a href="/docs/linux/man/8-pwunconv/">pwunconv</a></b>(8), <b><a href="/docs/linux/man/1-su/">su</a></b>(1), <b><a href="/docs/linux/man/8-sulogin/">sulogin</a></b>(8).</p>
