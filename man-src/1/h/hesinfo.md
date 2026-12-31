---

title: "hesinfo(1)"
name: "hesinfo"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hesinfo/"
description: "hesinfo – find out what is stored in the Hesiod database"
---

<p>hesinfo – find out what is stored in the Hesiod database</p> <h2>SYNOPSIS</h2>
<pre><code>hesinfo [-bl] HesiodName HesiodNameType</code></pre><h2>DESCRIPTION</h2>
<p><i>hesinfo</i> takes two arguments, a name to be resolved and a string, known as a HesiodNameType. It then prints the information returned by the Hesiod nameserver.</p>
<p>The value returned by <b>hesinfo</b> is of the type <i>HesiodNameType.</i></p>
<p><i>hesinfo</i> understands the following options:</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>Selects long format.</dd> 
<dt><b>-b</b></dt> 
<dd>Prints the fully-qualified string passed to the nameserver.  </dd>
</dl> <h3>VALID Hesiod_Names</h3>
<p>The following types of identifiers may be used in the <i>HesiodName</i> argument to <b>hesinfo.</b> These values will be resolved by accessing the <b>hesiod</b> database.</p>

<dl> 
<dt><b>&lt;username&gt;</b></dt> 
<dd>the 8-character-or-less string used to identify users or classes (e.g. joeuser, root, 1.00, etc). Used with the <i>Hesiod_Name_Types</i> <b>passwd,</b> <b>pobox,</b> and <b>filsys.</b>   </dd> 
<dt><b>&lt;uid&gt;</b></dt> 
<dd>the id number assigned to a user.  </dd> 
<dt><b>&lt;groupid&gt;</b></dt> 
<dd>the id number assigned to a group.  </dd> 
<dt><b>&lt;groupname&gt;</b></dt> 
<dd>a name identifying a unique group.  </dd> 
<dt><b>&lt;file-system-name&gt;</b></dt> 
<dd>the name of an athena file system.  </dd> 
<dt><b>&lt;rvd server&gt;:&lt;pack&gt;</b></dt> 
<dd>the name of an rvd's server and pack seperated by a colon.  </dd> 
<dt><b>&lt;nfs server&gt;:&lt;partition&gt;</b></dt> 
<dd>the name of an nfs server and its partition seperated by a colon.  </dd> 
<dt><b>&lt;workstation-name&gt;</b></dt> 
<dd>the machine name of an Athena workstation (e.g. E40-343-3).  </dd> 
<dt><b>&lt;service-name&gt;</b></dt> 
<dd>name of an Athena service (e.g. Zephyr).  </dd> 
<dt><b>&lt;service-type&gt;</b></dt> 
<dd>name of Unix service (valid entries are defined in /etc/services).  </dd> 
<dt><b>&lt;printer-name&gt;</b></dt> 
<dd>name of a printer.  </dd> 
<dt><b>&lt;printer-cluster-name&gt;</b></dt> 
<dd>name of an Athena print cluster.  </dd> 
<dt><b>&lt;foo&gt;</b></dt> 
<dd>some <b>hesinfo</b> calls (e.g. <b>prclusterlist</b> ) do not require a specific <i>HesiodName</i> argument. However, you must include a dummy string (e.g. 'foo') for <b>hesinfo</b> <br/> to work properly.     </dd>
</dl> <h3>VALID Hesiod_Name_Types</h3>
<p>The following symbols are valid substitutions for the <i>HesiodNameType</i> argument to <b>hesinfo.</b></p>

<dl> 
<dt><b> passwd</b></dt> 
<dd>returns string suitable for inclusion in <i>/etc/passwd,</i> searching with <b>&lt;username&gt;.</b>  </dd> 
<dt><b> pobox</b></dt> 
<dd>returns information on the pobox assigned to the user specified by <i>HesiodName,</i> searching with <b>&lt;username&gt;.</b>   </dd> 
<dt><b> uid</b></dt> 
<dd>returns string suitable for inclusion in <i>/etc/passwd,</i> searching with <b>&lt;uid&gt;.</b>  </dd> 
<dt><b> gid</b></dt> 
<dd>returns string suitable for inclusion in <i>/etc/group,</i> searching with <b>&lt;groupid&gt;.</b>  </dd> 
<dt><b> group</b></dt> 
<dd>returns string suitable for inclusion in <i>/etc/group,</i> searching with <b>&lt;groupname&gt;.</b>  </dd> 
<dt><b> grplist</b></dt> 
<dd>returns subgroups included in superset defined by <b>&lt;groupname&gt;.</b>  </dd> 
<dt><b> filsys</b></dt> 
<dd>returns file system type, export point, server, mount mode, and import point for the following valid <i>HesiodNames</i> (see above) <b>- &lt;file system name&gt;, &lt;username&gt;, &lt;rvd server&gt;:&lt;pack&gt;,</b> <b>and &lt;nfs server&gt;:&lt;partition&gt;</b>  </dd> 
<dt><b> cluster</b></dt> 
<dd>returns information about the local cluster the workstation, specified by <b>&lt;workstation name&gt;.</b> Included is information about the local file and print servers. This information is accesses by <b>clusterinfo</b> at boot time.  </dd> 
<dt><b> sloc</b></dt> 
<dd>returns network name of service host for <b>&lt;service-name&gt;.</b>  </dd> 
<dt><b> service</b></dt> 
<dd>returns Internet protocol type and protocol service port for <b>&lt;service-type&gt;.</b>  </dd> 
<dt><b> pcap</b></dt> 
<dd>returns a valid entry for /etc/printcap for <b>&lt;printer-name&gt;.</b>  </dd> 
<dt><b> prcluserlist</b></dt> 
<dd>returns a list of print clusters.  </dd> 
<dt><b> prcluster</b></dt> 
<dd>returns a list of printers in a cluster specified by <b>&lt;printer-cluster-name&gt;.</b>  </dd>
</dl> <h2>FILES</h2>
<p>/etc/athena/hesiod.conf</p> <h2>SEE ALSO</h2>
<p>`Hesiod - Project Athena Technical Plan -- Name Service', <a href="/docs/linux/man/8-named/">named</a>(8), <a href="/docs/linux/man/3-hesiod/">hesiod</a>(3)</p> <h2>AUTHOR</h2>
<p>Steve Dyer, IBM/Project Athena <br/> Copyright 1987, 1988, 1996 by the Massachusetts Institute of Technology.</p>
