---
title: "lamgrow(1)"
name: "lamgrow"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamgrow/"
description: "lamgrow – Extend a LAM multicomputer."
---

<p>lamgrow – Extend a LAM multicomputer.</p> <h2>SYNOPSIS</h2>
<pre><code>lamgrow [-hvd] [-cpu num] [-n nodeid] [-no-schedule] [-ssi key value] hostname</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-cpu num</b></dt> 
<dd>Indicate how many CPUs are available to LAM on the new node.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging output. This implies -v.</dd> 
<dt><b>-h</b></dt> 
<dd>Print useful information on this command.</dd> 
<dt><b>-n nodeid</b></dt> 
<dd>Assign this ID to the new node.</dd> 
<dt><b>-no-schedule</b></dt> 
<dd>Indicate that C and N expansion in <i>mpirun</i> and <i>lamexec</i> should not schedule on this node.</dd> 
<dt><b>-ssi key value</b></dt> 
<dd>Send arguments to various SSI modules. See the &quot;SSI&quot; section, below.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>hostname</b></dt> 
<dd>Extend LAM with this host.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>An existing LAM universe, initiated by lamboot(1), can be enlarged to include more nodes with <i>lamgrow</i>. One new node is added for each invocation. At a minimum, the host name that will run the new node is given on the command line. If a different userid is required to access the host, it is specified with the appropriate boot SSI options (see lamssi_boot(7)).</p>
<p>The new node can be assigned any unused, non-negative identifier. If no identifier is specified, the highest node identifier in the current LAM universe plus one is used. Note that lamboot(1) always assigns node identifiers consecutively from 0.</p>
<p><i>lamgrow</i> can be run from any node in the current LAM universe. Specifically -- it cannot be run from the intended new host. Two invocations of <i>lamgrow</i> should not run concurrently, and the command attempts to detect this situation. The name of the host specified in <i>lamgrow</i> should not be the one which is already present in the user's LAM universe and the command attempts to detect this situation too.</p>
<p>Resource managers will be the most common user of <i>lamgrow</i>. When hosts become idle and a user has expressed a desire to the manager that extra cycles should be exploited, the manager could invoke <i>lamgrow</i> and then launch the specified application process(es) on the new node.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>lamgrow -v newhost</dt> 
<dd>Start LAM on newhost and add it to the existing LAM universe. Choose the next available node identifier and report about important steps as they are done.</dd> 
<dt>lamgrow -n 30 newhost</dt> 
<dd>Start LAM on newhost with node ID 30 and add it to the existing LAM universe. Operate silently.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>laminstalldir/etc/lam-conf.lamd</dt> 
<dd>default configuration file for LAM nodes, where &quot;laminstalldir&quot; is the directory where LAM/MPI was installed.</dd>
</dl> <h2>BUGS</h2>
<p>It is not currently possible to specify a configuration file other than lam-conf.lamd on the remote node, even though this is possible with <i>lamboot</i>.</p> <h2>SEE ALSO</h2>
<p>lamboot(1), lamhalt(1), hboot(1), lamwipe(1), tkill(1), bhost(5), conf(5), lamssi_boot(7)</p>
