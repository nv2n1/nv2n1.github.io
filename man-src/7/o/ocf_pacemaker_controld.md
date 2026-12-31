---
title: "ocf_pacemaker_controld(7)"
name: "ocf_pacemaker_controld"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_controld/"
description: "ocf_pacemaker_controld – DLM Agent for cluster file systems"
---

<p>ocf_pacemaker_controld – DLM Agent for cluster file systems</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_args=string] [OCF_RESKEY_daemon=string] [OCF_RESKEY_allow_stonith_disabled=string]</p><p>controld [start | stop | monitor | meta-data | validate-all]</p><h2>DESCRIPTION</h2>
<p>This Resource Agent can control the dlm_controld services needed by cluster-aware file systems. It assumes that dlm_controld is in your default PATH. In most cases, it should be run as an anonymous clone.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_args</b> = string [-s 0]</p>
<p>DLM Options</p><p>Any additional options to start the dlm_controld service with</p> <p><b>OCF_RESKEY_daemon</b> = string [dlm_controld]</p>
<p>The daemon to start</p><p>The daemon to start - supports dlm_controld</p> <p><b>OCF_RESKEY_allow_stonith_disabled</b> = string [false]</p>
<p>Allow start-up even without STONITH/fencing</p><p>Allow DLM start-up even if STONITH/fencing is disabled in the cluster. Setting this option to true will cause cluster malfunction and hangs on fail-over for DLM clients that require fencing (such as GFS2, OCFS2, and cLVM2). This option is advanced use only.</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
