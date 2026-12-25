---
title: "samba(7)"
name: "samba"
section: "7"
letter: "s"
url: "/docs/linux/man/7-samba/"
description: "samba – A Windows AD and SMB/CIFS fileserver for UNIX"
---

<p>samba – A Windows AD and SMB/CIFS fileserver for UNIX</p> <h2>SYNOPSIS</h2>
<pre><code>samba</code></pre><h2>DESCRIPTION</h2>
<p>The Samba software suite is a collection of programs that implements the Server Message Block (commonly abbreviated as SMB) protocol for UNIX systems and provides Active Directory services. The first version of the SMB protocol is sometimes also referred to as the Common Internet File System (CIFS). For a more thorough description, see http://www.ubiqx.org/cifs/. Samba also implements the NetBIOS protocol in nmbd.</p>
<p><b><a href="/docs/linux/man/8-samba/">samba</a></b>(8)</p>
<p>The samba daemon provides the Active Directory services and file and print services to SMB clients. The configuration file for this daemon is described in <b>smb.conf</b>(5).</p>
<p><b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8)</p>
<p>The smbd daemon provides the file and print services to SMB clients. The configuration file for this daemon is described in <b>smb.conf</b>(5).</p>
<p><b><a href="/docs/linux/man/8-nmbd/">nmbd</a></b>(8)</p>
<p>The nmbd daemon provides NetBIOS nameservice and browsing support. The configuration file for this daemon is described in <b>smb.conf</b>(5).</p>
<p><b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8)</p>
<p>winbindd is a daemon that is used for integrating authentication and the user database into unix.</p>
<p><b><a href="/docs/linux/man/1-smbclient/">smbclient</a></b>(1)</p>
<p>The smbclient program implements a simple ftp-like client. This is useful for accessing SMB shares on other compatible SMB servers, and can also be used to allow a UNIX box to print to a printer attached to any SMB server.</p>
<p><b><a href="/docs/linux/man/8-samba-tool/">samba-tool</a></b>(8)</p>
<p>The samba-tool is the main Samba Administration tool regarding Active Directory services.</p>
<p><b><a href="/docs/linux/man/1-testparm/">testparm</a></b>(1)</p>
<p>The testparm utility is a simple syntax checker for Samba's <b>smb.conf</b>(5) configuration file. In AD server mode samba-tool testparm should be used though.</p>
<p><b><a href="/docs/linux/man/1-smbstatus/">smbstatus</a></b>(1)</p>
<p>The smbstatus tool provides access to information about the current connections to smbd.</p>
<p><b><a href="/docs/linux/man/1-nmblookup/">nmblookup</a></b>(1)</p>
<p>The nmblookup tool allows NetBIOS name queries to be made.</p>
<p><b><a href="/docs/linux/man/8-smbpasswd/">smbpasswd</a></b>(8)</p>
<p>The smbpasswd command is a tool for setting passwords on local Samba but also on remote SMB servers.</p>
<p><b><a href="/docs/linux/man/1-smbcacls/">smbcacls</a></b>(1)</p>
<p>The smbcacls command is a tool to set ACL's on remote SMB servers.</p>
<p><b><a href="/docs/linux/man/1-smbtree/">smbtree</a></b>(1)</p>
<p>The smbtree command is a text-based network neighborhood tool.</p>
<p><b><a href="/docs/linux/man/1-smbtar/">smbtar</a></b>(1)</p>
<p>The smbtar can make backups of data directly from SMB servers.</p>
<p><b><a href="/docs/linux/man/8-smbspool/">smbspool</a></b>(8)</p>
<p>smbspool is a helper utility for printing on printers connected to SMB servers.</p>
<p><b><a href="/docs/linux/man/1-smbcontrol/">smbcontrol</a></b>(1)</p>
<p>smbcontrol is a utility that can change the behaviour of running samba, smbd, nmbd and winbindd daemons.</p>
<p><b><a href="/docs/linux/man/1-rpcclient/">rpcclient</a></b>(1)</p>
<p>rpcclient is a utility that can be used to execute RPC commands on remote SMB servers.</p>
<p><b><a href="/docs/linux/man/8-pdbedit/">pdbedit</a></b>(8)</p>
<p>The pdbedit command can be used to maintain the local user database on a Samba server.</p>
<p><b><a href="/docs/linux/man/8-net/">net</a></b>(8)</p>
<p>The net command is the main administration tool for Samba member and standalone servers.</p>
<p><b><a href="/docs/linux/man/1-wbinfo/">wbinfo</a></b>(1)</p>
<p>wbinfo is a utility that retrieves and stores information related to winbind.</p>
<p><b><a href="/docs/linux/man/1-profiles/">profiles</a></b>(1)</p>
<p>profiles is a command-line utility that can be used to replace all occurrences of a certain SID with another SID.</p>
<p><b><a href="/docs/linux/man/1-log2pcap/">log2pcap</a></b>(1)</p>
<p>log2pcap is a utility for generating pcap trace files from Samba log files.</p>
<p><b><a href="/docs/linux/man/1-vfstest/">vfstest</a></b>(1)</p>
<p>vfstest is a utility that can be used to test vfs modules.</p>
<p><b><a href="/docs/linux/man/1-ntlm_auth/">ntlm_auth</a></b>(1)</p>
<p>ntlm_auth is a helper-utility for external programs wanting to do NTLM-authentication.</p>
<p><b><a href="/docs/linux/man/1-smbcquotas/">smbcquotas</a></b>(1)</p>
<p>smbcquotas is a tool to manage quotas on remote SMB servers.</p> <h2>COMPONENTS</h2>
<p>The Samba suite is made up of several components. Each component is described in a separate manual page. It is strongly recommended that you read the documentation that comes with Samba and the manual pages of those components that you use. If the manual pages and documents aren't clear enough then please visit https://devel.samba.org for information on how to file a bug report or submit a patch.</p>
<p>If you require help, visit the Samba webpage at https://www.samba.org/ and explore the many option available to you.</p> <h2>AVAILABILITY</h2>
<p>The Samba software suite is licensed under the GNU Public License(GPL). A copy of that license should have come with the package in the file COPYING. You are encouraged to distribute copies of the Samba suite, but please obey the terms of this license.</p>
<p>The latest version of the Samba suite can be obtained from https://download.samba.org/pub/samba/.</p>
<p>The Samba Wiki at https://wiki.samba.org has also a lot of useful information. On the Samba mailing list at https://lists.samba.org you can find a lot of information in the archives and you can subscribe to the samba list and ask for help or discuss things.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>CONTRIBUTIONS</h2>
<p>If you wish to contribute to the Samba project, then I suggest you join the Samba mailing list at https://lists.samba.org.</p>
<p>If you have patches to submit, visit https://devel.samba.org/ for information on how to do it properly. We prefer patches in git format-patch format.</p> <h2>CONTRIBUTORS</h2>
<p>Contributors to the project are now too numerous to mention here but all deserve the thanks of all Samba users. To see a full list, look at the change-log in the source package for the pre-CVS changes and at https://git.samba.org/ for the contributors to Samba post-GIT. GIT is the Open Source source code control system used by the Samba Team to develop Samba. The project would have been unmanageable without it.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
