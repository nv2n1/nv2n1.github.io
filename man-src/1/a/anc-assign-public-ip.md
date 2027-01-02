---
title: "anc-assign-public-ip(1)"
name: "anc-assign-public-ip"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-assign-public-ip/"
description: "anc-assign-public-ip – assign one or more public IP addresses to a Cloud Server."
---

<p>anc-assign-public-ip - assign one or more public IP addresses to a Cloud Server.</p> <h2>DESCRIPTION</h2>
<p>anc-assign-public-ip assigns one or more public IP addresses to a Cloud Server.</p> <h2>SYNOPSIS</h2>
<p>anc-assign-public-ip Format=[json|xml] ip_address=[ip_address] instanceid=[id of server]</p><p>INPUT</p><p>Format=[json|xml] - The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is json.</p><p>ip_address=[ip_address] - The IP address you wish to release from your account. You can supply multiple IP addresses separated by a comma with no spaces.</p><p>instanceid==[id of server] - The instanceid of the Cloud Server you wish to assign the IP address to.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
