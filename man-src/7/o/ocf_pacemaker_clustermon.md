---
title: "ocf_pacemaker_clustermon(7)"
name: "ocf_pacemaker_clustermon"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_clustermon/"
description: "ocf_pacemaker_ClusterMon – Runs crm_mon in the background, recording the cluster status to an HTML file"
---

<p>ocf_pacemaker_ClusterMon – Runs crm_mon in the background, recording the cluster status to an HTML file</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_user=string] [OCF_RESKEY_update=integer] [OCF_RESKEY_extra_options=string] [OCF_RESKEY_pidfile=string] [OCF_RESKEY_htmlfile=string]</p><p>ClusterMon [start | stop | monitor | meta-data | validate-all]</p><h2>DESCRIPTION</h2>
<p>This is a ClusterMon Resource Agent. It outputs current cluster status to the html.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_user</b> = string [root]</p>
<p>The user we want to run crm_mon as</p><p>The user we want to run crm_mon as</p> <p><b>OCF_RESKEY_update</b> = integer [15000]</p>
<p>Update interval in milliseconds</p><p>How frequently should we update the cluster status (in milliseconds). For compatibility with old documentation, values less than 1000 will be treated as seconds.</p> <p><b>OCF_RESKEY_extra_options</b> = string []</p>
<p>Extra options</p><p>Additional options to pass to crm_mon. Eg. -n -r</p> <p><b>OCF_RESKEY_pidfile</b> = string [/tmp/ClusterMon_.pid]</p>
<p>PID file</p><p>PID file location to ensure only one instance is running</p> <p><b>OCF_RESKEY_htmlfile</b> = string [/tmp/ClusterMon_.html]</p>
<p>HTML output</p><p>Location to write HTML output to.</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
