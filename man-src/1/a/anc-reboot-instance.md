---
title: "anc-reboot-instance(1)"
name: "anc-reboot-instance"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-reboot-instance/"
description: "anc-reboot-instance – reboot a Cloud Server that is running on the Atlantic.Net Cloud."
---

<p>anc-reboot-instance - reboot a Cloud Server that is running on the Atlantic.Net Cloud.</p> <h2>DESCRIPTION</h2>
<p>anc-reboot-instance reboot a Cloud Server that is running on the Atlantic.Net Cloud.</p> <h2>SYNOPSIS</h2>
<p>anc-reboot-instance [Format=[json|xml]] InstanceId=[Server ID] [reboottype=[soft|hard]]</p><p>INPUT</p><p>Format=[json|xml] - output format in either JSON or XML. Default is JSON</p><p>InstanceId=[Server ID] - The InstanceId is the Server ID number obtained from the Manage Your Cloud Server web page.</p><p>reboottype=[soft|hard] - soft sends an ACPI event to server for a graceful shut down. hard immediately powers server off. Default is soft</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
