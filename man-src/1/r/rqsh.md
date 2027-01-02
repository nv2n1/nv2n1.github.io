---
title: "rqsh(1)"
name: "rqsh"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rqsh/"
description: "rqsh – SPARQL database shell"
---

<p>rqsh – SPARQL database shell</p> <h2>DESCRIPTION</h2>
<p>rqsh provides a command-line interface to the SPARQL 1.1 implementation of RDF::Query. It defaults to using an in-memory database, but can be configured to use any database implemented as an RDF::Trine::Store.</p> <h2>COMMANDS</h2>
<dl> 
<dt>help</dt> 
<dd>Show help information on available commands.</dd> 
<dt>use [backend]</dt> 
<dd>Switch the storage backend (e.g. &quot;use mysql&quot;). You will be prompted to enter any necessary connection/configuration data.</dd> 
<dt>init</dt> 
<dd>Initialize the storage backend (creating necessary indexes, etc.).</dd> 
<dt>set prefix [ns]: [uri]</dt> 
<dd>Set a namespace for use in subsequent queries.</dd> 
<dt>results (table|srx)</dt> 
<dd>Set the serializer used for tabular variable binding results.</dd> 
<dt>serializer [format]</dt> 
<dd>Set the serializer used for RDF results (e.g. &quot;serializer turtle&quot;).</dd> 
<dt>debug</dt> 
<dd>Print all the quads in the storage backend.</dd> 
<dt>parse [sparql]</dt> 
<dd>Print the parsed algebra for the SPARQL 1.1 query/update.</dd> 
<dt>explain [sparql]</dt> 
<dd>Print the execution plan for the SPARQL 1.1 query/update.</dd> 
<dt>time [command]</dt> 
<dd>Time the execution of the command.</dd> 
<dt>execute &lt;URI&gt;</dt> 
<dd>Execute the SPARQL update/query obtained by dereferencing URI.</dd> 
<dt>SELECT ...</dt> 
 
<dt>ASK ...</dt> 
 
<dt>CONSTRUCT ...</dt> 
 
<dt>DESCRIBE ...</dt> 
<dd>Execute the SPARQL 1.1 query.</dd> 
<dt>INSERT ...</dt> 
 
<dt>DELETE ...</dt> 
 
<dt>LOAD &lt;uri&gt;</dt> 
 
<dt>CLEAR ...</dt> 
 
<dt>COPY ...</dt> 
 
<dt>MOVE ...</dt> 
<dd>Execute the SPARQL 1.1 update.</dd>
</dl>
