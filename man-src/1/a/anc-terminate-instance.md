---
title: "anc-terminate-instance(1)"
name: "anc-terminate-instance"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-terminate-instance/"
description: "anc-terminate-instance – permanently delete a Cloud Server running on the Atlantic.Net Cloud."
---

<p>anc-terminate-instance - permanently delete a Cloud Server running on the Atlantic.Net Cloud.</p> <h2>DESCRIPTION</h2>
<p>anc-terminate-instance permanently delete a Cloud Server running on the Atlantic.Net Cloud.</p> <h2>SYNOPSIS</h2>
<p>anc-terminate-instance Format=[json|xml] InstanceId_1=[Server ID] [InstanceId_2=[Server ID]] [InstanceId_N=[Server ID]] ...</p><p>INPUT</p><p>Format=[json|xml] - output format in either JSON or XML. Default is json.</p><p>InstanceId_N=[Server ID] - The server id of the Cloud Server you want to remove. This information can be obtained by calling anc-list-instances and choosing the desired value based on the field InstanceId. You can combine multiple InstanceIds in one API call to delete multiple servers using one API call.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
