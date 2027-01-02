---
title: "anc-power-on-instance(1)"
name: "anc-power-on-instance"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-power-on-instance/"
description: "anc-power-on-instance – power on a specific cloud server or multiple cloud servers at one time."
---

<p>anc-power-on-instance - power on a specific cloud server or multiple cloud servers at one time.</p> <h2>DESCRIPTION</h2>
<p>anc-power-on-instance powers on a specific cloud server or multiple cloud servers at one time.</p> <h2>SYNOPSIS</h2>
<p>anc-power-on-instance Format=[json|xml] instanceid=[server id]</p><p>INPUT</p><p>Format=[json|xml] - The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is json.</p><p>instanceid=[server id] - The server id of the Cloud Server you are trying to power on. This information can be obtained by calling List Instances and choosing the desired value based on the field InstanceId. You can chain instanceid by specifying them like instanceid_1=86&amp;instanceid_2=87. This will let you power on multiple servers at once.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
