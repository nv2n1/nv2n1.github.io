---
title: "glance-replicator(1)"
name: "glance-replicator"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glance-replicator/"
description: "glance-replicator – Glance Replicator"
---

<p>glance-replicator – Glance Replicator</p> <h2>REPLICATE IMAGES ACROSS MULTIPLE DATA CENTERS</h2> <dl> 
<dt><b>Author</b></dt> 
<dd>OpenStack Glance Project Team</dd> 
<dt><b>Contact</b></dt> 
<dd>&lt;glance@lists.launchpad.net&gt;</dd> 
<dt><b>Date</b></dt> 
<dd>2025-04-02</dd> 
<dt><b>Copyright</b></dt> 
<dd>OpenStack Foundation</dd> 
<dt><b>Version</b></dt> 
<dd>30.0.0</dd> 
<dt><b>Manual section</b></dt> 
<dd>1</dd> 
<dt><b>Manual group</b></dt> 
<dd>cloud computing</dd>
</dl><h3>SYNOPSIS</h3> 
<pre>glance-replicator &lt;command&gt; [options] [args]
</pre>
<h3>DESCRIPTION</h3>
<p>glance-replicator is a utility can be used to populate a new glance server using the images stored in an existing glance server. The images in the replicated glance server preserve the uuids, metadata, and image data from the original.</p> <h3>COMMANDS</h3> <dl> 
<dt><b><b>help &lt;command&gt;</b></b></dt> 
<dd>Output help for one of the commands below</dd> 
<dt><b><b>compare</b></b></dt> 
<dd>What is missing from the slave glance?</dd> 
<dt><b><b>dump</b></b></dt> 
<dd>Dump the contents of a glance instance to local disk.</dd> 
<dt><b><b>livecopy</b></b></dt> 
<dd>Load the contents of one glance instance into another.</dd> 
<dt><b><b>load</b></b></dt> 
<dd>Load the contents of a local directory into glance.</dd> 
<dt><b><b>size</b></b></dt> 
<dd>Determine the size of a glance instance if dumped to disk.</dd>
</dl><h3>OPTIONS</h3> <dl> 
<dt><b><b>-h, --help</b></b></dt> 
<dd>Show this help message and exit</dd> 
<dt><b><b>-c CHUNKSIZE, --chunksize=CHUNKSIZE</b></b></dt> 
<dd>Amount of data to transfer per HTTP write</dd> 
<dt><b><b>-d, --debug</b></b></dt> 
<dd>Print debugging information</dd> 
<dt><b><b>-D DONTREPLICATE, --dontreplicate=DONTREPLICATE</b></b></dt> 
<dd>List of fields to not replicate</dd> 
<dt><b><b>-m, --metaonly</b></b></dt> 
<dd>Only replicate metadata, not images</dd> 
<dt><b><b>-l LOGFILE, --logfile=LOGFILE</b></b></dt> 
<dd>Path of file to log to</dd> 
<dt><b><b>-s, --syslog</b></b></dt> 
<dd>Log to syslog instead of a file</dd> 
<dt><b><b>-t TOKEN, --token=TOKEN</b></b></dt> 
<dd>Pass in your authentication token if you have one. If you use this option the same token is used for both the master and the slave.</dd> 
<dt><b><b>-M MASTERTOKEN, --mastertoken=MASTERTOKEN</b></b></dt> 
<dd>Pass in your authentication token if you have one. This is the token used for the master.</dd> 
<dt><b><b>-S SLAVETOKEN, --slavetoken=SLAVETOKEN</b></b></dt> 
<dd>Pass in your authentication token if you have one. This is the token used for the slave.</dd> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>Print more verbose output</dd>
</dl><h3>SEE ALSO</h3> <dl> 
<dt>•</dt> 
<dd>OpenStack Glance &lt;http://glance.openstack.org&gt;</dd>
</dl><h3>BUGS</h3> <dl> 
<dt>•</dt> 
<dd>Glance bugs are tracked in Launchpad so you can view current bugs at OpenStack Glance &lt;http://bugs.launchpad.net/glance&gt;</dd>
</dl><h2>Author</h2>
<p>OpenStack</p> <h2>Copyright</h2>
<p>2010-present, OpenStack Foundation.</p>
