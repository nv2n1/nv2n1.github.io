---
title: "anc-reprovision-instance(1)"
name: "anc-reprovision-instance"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-reprovision-instance/"
description: "anc-reprovision-instance – reprovision (rebuild) a Cloud Server with the same or different specifications."
---

<p>anc-reprovision-instance - reprovision (rebuild) a Cloud Server with the same or different specifications.</p> <h2>DESCRIPTION</h2>
<p>anc-reprovision-instance reprovisions (rebuild) a Cloud Server with the same or different specifications.</p> <h2>SYNOPSIS</h2>
<p>anc-reprovsion-instance Format=[json|xml] instanceid=[id of server] planname=[cloud server plan] imageid=[id of image]</p><p>INPUT</p><p>Format=[json|xml] - The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is json.</p><p>instanceid=[id of server] - The instanceid of the Cloud Server you wish to assign the IP address to.</p><p>planname=[cloud server plan] - Plan type for the Cloud Server. (e.g. G2.8GB). The available plans can be obtained by calling anc-describe-plan.</p><p>imageid=[id of image] - The identification string of the system image you wish to use to create the new Cloud Server. The available images can be obtained by calling anc-describe-image.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
