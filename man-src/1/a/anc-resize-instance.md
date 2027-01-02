---
title: "anc-resize-instance(1)"
name: "anc-resize-instance"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-resize-instance/"
description: "anc-resize-instance – resize a Cloud Server to a larger plan size."
---

<p>anc-resize-instance - resize a Cloud Server to a larger plan size.</p> <h2>DESCRIPTION</h2>
<p>anc-resize-instance resizes a Cloud Server to a larger plan size.</p> <h2>SYNOPSIS</h2>
<p>anc-resize-instance Format=[json|xml] instanceid=[id of server] planname=[cloud server plan]</p><p>INPUT</p><p>Format=[json|xml] - The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is json.</p><p>instanceid=[id of server] - The instanceid of the Cloud Server you wish to resize. This information can be obtained by calling List Instances and choosing the desired value based on the field InstanceId.</p><p>planname=[cloud server plan] - Plan type for the Cloud Server. (e.g. G2.8GB). The plan must be a plan with a larger amount of disk space than the current plan of the Cloud Server. The available plans can be obtained by calling anc-describe-plan.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
