---
title: "pwck(8)"
name: "pwck"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pwck/"
description: "pwck – verify the integrity of password files"
---

<p>pwck – verify the integrity of password files</p> <h2>SYNOPSIS</h2>
<pre><code>pwck [options]
    [PASSWORDFILE [ SHADOWFILE ]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pwck</b> command verifies the integrity of the users and authentication information. It checks that all entries in /etc/passwd and /etc/shadow have the proper format and contain valid data. The user is prompted to delete entries that are improperly formatted or which have other uncorrectable errors.</p>
<p>Checks are made to verify that each entry has:</p>

<p>•the correct number of fields</p>

<p>•a unique and valid user name</p>

<p>•a valid user and group identifier</p>

<p>•a valid primary group</p>

<p>•a valid home directory</p>

<p>•a valid login shell</p>
<p>Checks for shadowed password information are enabled when the second file parameter <i>SHADOWFILE</i> is specified or when /etc/shadow exists on the system.</p>
<p>These checks are the following:</p>

<p>•every passwd entry has a matching shadow entry, and every shadow entry has a matching passwd entry</p>

<p>•passwords are specified in the shadowed file</p>

<p>•shadow entries have the correct number of fields</p>

<p>•shadow entries are unique in shadow</p>

<p>•the last password changes are not in the future</p>
<p>The checks for correct number of fields and unique user name are fatal. If the entry has the wrong number of fields, the user will be prompted to delete the entire line. If the user does not answer affirmatively, all further checks are bypassed. An entry with a duplicated user name is prompted for deletion, but the remaining checks will still be made. All other errors are warnings and the user is encouraged to run the <b>usermod</b> command to correct the error.</p>
<p>The commands which operate on the /etc/passwd file are not able to alter corrupted or duplicated entries. <b>pwck</b> should be used in those circumstances to remove the offending entry.</p> <h2>OPTIONS</h2>
<p>The <b>-r</b> and <b>-s</b> options cannot be combined.</p>
<p>The options which apply to the <b>pwck</b> command are:</p>
<p><b>--badname</b> </p>
<p>Allow names that do not conform to standards.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Report errors only. The warnings which do not require any action from the user won't be displayed.</p>
<p><b>-r</b>, <b>--read-only</b></p>
<p>Execute the <b>pwck</b> command in read-only mode.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-s</b>, <b>--sort</b></p>
<p>Sort entries in /etc/passwd and /etc/shadow by UID.</p>
<p>By default, <b>pwck</b> operates on the files /etc/passwd and /etc/shadow. The user may select alternate files with the <i>passwd</i> and <i>shadow</i> parameters.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>NONEXISTENT</b> (string)</p>
<p>If a system account intentionally does not have a home directory that exists, this string can be provided in the /etc/passwd entry for the account to indicate this. The result is that pwck will not emit a spurious warning for this account.</p>
<p><b>PASS_MAX_DAYS</b> (number)</p>
<p>The maximum number of days a password may be used. If the password is older than this, a password change will be forced. If not specified, -1 will be assumed (which disables the restriction).</p>
<p><b>PASS_MIN_DAYS</b> (number)</p>
<p>The minimum number of days allowed between password changes. Any password changes attempted sooner than this will be rejected. If not specified, 0 will be assumed (which disables the restriction).</p>
<p><b>PASS_WARN_AGE</b> (number)</p>
<p>The number of days warning given before a password expires. A zero means warning is given only upon the day of expiration, a value of -1 means no warning is given. If not specified, no warning will be provided.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p> <h2>EXIT VALUES</h2>
<p>The <b>pwck</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>1</i></p>
<p>invalid command syntax</p>
<p><i>2</i></p>
<p>one or more bad password entries</p>
<p><i>3</i></p>
<p>can't open password files</p>
<p><i>4</i></p>
<p>can't lock password files</p>
<p><i>5</i></p>
<p>can't update password files</p>
<p><i>6</i></p>
<p>can't sort password files</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/8-grpck/">grpck</a></b>(8), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
