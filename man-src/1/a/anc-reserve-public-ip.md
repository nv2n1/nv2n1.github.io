---
title: "anc-reserve-public-ip(1)"
name: "anc-reserve-public-ip"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-reserve-public-ip/"
description: "anc-reserve-public-ip – reserve one or more additional public IP addresses for use."
---

<p>anc-reserve-public-ip - reserve one or more additional public IP addresses for use.</p> <h2>DESCRIPTION</h2>
<p>anc-reserve-public-ip reserves one or more additional public IP addresses for use in a specified location. The client can then assign a reserved public IP to a Cloud Server.</p> <h2>SYNOPSIS</h2>
<p>anc-reserve-public-ip Format=[json|xml] location=[cloud location] [qty=[quantity]]</p><p>INPUT</p><p>Format=[json|xml] - The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is json.</p><p>location=[cloud location] - The location where you wish to reserve the IP. Valid values can be determined by referencing the location_code values as returned by the list-locations method.</p><p>qty=[quantity] - The quantity of additional Public IPs you wish to reserve. This is optional.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
