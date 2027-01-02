---
title: "anc-describe-plan(1)"
name: "anc-describe-plan"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anc-describe-plan/"
description: "anc-describe-plan – describes available cloud server plans to build Cloud Servers with from the Atlantic.Net Cloud."
---

<p>anc-describe-plan - describes available cloud server plans to build Cloud Servers with from the Atlantic.Net Cloud.</p> <h2>DESCRIPTION</h2>
<p>anc-describe-plan This method enables the client to retrieve a list of available cloud server plans, narrow the listing down optionally by server platform (Windows, Linux, etc ), or get information about just one specific plan (e.g. G2.2GB).</p> <h2>SYNOPSIS</h2>
<p>anc-describe-plan [Format=[json|xml]] [plan_name=[Plan]] [platform=[linux|windows]]</p><p>INPUT</p><p>Format=[json|xml] The Format parameter will determine how the output of the action is formatted. You can format output results in JSON or XML. Default is JSON.</p><p>plan_name=[Plan] Determines the plan. A list of all avaiable plans can be obatined by calling describe plan without specifying a specific plan or platform.</p><p>platform=[linux|windows] Determines the platform type. Either windows or linux.</p><h2>SEE ALSO</h2>
<p>https://www.atlantic.net/docs/api</p>
 <h2>AUTHOR</h2>
<p>Atlantic.Net Cloud Team - cloudsupport@atlantic.net</p>
