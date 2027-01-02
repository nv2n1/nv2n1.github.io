---
title: "smcr(8)"
name: "smcr"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcr/"
description: "smcr – Print information about SMC-R link groups, links and devices"
---

<p>smcr – Print information about SMC-R link groups, links and devices</p>
 <h2>SYNOPSIS</h2>
<p>smcr [ OPTIONS ] OBJECT { COMMAND | help }</p><p>OBJECT := { info | linkgroup | device | stats | ueid }</p><p>OPTIONS := { -v[ersion] | -a[bsolute] | -d[etails] | -dd[etails] }</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>,<b> -version</b></dt> 
<dd>Print the version of the <b>smcr</b> utility and exit.  </dd> 
<dt><b>-a</b>,<b> -absolute</b></dt> 
<dd>Print absolute statistic value (valid only for stats).  </dd> 
<dt><b>-d</b>,<b> -details</b></dt> 
<dd>Print detailed information.  </dd> 
<dt><b>-dd</b>,<b> -ddetails</b></dt> 
<dd>Print more detailed information.  </dd>
</dl> <h2>SMCR - COMMAND SYNTAX</h2> <h3><i>OBJECT</i></h3>
<dl> 
<dt><b>device</b></dt> 
<dd>One or more SMC-R devices.  </dd> 
<dt><b>info</b></dt> 
<dd>Generic SMC information.  </dd> 
<dt><b>linkgroup</b></dt> 
<dd>One or more SMC-R link groups or links.  </dd> 
<dt><b>stats</b></dt> 
<dd>SMC-R statistics.  </dd> 
<dt><b>ueid</b></dt> 
<dd>Work with User defined Enterprise IDs (UEID).  </dd>
</dl>
<p>The names of all objects can be abbreviated down to a unique stem. For example <b>device</b> can be abbreviated to <b>dev</b> or just <b>d.</b> For more information about individual objects see the man pages in <b>SEE ALSO</b> section.</p>
 <h3><i>COMMAND</i></h3>
<p>Specifies the action to perform on the object. The set of possible actions depends on the object type. For most objects you can specify the <b> show </b>or<b> link-show</b> command. Use the <b>help</b> command for an object to print information about the available actions and the specific syntax for that object.</p>
<p>If no command is given, a default command is assumed.</p>
 <h2>RETURN CODES</h2>
<p>Successful <i>smcr</i> commands return 0 and display the requested link group, link or device information. If an error occurs, <i>smcr</i> writes a message to stderr and completes with a return code other than 0. Possible error messages to stderr in case of non-zero return code:</p>
<dl> 
<dt><b>SMC module not loaded</b></dt> 
<dd>Either kernel is not supporting the <i>smcr</i> tool or the smc kernel module is not loaded.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>af_smc</b>(7), <b>smcd</b>(8), <b>smcr</b>(8), <b>smcr-device</b>(8), <b>smcr-info</b>(8), <b>smcr-linkgroup</b>(8) <b>smcr-stats</b>(8), <b>smcr-ueid</b>(8)</p>
