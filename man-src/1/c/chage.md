---
title: "chage(1)"
name: "chage"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chage/"
description: "chage – change user password expiry information"
---

<p>chage – change user password expiry information</p> <h2>SYNOPSIS</h2>
<pre><code>chage [options] LOGIN</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chage</b> command changes password expiration information for a user. It sets the number of days between password changes and the date of the last password change. This information is used by the system to determine when the user must change their password.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>chage</b> command are:</p>
<p><b>-d</b>, <b>--lastday</b> <i>LAST_DAY</i></p>
<p>Set the date when the password was last changed. The value can be specified as a date in the YYYY-MM-DD format or as a number of days since 1970-01-01. The date is interpreted using the UTC timezone. If the <i>LAST_DAY</i> is set to <i>0</i>, the user is forced to change their password upon the next login.</p><p>Passing the value <i>-1</i> or an empty string as the <i>LAST_DAY</i> clears the value and removes the password change requirement.</p> <p><b>-E</b>, <b>--expiredate</b> <i>EXPIRE_DATE</i></p>
<p>Set the date on which the user's password expires and their account will no longer be accessible. The value can be specified as a date in the YYYY-MM-DD format or as a number of days since 1970-01-01. The date is interpreted using the UTC timezone. If the password expires, the user must contact the system administrator to regain access to the system.</p><p>For example, the following command sets an account to expire in 180 days:</p>
 <pre>	    chage -E $(date -d +180days +%F)
	  </pre> <p>Passing the value <i>-1</i> or an empty string as the <i>EXPIRE_DATE</i> removes the account expiration date.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-i</b>, <b>--iso8601</b></p>
<p>When printing dates, use YYYY-MM-DD format.</p>
<p><b>-I</b>, <b>--inactive</b> <i>INACTIVE</i></p>
<p>Set the number of days of inactivity after a password has expired before the account is locked. The <i>INACTIVE</i> option is the number of days of inactivity. A user whose account is locked must contact the system administrator before being able to use the system again.</p><p>Passing the number <i>-1</i> as the <i>INACTIVE</i> will remove an account's inactivity.</p> <p><b>-l</b>, <b>--list</b></p>
<p>Show account aging information.</p>
<p><b>-m</b>, <b>--mindays</b> <i>MIN_DAYS</i></p>
<p>Set the minimum number of days between password changes to <i>MIN_DAYS</i>. A value of zero for this field indicates that the user may change their password at any time.</p>
<p><b>-M</b>, <b>--maxdays</b> <i>MAX_DAYS</i></p>
<p>Set the maximum number of days during which a password is valid. When <i>MAX_DAYS</i> plus <i>LAST_DAY</i> is less than the current day, the user will be required to change their password before being able to use their account. This occurrence can be planned for in advance by use of the <b>-W</b> option, which provides the user with advance warning.</p><p>Passing the number <i>-1</i> as <i>MAX_DAYS</i> will remove checking a password's validity.</p> <p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes to configuration files under the root filesystem found under the directory <i>PREFIX_DIR</i>. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. No SELINUX support.</p>
<p><b>-W</b>, <b>--warndays</b> <i>WARN_DAYS</i></p>
<p>Set the number of days of warning before a password change is required. The <i>WARN_DAYS</i> option is the number of days prior to the password expiring that a user will be warned their password is about to expire.</p>
<p>If none of the options are selected, <b>chage</b> operates in an interactive fashion, prompting the user with the current values for all of the fields. Enter the new value to change the field, or leave the line blank to use the current value. The current value is displayed between a pair of <i>[ ]</i> marks.</p> <h2>NOTE</h2>
<p>The <b>chage</b> program requires a shadow password file to be available.</p>
<p>The chage program will report only the information from the shadow password file. This implies that configuration from other sources (e.g. LDAP or empty password hash field from the passwd file) that affect the user's login will not be shown in the chage output.</p>
<p>The <b>chage</b> program will also not report any inconsistency between the shadow and passwd files (e.g. missing x in the passwd file). The <b>pwck</b> can be used to check for this kind of inconsistencies.</p>
<p>The <b>chage</b> command is restricted to the root user, except for the <b>-l</b> option, which may be used by an unprivileged user to determine when their password or account is due to expire.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p> <h2>EXIT VALUES</h2>
<p>The <b>chage</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>1</i></p>
<p>permission denied</p>
<p><i>2</i></p>
<p>invalid command syntax</p>
<p><i>15</i></p>
<p>can't find the shadow password file</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5).</p>
