---
title: "OCF_ReturnCodes(3)"
name: "ocf_returncodes"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocf_returncodes/"
description: "OCF_ReturnCodes – Common varibales for the OCF Resource Agents supplied by heartbeat."
---

<p>OCF_ReturnCodes – Common varibales for the OCF Resource Agents supplied by heartbeat.</p> <h2>SYNOPSIS</h2>
<pre><code>  use FindBin;
  use lib "$FindBin::RealBin/../../lib/heartbeat/";
  
  use OCF_ReturnCodes;</code></pre><h2>DESCRIPTION</h2>
<p>This module has been ported from the ocf-retrurncodes shell script of the resource-agents project. See &lt;https://github.com/ClusterLabs/resource-agents/&gt;.</p> <h2>VARIABLES</h2>
<p>Here are the variables exported by this module:</p>
<dl> 
<dt>$OCF_SUCCESS</dt> 
 
<dt>$OCF_ERR_GENERIC</dt> 
 
<dt>$OCF_ERR_ARGS</dt> 
 
<dt>$OCF_ERR_UNIMPLEMENTED</dt> 
 
<dt>$OCF_ERR_PERM</dt> 
 
<dt>$OCF_ERR_INSTALLED</dt> 
 
<dt>$OCF_ERR_CONFIGURED</dt> 
 
<dt>$OCF_NOT_RUNNING</dt> 
 
<dt>$OCF_RUNNING_MASTER</dt> 
 
<dt>$OCF_FAILED_MASTER</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016: Jehan-Guillaume de Rorthais and Mael Rimbault.</p>
<p>Licensed under the PostgreSQL License.</p>
