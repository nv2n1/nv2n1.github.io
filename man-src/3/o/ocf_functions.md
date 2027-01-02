---
title: "OCF_Functions(3)"
name: "ocf_functions"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocf_functions/"
description: "OCF_Functions – helper subroutines for OCF agent"
---

<p>OCF_Functions – helper subroutines for OCF agent</p> <h2>SYNOPSIS</h2>
<pre><code>  use FindBin;
  use lib "$FindBin::RealBin/../../lib/heartbeat/";
  
  use OCF_Functions;</code></pre><h2>DESCRIPTION</h2>
<p>This module has been ported from the ocf-shellfuncs shell script of the resource-agents project. See &lt;https://github.com/ClusterLabs/resource-agents/&gt;.</p> <h2>VARIABLE</h2>
<p>The only variable exported by this module is &quot;__OCF_ACTION&quot;.</p> <h2>SUBROUTINES</h2>
<p>Here are the subroutines ported from ocf-shellfuncs and exported by this module:</p>
<dl> 
<dt>ha_debug</dt> 
 
<dt>ha_log</dt> 
 
<dt>hadate</dt> 
 
<dt>ocf_is_clone</dt> 
 
<dt>ocf_is_ms</dt> 
 
<dt>ocf_is_probe</dt> 
 
<dt>ocf_is_root</dt> 
 
<dt>ocf_is_true</dt> 
 
<dt>ocf_is_ver</dt> 
 
<dt>ocf_local_nodename</dt> 
 
<dt>ocf_log</dt> 
 
<dt>ocf_exit_reason</dt> 
 
<dt>ocf_maybe_random</dt> 
 
<dt>ocf_ver2num</dt> 
 
<dt>ocf_ver_complete_level</dt> 
 
<dt>ocf_ver_level</dt> 
 
<dt>ocf_version_cmp</dt> 
 
<dt>set_logtag</dt> 

</dl>
<p>Here are the subroutines only existing in the perl module but not in the ocf-shellfuncs script:</p>
<dl> 
<dt>ocf_notify_env</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016: Jehan-Guillaume de Rorthais and Mael Rimbault.</p>
<p>Licensed under the PostgreSQL License.</p>
