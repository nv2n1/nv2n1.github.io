---
title: "ClusterSets.py(1)"
name: "clustersets-py"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clustersets-py/"
description: "ClusterSets.py – Cluster sequences by group"
---

<p>ClusterSets.py – Cluster sequences by group</p> <h2>DESCRIPTION</h2>
<p>usage: ClusterSets.py [--version] [-h] ...</p>
<p>Cluster sequences by group</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Clustering method</dd>
</dl>
<dl> 
<dt>set</dt> 
<dd>Cluster sequences within annotation sets.</dd> 
<dt>all</dt> 
<dd>Cluster all sequences regardless of annotation.</dd> 
<dt>barcode</dt> 
<dd>Cluster reads by clustering barcode sequences.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>cluster-pass</dd> 
 
<dd>clustered reads.</dd> 
 
<dd>cluster-fail</dd> 
 
<dd>raw reads failing clustering.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>CLUSTER</dd> 
 
<dd>a numeric cluster identifier defining the within-group cluster.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
