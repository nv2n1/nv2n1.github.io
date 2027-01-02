---
title: "gmod_make_cvtermpath.pl(1)"
name: "gmod_make_cvtermpath-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_make_cvtermpath-pl/"
description: "gmod_make_cvtermpath.pl – calculates the transitive closure on the ontology terms in the cvterm table"
---

<p>gmod_make_cvtermpath.pl – calculates the transitive closure on the ontology terms in the cvterm table</p> <h2>USAGE</h2>
<pre> perl gmod_make_cvtermpath.pl -H [dbhost] -D [dbname]  [-vt] -c cvname
 perl gmod_make_cvtermpath.pl -g [GMODConf_profile] -c cvname
</pre> <h3>Parameters</h3>
<dl> 
<dt>-c</dt> 
<dd>Name of ontology (cv.name) to compute the transitive closure on. (Required)</dd> 
<dt>-v</dt> 
<dd>Verbose output</dd> 
<dt>-t</dt> 
<dd>Trial mode. Do not perform any store operations at all. (Not implemented)</dd> 
<dt>-o</dt> 
<dd>outfile for writing errors and verbose messages (optional)</dd> 
<dt>-g</dt> 
<dd>GMOD database profile name (can provide host and DB name) Default: 'default'</dd>
</dl> <h3>If not using a GMOD database profile (option -g) then you must provide the following parameters</h3>
<dl> 
<dt>-D</dt> 
<dd>Database name</dd> 
<dt>-H</dt> 
<dd>Hostname</dd> 
<dt>-d</dt> 
<dd>Database driver name (e.g. 'Pg' for postgres)</dd> 
<dt>-u</dt> 
<dd>[Optional- if default user is not used] Database user name</dd> 
<dt>-p</dt> 
<dd>[Optional- if you need a password to connect to your database] Password for your user to connect to the database</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This script calculates the transitive closure on the ontology terms in the cvterm table. As this is a computationaly intensive operation, doing so on a large cv like the Gene Ontology can take several hours. For more information on what a transative closure is, please see:</p>

<pre>  http://www.geneontology.org/GO.database.shtml#graphs
</pre> <h2>AUTHOR</h2>
<p>Naama Menda &lt;nm249@cornell.edu&gt;</p> <h2>VERSION AND DATE</h2>
<p>Version 1.2, Feb. 2011.</p>
