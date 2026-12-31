---
title: "ocf_pacemaker_stateful(7)"
name: "ocf_pacemaker_stateful"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_stateful/"
description: "ocf_pacemaker_Stateful – Example stateful resource agent"
---

<p>ocf_pacemaker_Stateful – Example stateful resource agent</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_state=string] [OCF_RESKEY_envfile=string] [OCF_RESKEY_notify_delay=string]</p><p>Stateful [start | stop | monitor | monitor | promote | demote | notify | meta-data | reload-agent | validate-all]</p><h2>DESCRIPTION</h2>
<p>This is an example resource agent that implements Promoted and Unpromoted roles</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_state</b> = string [/Stateful-.state]</p>
<p>State file</p><p>Location to store the resource state in</p> <p><b>OCF_RESKEY_envfile</b> = string []</p>
<p>Environment dump file</p><p>If this is set, the environment will be dumped to this file for every call.</p> <p><b>OCF_RESKEY_notify_delay</b> = string []</p>
<p>Notify delay in seconds</p><p>The notify action will sleep for this many seconds before returning, to simulate a long-running notify.</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
