---
title: "ocf_pacemaker_healthcpu(7)"
name: "ocf_pacemaker_healthcpu"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_healthcpu/"
description: "ocf_pacemaker_HealthCPU – System health CPU usage"
---

<p>ocf_pacemaker_HealthCPU – System health CPU usage</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_state=string] [OCF_RESKEY_yellow_limit=string] [OCF_RESKEY_red_limit=string] [OCF_RESKEY_dampening=string]</p><p>HealthCPU [start | stop | monitor | reload-agent | meta-data | validate-all]</p><h2>DESCRIPTION</h2>
<p>System health agent that measures the CPU idling and updates the #health-cpu attribute.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_state</b> = string [/health-cpu-.state]</p>
<p>State file</p><p>Location to store the resource state in.</p> <p><b>OCF_RESKEY_yellow_limit</b> = string [50]</p>
<p>Lower limit for yellow health attribute</p><p>Lower (!) limit of idle percentage to switch the health attribute to yellow. I.e. the #health-cpu will go yellow if the %idle of the CPU falls below 50%.</p> <p><b>OCF_RESKEY_red_limit</b> = string [10]</p>
<p>Lower limit for red health attribute</p><p>Lower (!) limit of idle percentage to switch the health attribute to red. I.e. the #health-cpu will go red if the %idle of the CPU falls below 10%.</p> <p><b>OCF_RESKEY_dampening</b> = string [30s]</p>
<p>The time to wait (dampening) in seconds for further changes before writing</p><p>The time to wait (dampening) in seconds for further changes before writing</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
