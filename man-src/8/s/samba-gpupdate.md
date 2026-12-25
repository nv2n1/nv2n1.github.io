---
title: "samba-gpupdate(8)"
name: "samba-gpupdate"
section: "8"
letter: "s"
url: "/docs/linux/man/8-samba-gpupdate/"
description: "samba-gpupdate – apply group policy"
---

<p>samba-gpupdate – apply group policy</p> <h2>SYNOPSIS</h2>
<p>samba-gpupdate</p><p>samba-gpupdate [options]</p><h2>DESCRIPTION</h2>
<p>This tool is part of the <b>samba</b>(1) suite.</p>
<p><b>samba-gpupdate</b> a script for applying and unapplying Group Policy. This applies password policies (minimum/maximum password age, minimum password length, and password complexity), kerberos policies (user/service ticket lifetime and renew lifetime), smb.conf policies, hourly/daily/weekly/monthly cron scripts, Sudo Privileges, Message of the Day and Logon Prompt messages, etc.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b> show this help message and exit</p>
<p><b>-H </b>URL, <b>--url</b>=<i>URL</i> URL for the samdb</p>
<p><b>-X</b>, <b>--unapply</b> Unapply Group Policy</p>
<p><b>--target</b> {Computer | User}</p>
<p><b>--force</b> Reapplies all policy settings</p>
<p><b>--rsop</b> Print the Resultant Set of Policy</p>
<p>Samba Common Options:</p>
<p><b>-s </b>FILE, <b>--configfile</b>=<i>FILE</i> Configuration file</p>
<p><b>-d </b>DEBUGLEVEL, <b>--debuglevel</b>=<i>DEBUGLEVEL</i> debug level</p>
<p><b>--option</b>=<i>OPTION</i> set smb.conf option from command line</p>
<p><b>--realm</b>=<i>REALM</i> set the realm name</p>
<p>Version Options:</p>
<p><b>-V</b>, <b>--version</b> Display version number</p>
<p>Credentials Options:</p>
<p><b>--simple-bind-dn</b>=<i>DN</i> DN to use for a simple bind</p>
<p><b>--password</b>=<i>PASSWORD</i> Password</p>
<p><b>-U </b>USERNAME, <b>--username</b>=<i>USERNAME</i> Username</p>
<p><b>-W </b>WORKGROUP, <b>--workgroup</b>=<i>WORKGROUP</i> Workgroup</p>
<p><b>-N</b>, <b>--no-pass</b> Don't ask for a password</p>
<p><b>-k </b>KERBEROS, <b>--kerberos</b>=<i>KERBEROS</i> Use Kerberos</p>
<p><b>--ipaddress</b>=<i>IPADDRESS</i> IP address of server</p>
<p><b>-P</b>, <b>--machine-pass</b> Use stored machine account password</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
