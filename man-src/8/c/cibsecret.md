---
title: "cibsecret(8)"
name: "cibsecret"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cibsecret/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>DESCRIPTION</h2>
<p>cibsecret - manage sensitive information in Pacemaker CIB</p> <h3>Usage:</h3>
<dl> 
 
<dd>cibsecret [&lt;options&gt;] &lt;command&gt; [&lt;parameters&gt;]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this message, then exit</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information, then exit</dd> 
<dt><b>-C</b></dt> 
<dd>Don't read or write the CIB</dd>
</dl> <h3>Commands and their parameters:</h3>
<dl> 
 
<dd>set &lt;resource-id&gt; &lt;resource-parameter&gt; &lt;value&gt;</dd> 
 
<dd>Set the value of a sensitive resource parameter.</dd> 
 
<dd>get &lt;resource-id&gt; &lt;resource-parameter&gt;</dd> 
 
<dd>Display the locally stored value of a sensitive resource parameter.</dd> 
 
<dd>check &lt;resource-id&gt; &lt;resource-parameter&gt;</dd> 
 
<dd>Verify that the locally stored value of a sensitive resource parameter matches its locally stored MD5 hash.</dd> 
 
<dd>stash &lt;resource-id&gt; &lt;resource-parameter&gt;</dd> 
 
<dd>Make a non-sensitive resource parameter that is already in the CIB sensitive (move its value to a locally stored and protected file). This may not be used with <b>-C</b>.</dd> 
 
<dd>unstash &lt;resource-id&gt; &lt;resource-parameter&gt;</dd> 
 
<dd>Make a sensitive resource parameter that is already in the CIB non-sensitive (move its value from the locally stored file to the CIB). This may not be used with <b>-C</b>.</dd> 
 
<dd>delete &lt;resource-id&gt; &lt;resource-parameter&gt;</dd> 
 
<dd>Remove a sensitive resource parameter value.</dd> 
 
<dd>sync</dd> 
 
<dd>Copy all locally stored secrets to all other nodes.</dd>
</dl>
<p>This command manages sensitive resource parameter values that should not be stored directly in Pacemaker's Cluster Information Base (CIB). Such values are handled by storing a special string directly in the CIB that tells Pacemaker to look in a separate, protected file for the actual value.</p>
<p>The secret files are not encrypted, but protected by file system permissions such that only root can read or modify them.</p>
<p>Since the secret files are stored locally, they must be synchronized across all cluster nodes. This command handles the synchronization using (in order of preference) pssh, pdsh, or ssh, so one of those must be installed. Before synchronizing, this command will ping the cluster nodes to determine which are alive, using fping if it is installed, otherwise the ping command. Installing fping is strongly recommended for better performance.</p>
<p>Known limitations:</p>
<dl> 
 
<dd>This command can only be run from full cluster nodes (not Pacemaker Remote nodes).</dd> 
 
<dd>Changes are not atomic, so the cluster may use different values while a change is in progress. To avoid problems, it is recommended to put the cluster in maintenance mode when making changes with this command.</dd> 
 
<dd>Changes in secret values do not trigger an agent reload or restart of the affected resource, since they do not change the CIB. If a response is desired before the next cluster recheck interval, any CIB change (such as setting a node attribute) will trigger it.</dd> 
 
<dd>If any node is down when changes to secrets are made, or a new node is later added to the cluster, it may have different values when it joins the cluster, before &quot;cibsecret sync&quot; is run. To avoid this, it is recommended to run the sync command (from another node) before starting Pacemaker on the node.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>cibsecret set ipmi_node1 passwd SecreT_PASS</dd> 
 
<dd>cibsecret get ipmi_node1 passwd</dd> 
 
<dd>cibsecret check ipmi_node1 passwd</dd> 
 
<dd>cibsecret stash ipmi_node2 passwd</dd> 
 
<dd>cibsecret sync</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
