---
title: "UserList(5)"
name: "userlist"
section: "5"
letter: "u"
url: "/docs/linux/man/5-userlist/"
description: "UserList – Defines privileged administrators"
---

<p>UserList – Defines privileged administrators</p> <h2>DESCRIPTION</h2>
<p>The <i>UserList</i> file lists the AFS usernames of the system administrators authorized to issue privileged <b>bos</b>, <b>vos</b>, and <b>backup</b> commands that affect the local server machine or the volumes housed on it. It must reside in the <i>/etc/openafs/server</i> directory on every server machine.</p>
<p>Although the <i>UserList</i> file is in ASCII format, do not use a text editor to alter it. Instead always use the appropriate commands from the <b>bos</b> command suite:</p>
<ul> <li>The <b>bos adduser</b> command to add a user to the file.</li> <li>The <b>bos listusers</b> command to display the contents of the file.</li> <li>The <b>bos removeuser</b> command to remove a user from the file.</li>
</ul>
<p>Although it is theoretically possible to list different administrators in the <i>UserList</i> files on different server machines, doing so can cause unanticipated authorization failures and is not recommended. In cells that use the Update Server to distribute the contents of the <i>/etc/openafs/server</i> directory, it is customary to edit only the copy of the file stored on the system control machine. Otherwise, edit the file on each server machine individually.</p> <h2>SEE ALSO</h2>
<p><b>bos_adduser</b>(8), <b>bos_listusers</b>(8), <b>bos_removeuser</b>(8), <b>upclient</b>(8), <b>upserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
