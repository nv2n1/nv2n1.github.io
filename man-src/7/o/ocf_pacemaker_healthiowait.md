---
title: "ocf_pacemaker_HealthIOWait(7)"
name: "ocf_pacemaker_healthiowait"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_healthiowait/"
description: "ocf_pacemaker_HealthIOWait – System health based on CPU iowait measurement"
---

<p>ocf_pacemaker_HealthIOWait – System health based on CPU iowait measurement</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_state=string] [OCF_RESKEY_yellow_limit=integer] [OCF_RESKEY_red_limit=integer] [OCF_RESKEY_dampening=string]</p><p>HealthIOWait [start | stop | monitor | reload-agent | meta-data | validate-all]</p><h2>DESCRIPTION</h2>
<p>System health agent that measures the CPU iowait via top and updates the #health-iowait attribute.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_state</b> = string [/health-iowait-.state]</p>
<p>State file</p><p>Location to store the resource state in.</p> <p><b>OCF_RESKEY_yellow_limit</b> = integer [10]</p>
<p>Upper limit for yellow health attribute</p><p>Upper limit of iowait percentage to switch the health attribute to yellow. I.e. the #health-iowait will go yellow if the %iowait of the CPU gets higher than 10%.</p> <p><b>OCF_RESKEY_red_limit</b> = integer [15]</p>
<p>Upper limit for red health attribute</p><p>Upper limit of iowait percentage to switch the health attribute to red. I.e. the #health-iowait will go red if the %iowait of the CPU get higher than 15%.</p> <p><b>OCF_RESKEY_dampening</b> = string [5s]</p>
<p>The time to wait (dampening) in seconds for further changes before writing</p><p>The time to wait (dampening) in seconds for further changes before writing</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
