---
title: "ganesha-rados-grace(8)"
name: "ganesha-rados-grace"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha-rados-grace/"
description: "ganesha-rados-grace – manipulate the shared grace management database"
---

<p>ganesha-rados-grace – manipulate the shared grace management database</p> <h2>SYNOPSIS</h2>
<pre><code>ganesha-rados-grace [ --cephconf /path/to/ceph.conf ] [--ns namespace] [ --oid obj_id ] [ --pool pool_id ] [ --userid cephuser ] dump|add|start|join|lift|remove|enforce|noenforce|member [ nodeid ... ]</code></pre><h2>DESCRIPTION</h2>
<p>This tool allows the administrator to directly manipulate the database used by the rados_cluster recovery backend. Cluster nodes use that database to indicate their current state in order to coordinate a cluster-wide grace period.</p>
<p>The first argument should be a command to execute against the database. Any remaining arguments represent the nodeids of nodes in the cluster that should be acted upon.</p>
<p>Most commands will just fail if the grace database is not present. The exception to this rule is the <b>add</b> command which will create the pool, database and namespace if they do not already exist.</p>
<p>Note that this program does not consult ganesha.conf. If you use non-default values for <b>ceph_conf</b>, <b>userid</b>, <b>grace_oid</b>, <b>namespace</b> or <b>pool</b> in your RADOS_KV config block, then they will need to passed in via command-line options.</p> <h2>OPTIONS</h2>
<p><b>--cephconf</b></p>
<p>Specify the ceph.conf configuration that should be used (default is to use the normal search path to find one)</p>
<p><b>--ns</b></p>
<p>Set the RADOS namespace to use within the pool (default is NULL)</p>
<p><b>--oid</b></p>
<p>Set the object id of the grace database RADOS object (default is &quot;grace&quot;)</p>
<p><b>--pool</b></p>
<p>Set the RADOS poolid in which the grace database object resides (default is &quot;nfs-ganesha&quot;)</p>
<p><b>--userid</b></p>
<p>Set the cephx user ID to use when contacting the cluster (default is NULL)</p> <h2>COMMANDS</h2>
<p><b>dump</b></p>
<p>Dump the current status of the grace period database to stdout. This will show the current and recovery epoch serial numbers, as well as a list of hosts currently in the cluster and what flags they have set in their individual records.</p>
<p><b>add</b></p>
<p>Add the specified hosts to the cluster. This must be done before the given hosts can take part in the cluster. Attempts to modify the database by cluster hosts that have not yet been added will generally fail. New hosts are added with the enforcing flag set, as they are unable to hand out new state until their own grace period has been lifted.</p>
<p><b>start</b></p>
<p>Start a new grace period. This will begin a new grace period in the cluster if one is not already active and set the record for the listed cluster hosts as both needing a grace period and enforcing the grace period. If a grace period is already active, then this is equivalent to <b>join</b>.</p>
<p><b>join</b></p>
<p>Attempt to join an existing grace period. This works like <b>start</b>, but only if there is already an existing grace period in force.</p>
<p><b>lift</b></p>
<p>Attempt to lift the current grace period. This will clear the need grace flags for the listed hosts. If there are no more hosts in the cluster that require a grace period, then it will be fully lifted and the cluster will transition to normal operations.</p>
<p><b>remove</b></p>
<p>Remove one or more existing hosts from the cluster. This will remove the listed hosts from the grace database, possibly lifting the current grace period if there are no more hosts that need one.</p>
<p><b>enforce</b></p>
<p>Set the flag for the given hosts that indicates that they are currently enforcing the grace period; not allowing the acquisition of new state by clients.</p>
<p><b>noenforce</b></p>
<p>Clear the enforcing flag for the given hosts, meaning that those hosts are now allowing clients to acquire new state.</p>
<p><b>member</b></p>
<p>Test whether the given hosts are members of the cluster. Returns an error if any of the hosts are not present in the grace db omap.</p> <h2>FLAGS</h2>
<p>When the <b>dump</b> command is issued, ganesha-rados-grace will display a list of all of the nodes in the grace database, and any flags they have set. The flags are as follows:</p>
<p><b>E (Enforcing)</b></p>
<p>The node is currently enforcing the grace period by rejecting requests from clients to acquire new state.</p>
<p><b>N (Need Grace)</b></p>
<p>The node currently requires a grace period. Generally, this means that the node has clients that need to perform recovery.</p> <h2>NODEID ASSIGNMENT</h2>
<p>Each running ganesha daemon requires a <b>nodeid</b> string that is unique within the cluster. This can be any value as ganesha treats it as an opaque string. By default, the ganesha daemon will use the hostname of the node where it is running.</p>
<p>This may not be suitable when running under certain HA clustering infrastructure, so it's generally recommended to manually assign nodeid values to the hosts in the <b>RADOS_KV</b> config block of <b>ganesha.conf</b>.</p> <h2>GANESHA CONFIGURATION</h2>
<p>The ganesha daemon will need to be configured with the RecoveryBackend set to <b>rados_cluster</b>. If you use a non-default pool, namespace or oid, nodeid then those values will need to be set accordingly in the <b>RADOS_KV</b> config block as well.</p> <h2>STARTING A NEW CLUSTER</h2>
<p>First, add the given cluster nodes to the grace database. Assuming that the nodes in our cluster will have nodeids ganesha-1 through ganesha-3:</p>
<p><b>ganesha-rados-grace add ganesha-1 ganesha-2 ganesha-3</b></p>
<p>Once this is done, you can start the daemons on each host and they will coordinate to start and lift the grace periods as-needed.</p> <h2>ADDING NODES TO A RUNNING CLUSTER</h2>
<p>After this point, new nodes can then be added to the cluster as needed using the <b>add</b> command:</p>
<p><b>ganesha-rados-grace add ganesha-4</b></p>
<p>After the node has been added, ganesha.nfsd can then be started. It will then request a new grace period as-needed.</p> <h2>REMOVING A NODE FROM THE CLUSTER</h2>
<p>To remove a node from the cluster, first unmount any clients that have that node mounted (possibly moving them to other servers). Then execute the remove command with the nodeids to be removed from the cluster. For example:</p>
<p><b>ganesha-rados-grace remove ganesha-4</b></p>
<p>This will remove the ganesha-4's record from the database, and possibly lift the current grace period if one is active and it was the last one to need it.</p>
