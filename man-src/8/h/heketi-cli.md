---
title: "heketi-cli(8)"
name: "heketi-cli"
section: "8"
letter: "h"
url: "/docs/linux/man/8-heketi-cli/"
description: "heketi-cli – Command line program for Heketi"
---

<p>heketi-cli &#8211; Command line program for Heketi</p>
<h2>Synopsis</h2>
<p><code>heketi-cli</code> [commands] [options]</p>
<h2>Description</h2>
<p>Command line program for Heketi</p>
<h2>Commands</h2>
<h3>Cluster Commands</h3>
<dl>
<dd><code>heketi-cli cluster create</code> Create a cluster<br/>
&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli cluster create</dd></dl>
<dl>
<dd><code>heketi-cli cluster delete &lt;CLUSTER-ID&gt;</code> Delete a cluster<br/>
&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli cluster delete 886a86a868711bef83001</dd></dl>
<dl>
<dd><code>heketi-cli cluster info &lt;CLUSTER-ID&gt;</code> Retrieves information about cluster </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli cluster info 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli cluster list</code> Lists the clusters managed by Heketi </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli cluster list </p>
</dl>
<h3>Device Commands</h3>
<dl>
<dd><code>heketi-cli device add --name=&lt;DEVICE-NAME&gt; --node=&lt;NODE-ID&gt;</code> Add new device to node to be managed by Heketi</dd>
<dt><code> Options</code></dt>
</dl>
<p> <code> --name</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of device to add </p>
<p> <code> --node</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Id of the node which has this device </p>
<p>&nbsp;<code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example</code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli device add&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;name=/dev/sdb<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;node=3e098cb4407d7109806bb196d9e8f095 </p>
<dl>
<dd><code>heketi-cli device delete &lt;DEVICE-ID&gt;</code> Deletes a device from Heketi node </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli device delete 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli device disable &lt;DEVICE-ID&gt;</code> Disallow usage of a device by placing it offline </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli device disable 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli device enable &lt;DEVICE-ID&gt;</code> Allows device to go online </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli device enable 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli device info &lt;DEVICE-ID&gt;</code> Retrieves information about device </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli device info 886a86a868711bef83001 </p>
</dl>
<h3>Node Commands</h3>
<dl>
<dd><code>heketi-cli node add --zone=&lt;ZONE-NUMBER&gt; --cluster=&lt;CLUSTER-ID&gt; --management-host-name=&lt;MANAGEMENT-HOSTNAME&gt; --storage-host-name=&lt;STORAGE-HOSTNAME&gt;</code> Add new node to be managed by Heketi</dd>
<dt><code> Options</code></dt>
</dl>
<p> <code> --cluster</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The cluster in which the node should reside </p>
<p> <code> --management-host-name</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Management host name </p>
<p> <code> --storage-host-name</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Storage host name </p>
<p> <code> --zone</code>=-1<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The zone in which the node should reside </p>
<p>&nbsp;<code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example</code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli node add&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;zone=3&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;cluster=3e098cb4407d7109806bb196d9e8f095&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;management-host-name=node1-manage.gluster.lab.com&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;storage-host-name=node1-storage.gluster.lab.com </p>
<dl>
<dd><code>heketi-cli node delete &lt;NODE-ID&gt;</code> Deletes a node from Heketi management </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli node delete 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli node disable &lt;NODE-ID&gt;</code> Disallow usage of a node by placing it offline </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli node disable 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli node enable &lt;NODE-ID&gt;</code> Allows node to go online </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli node enable 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli node info &lt;NODE-ID&gt;</code> Retrieves information about node </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli node info 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli node list</code> List all nodes in cluster </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli node list </p>
</dl>
<h3>Setup OpenShift/Kubernetes persistent storage for Heketi</h3>
<dl>
<dd><code>heketi-cli setup-openshift-heketi-storage</code> Creates a dedicated GlusterFS volume for Heketi. Once the volume is created, a Kubernetes/OpenShift list object is created to configure the volume.</dd>
<dt><code> Options</code></dt>
</dl>
<p> <code> --listfile</code>=&quot;heketi-storage.json&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Filename to contain list of objects </p>
<p>&nbsp;<code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example</code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli setup-openshift-heketi-storage</p>
<h3>Topology Commands</h3>
<dl>
<dd><code>heketi-cli topology load --json=&lt;JSON-FILENAME&gt;</code> Add devices to Heketi from a configuration file</dd>
<dt><code> Options</code></dt>
</dl>
<p> <code> -j, --json</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Configuration containing devices, nodes, and clusters, in JSON format </p>
<p>&nbsp;<code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example</code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli topology load &#8211;json=topo.json </p>
<dl>
<dd><code>heketi-cli topology info </code> Retreives information about the current Topology </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli topology info </p>
</dl>
<h3>Volume Commands</h3>
<dl>
<dd><code>heketi-cli volume create --cluster=&lt;CLUSTER-ID&gt; --disperse-data=&lt;DISPERSION-VALUE&gt; --durability=&lt;TYPE&gt; --name=&lt;VOLUME-NAME&gt; --redundancy=&lt;REDUNDENCY-VALUE&gt; --replica=&lt;REPLICA-VALUE&gt; --size=&lt;VOLUME-SIZE&gt; --snapshot-factor=&lt;SNAPSHOT-FACTOR-VALUE&gt;</code> Create a GlusterFS volume</dd>
<dt><code> Options</code></dt>
</dl>
<p> <code> --clusters</code>=&quot;&quot; </p>
<dl>
<dd>
<pre> Optional: Comma separated list of cluster ids where this volume
 must be allocated. If omitted, Heketi will allocate the volume
 on any of the configured clusters which have the available space.
 Providing a set of clusters will ensure Heketi allocates storage
 for this volume only in the clusters specified.</pre>
</dd></dl>
<p> <code> --disperse-data</code>=4 </p>
<dl>
<dd>
<pre> Optional: Dispersion value for durability type 'disperse'.
 Default is 4</pre>
</dd></dl>
<p> <code> --durability</code>=&quot;replicate&quot; </p>
<dl>
<dd>
<pre> Optional: Durability type.
 Values are:
 none: No durability. Distributed volume only.
 replicate: (Default) Distributed-Replica volume.
 disperse: Distributed-Erasure Coded volume.</pre>
</dd></dl>
<p> <code> --gid</code>=0 </p>
<dl>
<dd>
<pre> Optional: Initialize volume with the specified group id
 Default is 0</pre>
</dd></dl>
<p> <code> --name</code>=&quot;&quot; </p>
<dl>
<dd>
<pre> Optional: Name of volume. Only set if really necessary</pre>
</dd></dl>
<p> <code> --persistent-volume</code>[=false] </p>
<dl>
<dd>
<pre> Optional: Output to standard out a persistent volume JSON file for OpenShift or
 Kubernetes with the name provided.</pre>
</dd></dl>
<p> <code> --persistent-volume-endpoint</code>=&quot;&quot; </p>
<dl>
<dd>
<pre> Optional: Endpoint name for the persistent volume</pre>
</dd></dl>
<p> <code> --persistent-volume-file</code>=&quot;&quot; </p>
<dl>
<dd>
<pre> Optional: Create a persistent volume JSON file for OpenShift or
 Kubernetes with the name provided.</pre>
</dd></dl>
<p> <code> --redundancy</code>=2 </p>
<dl>
<dd>
<pre> Optional: Redundancy value for durability type 'disperse'.
 Default is 2</pre>
</dd></dl>
<p> <code> --replica</code>=3 </p>
<dl>
<dd>
<pre> Replica value for durability type 'replicate'.
 Default is 3</pre>
</dd></dl>
<p> <code> --size</code>=-1 </p>
<dl>
<dd>
<pre> Size of volume in GB</pre>
</dd></dl>
<p> <code> --snapshot-factor</code>=1 </p>
<dl>
<dd>
<pre> Optional: Amount of storage to allocate for snapshot support.
 Must be greater 1.0. For example if a 10TiB volume requires 5TiB of
 snapshot storage, then snapshot-factor would be set to 1.5. If the
 value is set to 1, then snapshots will not be enabled for this volume</pre>
</dd></dl>
<p>&nbsp;<code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example</code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;Create a 100GB replica 3 volume:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli volume create &#8211;size=100<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;Create a 100GB replica 3 volume specifying two specific clusters:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli volume create &#8211;size=100&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;clusters=0995098e1284ddccb46c7752d142c832,60d46d518074b13a04ce1022c8c7193c<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;Create a 100GB replica 2 volume with 50GB of snapshot storage:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli volume create &#8211;size=100 &#8211;snapshot-factor=1.5 &#8211;replica=2<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;Create a 100GB distributed volume<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli volume create &#8211;size=100 &#8211;durability=none<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;Create a 100GB erasure coded 4+2 volume with 25GB snapshot storage:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli volume create &#8211;size=100 &#8211;durability=disperse &#8211;snapshot-factor=1.25<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;Create a 100GB erasure coded 8+3 volume with 25GB snapshot storage:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli volume create &#8211;size=100 &#8211;durability=disperse &#8211;snapshot-factor=1.25&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211;disperse-data=8 &#8211;redundancy=3 </p>
<dl>
<dd><code>heketi-cli volume delete &lt;VOLUME-ID&gt;</code> Deletes the volume </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli volume delete 886a86a868711bef83001</dl>
<dl>
<dd><code>heketi-cli volume expand --expand-size=&lt;SIZE&gt; --volume=&lt;VOLUME-ID&gt;</code> Expand a volume</dd>
<dt><code> Options</code></dt>
</dl>
<p> <code> --expand</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Amount in GB to add to the volume </p>
<p> <code> --volume</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Id of volume to expand </p>
<p> <code> Example</code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;Add 10GB to a volume<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;heketi-cli volume expand &#8211;volume=60d46d518074b13a04ce1022c8c7193c &#8211;expand-size=10 </p>
<dl>
<dd><code>heketi-cli volume info &lt;VOLUME-ID&gt;</code> Retrieves information about volume </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli volume info 886a86a868711bef83001 </p>
</dl>
<dl>
<dd><code>heketi-cli volume list</code> Lists the volumes managed by Heketi </dd>
<p>&nbsp;<code>Example</code><br/>
&nbsp;$&nbsp;heketi-cli volume list </p>
</dl>
<h2>Global Options</h2>
<p><code>--json</code>[=false] </p>
<dl>
<dd>
<pre>Print response as JSON</pre>
</dd></dl>
<p> <code>--secret</code>=&quot;&quot; </p>
<dl>
<dd>
<pre>Secret key for specified user. Can also be
set using the environment variable HEKETI_CLI_KEY</pre>
</dd></dl>
<p> <code>-s</code>, <code>--server</code>=&quot;&quot; </p>
<dl>
<dd>
<pre>Heketi server. Can also be set using the
environment variable HEKETI_CLI_SERVER</pre>
</dd></dl>
<p> <code>--user</code>=&quot;&quot; </p>
<dl>
<dd>
<pre>Heketi user. Can also be set using the
environment variable HEKETI_CLI_USER</pre>
</dd></dl>
<p> <code>-v</code>, <code>--version</code>[=false] </p>
<dl>
<dd>
<pre>Print version</pre>
</dd></dl>
<h2>Example</h2>
<dl>
<dd>
<pre> $ export HEKETI_CLI_SERVER=<a rel="nofollow" href="http://localhost:8080">http://localhost:8080</a>
 $ heketi-cli volume list</pre>
</dd></dl>
<h2>Copyright</h2>
<pre>Copyright (c) 2015 The heketi Authors</pre>
