---
title: "OCF_Directories(3)"
name: "ocf_directories"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocf_directories/"
description: "OCF_Directories – Binaries and binary options for use in Resource Agents"
---

<p>OCF_Directories – Binaries and binary options for use in Resource Agents</p> <h2>SYNOPSIS</h2>
<pre><code>  use FindBin;
  use lib "$FindBin::RealBin/../../lib/heartbeat/";
  
  use OCF_Directories;</code></pre><h2>DESCRIPTION</h2>
<p>This module has been ported from the ocf-directories shell script of the resource-agents project. See &lt;https://github.com/ClusterLabs/resource-agents/&gt;.</p> <h2>VARIABLES</h2>
<p>Here are the variables exported by this module:</p>
<dl> 
<dt>$INITDIR</dt> 
 
<dt>$HA_DIR</dt> 
 
<dt>$HA_RCDIR</dt> 
 
<dt>$HA_CONFDIR</dt> 
 
<dt>$HA_CF</dt> 
 
<dt>$HA_VARLIB</dt> 
 
<dt>$HA_RSCTMP</dt> 
 
<dt>$HA_RSCTMP_OLD</dt> 
 
<dt>$HA_FIFO</dt> 
 
<dt>$HA_BIN</dt> 
 
<dt>$HA_SBIN_DIR</dt> 
 
<dt>$HA_DATEFMT</dt> 
 
<dt>$HA_DEBUGLOG</dt> 
 
<dt>$HA_RESOURCEDIR</dt> 
 
<dt>$HA_DOCDIR</dt> 
 
<dt>$__SCRIPT_NAME</dt> 
 
<dt>$HA_VARRUN</dt> 
 
<dt>$HA_VARLOCK</dt> 
 
<dt>$ocf_prefix</dt> 
 
<dt>$ocf_exec_prefix</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016: Jehan-Guillaume de Rorthais and Mael Rimbault.</p>
<p>Licensed under the PostgreSQL License.</p>
