---
title: "grpck(8)"
name: "grpck"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grpck/"
description: "grpck – verify integrity of group files"
---

<p>grpck – verify integrity of group files</p> <h2>SYNOPSIS</h2>
<pre><code>grpck [options]
    [group [ shadow ]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>grpck</b> command verifies the integrity of the groups information. It checks that all entries in /etc/group and /etc/gshadow have the proper format and contain valid data. The user is prompted to delete entries that are improperly formatted or which have other uncorrectable errors.</p>
<p>Checks are made to verify that each entry has:</p>

<p>•the correct number of fields</p>

<p>•a unique and valid group name</p>

<p>•a valid group identifier (/etc/group only)</p>

<p>•a valid list of members and administrators</p>

<p>•a corresponding entry in the /etc/gshadow file (respectively /etc/group for the gshadow checks)</p>
<p>The checks for correct number of fields and unique group name are fatal. If an entry has the wrong number of fields, the user will be prompted to delete the entire line. If the user does not answer affirmatively, all further checks are bypassed. An entry with a duplicated group name is prompted for deletion, but the remaining checks will still be made. All other errors are warnings and the user is encouraged to run the <b>groupmod</b> command to correct the error.</p>
<p>The commands which operate on the /etc/group and /etc/gshadow files are not able to alter corrupted or duplicated entries. <b>grpck</b> should be used in those circumstances to remove the offending entries.</p> <h2>OPTIONS</h2>
<p>The <b>-r</b> and <b>-s</b> options cannot be combined.</p>
<p>The options which apply to the <b>grpck</b> command are:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-r</b>, <b>--read-only</b></p>
<p>Execute the <b>grpck</b> command in read-only mode. This causes all questions regarding changes to be answered <i>no</i> without user intervention.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-s</b>, <b>--sort</b></p>
<p>Sort entries in /etc/group and /etc/gshadow by GID.</p>
<p><b>-S</b>, <b>--silence-warnings</b></p>
<p>Suppress more controversial warnings, in particular warnings about inconsistency between group members listed in /etc/group and /etc/ghadow.</p>
<p>By default, <b>grpck</b> operates on /etc/group and /etc/gshadow. The user may select alternate files with the <i>group</i> and <i>shadow</i> parameters.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p>
<p>/etc/passwd</p>
<p>User account information.</p> <h2>EXIT VALUES</h2>
<p>The <b>grpck</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>1</i></p>
<p>invalid command syntax</p>
<p><i>2</i></p>
<p>one or more bad group entries</p>
<p><i>3</i></p>
<p>can't open group files</p>
<p><i>4</i></p>
<p>can't lock group files</p>
<p><i>5</i></p>
<p>can't update group files</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/8-groupmod/">groupmod</a></b>(8), <b><a href="/docs/linux/man/5-gshadow/">gshadow</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/8-pwck/">pwck</a></b>(8), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5).</p>
