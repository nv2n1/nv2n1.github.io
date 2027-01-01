---
title: "Ocsinventory::Agent::Modules::Databases::Oracle::Instances(3)"
name: "ocsinventory-agent-modules-databases-oracle-instances"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsinventory-agent-modules-databases-oracle-instances/"
description: "Oracle::Instances – Lib for Oracle instances and versions retrieval"
---

<p>Oracle::Instances – Lib for Oracle instances and versions retrieval</p> <h2>DESCRIPTION</h2>
<p>This module provides a function to retrieve information about Oracle instances on the current server.</p>
<p>To do so, the function reads the /etc/oratab file to find instances and then:</p>
<dl> 
<dt>1.</dt> 
<dd>Checks the existence of the ORACLE_HOME directory.</dd> 
<dt>2.</dt> 
<dd>Add (ORACLE_SID, ORACLE_HOME, AUTOSTART) to the databases hash.</dd> 
<dt>3.</dt> 
<dd>Go and find server version and bundle for each ORACLE_HOME. <p>This information is found by executing the &quot;tnsping&quot; command and by reading the following XML file:</p>  <pre> $ORACLE_HOME/inventory/Components21/oracle.server/*/context.xml
    </pre> <p>The following bundles are known: SE1 (Standard Edition One), SE (Standard Edition), EE (Enterprise Edition), XE (Express Edition).</p> </dd> 
<dt>4.</dt> 
<dd>Returns the database hash as follows:  <pre> {
     'SID' =&gt; {
         'BUNDLE' =&gt; 'Standard',
         'AUTOSTART' =&gt; 0,
         'ORA_HOME' =&gt; '/home/oracle/oracle/product/11.2.0',
         'VERSION' =&gt; '11.2.0.4.0'
     }
 };
    </pre> </dd>
</dl>
<p>Optionally, you can call getInstances() to return only the hash of versions and bundles, instead of the complete instances hash:</p>

<pre> {
     '/home/oracle/oracle/product/11.2.0' =&gt; {
         'BUNDLE' =&gt; 'Standard',
         'VERSION' =&gt; '11.2.0.4.0'
     }
 };
</pre>
<p>In that case, you just have to pass parameter 1 (integer one) when calling the function.</p> <h3>Exports</h3>
<p>The module exports the getInstances() function.</p> <h3><b>getInstances()</b></h3>
<p><i>Synopsis</i></p>

<pre>    getInstances($version_only)
</pre>
<p>where $versions_only is a integer (tested as a bool)</p>

<pre>    my $database = getInstances()
    my $versions = getInstances(1)
</pre>
<p><i>Return values</i></p>
<p>The function returns a hash reference containing the instances or versions.</p>
