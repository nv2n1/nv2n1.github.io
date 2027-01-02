---
title: "anc-list-public-ips(1)"
name: "anc-list-public-ips"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-list-public-ips/"
description: "anc-list-public-ips – retreive details of the additional public IP addresses reserved on your account."
---

<p>anc-list-public-ips - retreive details of the additional public IP addresses reserved on your account.</p> <h2>DESCRIPTION</h2>
<p>anc-list-public-ips retreives details of the additional public IP addressess you have reserved on your account. The client can then assign the public IP addresses to a Cloud Server.</p> <h2>SYNOPSIS</h2>
<p>anc-list-public-ips Format=[json|xml] [location=[cloud location]] [ip_address=[ip address]]</p><p>INPUT</p><p>Format=[json|xml] - The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is json.</p><p>location=[cloud location] - Allows for limiting the results to a specified location. Valid values can be determined by referencing the location_code values as returned by the list-locations method. This is optional.</p><p>ip_address=[ip address] - Allows for limiting the results to a specified pubic IP address. This is optional.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
