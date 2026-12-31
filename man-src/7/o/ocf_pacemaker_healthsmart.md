---
title: "ocf_pacemaker_healthsmart(7)"
name: "ocf_pacemaker_healthsmart"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_healthsmart/"
description: "ocf_pacemaker_HealthSMART – SMART health status"
---

<p>ocf_pacemaker_HealthSMART – SMART health status</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_state=string] [OCF_RESKEY_drives=string] [OCF_RESKEY_devices=string] [OCF_RESKEY_temp_lower_limit=string] [OCF_RESKEY_temp_upper_limit=string] [OCF_RESKEY_temp_warning=string] [OCF_RESKEY_smartctl=string] [OCF_RESKEY_dampen=string]</p><p>HealthSMART [start | stop | monitor | meta-data | validate-all | reload-agent]</p><h2>DESCRIPTION</h2>
<p>System health agent that checks the S.M.A.R.T. status of the given drives and updates the #health-smart attribute.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_state</b> = string [/HealthSMART-.state]</p>
<p>State file</p><p>Location to store the resource state in.</p> <p><b>OCF_RESKEY_drives</b> = string [/dev/sda]</p>
<p>Drives to check</p><p>The drive(s) to check as a SPACE separated list. Enter the full path to the device, e.g. &quot;/dev/sda&quot;.</p> <p><b>OCF_RESKEY_devices</b> = string</p>
<p>Device types</p><p>The device type(s) to assume for the drive(s) being tested as a SPACE separated list.</p> <p><b>OCF_RESKEY_temp_lower_limit</b> = string [0]</p>
<p>Lower limit for the red smart attribute</p><p>Lower limit of the temperature in deg C of the drive(s). Below this limit the status of #health-smart will be red.</p> <p><b>OCF_RESKEY_temp_upper_limit</b> = string [60]</p>
<p>Upper limit for red smart attribute</p><p>Upper limit of the temperature if deg C of the drives(s). If the drive reports a temperature higher than this value the status of #health-smart will be red.</p> <p><b>OCF_RESKEY_temp_warning</b> = string [5]</p>
<p>Deg C below/above the upper limits for yellow smart attribute</p><p>Number of deg C below/above the upper/lower temp limits at which point the status of #health-smart will change to yellow.</p> <p><b>OCF_RESKEY_smartctl</b> = string [/usr/sbin/smartctl]</p>
<p>The path to the smartctl program</p><p>The path to the smartctl program, used for querying device health.</p> <p><b>OCF_RESKEY_dampen</b> = string [5s]</p>
<p>Dampening interval</p><p>The time to wait (dampening) for further changes to occur</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
