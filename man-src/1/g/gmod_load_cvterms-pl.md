---
title: "gmod_load_cvterms.pl(1)"
name: "gmod_load_cvterms-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_load_cvterms-pl/"
description: "load_cvterms.pl – compares which terms are new in the file compared to the database and inserts them"
---

<p>load_cvterms.pl – compares which terms are new in the file compared to the database and inserts them</p> <h2>SYNOPSIS</h2>
<p>Usage: perl load_cvterms.pl -H dbhost -D dbname [-vdntuFo] file</p><p>parameters</p><dl> 
<dt>-g</dt> 
<dd>GMOD database profile name (can provide host, DB name, password, username, and driver) Default: 'default'</dd> 
<dt>-s</dt> 
<dd>database name for linking (must be in db table, e.g. GO )</dd> 
<dt>-n</dt> 
<dd>controlled vocabulary name (e.g 'biological_process'). optional. If not given, terms of all namespaces related with database name will be handled.</dd> 
<dt>-F</dt> 
<dd>File format. Can be obo or go_flat and others supported by Bio::OntologyIO. Default: obo</dd> 
<dt>-u</dt> 
<dd>update all the terms. Without -u, the terms in the database won't be updated to the contents of the file, in terms of definitions, etc. New terms will still be added.</dd> 
<dt>-v</dt> 
<dd>verbose output</dd> 
<dt>-o</dt> 
<dd>outfile for writing errors and verbose messages (optional)</dd> 
<dt>-t</dt> 
<dd>trial mode. Don't perform any store operations at all. (trial mode cannot test inserting associated data for new terms)</dd>
</dl><p>The following options are required if not using GMOD profile</p><dl> 
<dt>-H</dt> 
<dd>hostname for database [required if -p isn't used]</dd> 
<dt>-D</dt> 
<dd>database name [required if -p isn't used]</dd> 
<dt>-p</dt> 
<dd>password (if you need to provide a password to connect to your db)</dd> 
<dt>-r</dt> 
<dd>username (if you need to provide a username to connect to your database)</dd> 
<dt>-d</dt> 
<dd>driver name (e.g. 'Pg' for postgres). Driver name can be provided in gmod_config</dd>
</dl><p>The script parses the ontology in the file and the corresponding ontology in the database, if present. It compares which terms are new in the file compared to the database and inserts them, and compares all the relationships that are new and inserts them. It removes the relationships that were not specified in the file from the database. It never removes a term entry from the database.</p><p>This script works with Chado schema (see gmod.org) and accesse the following tables:</p><dl> 
<dt>db</dt> 
 
<dt>dbxref</dt> 
 
<dt>cv</dt> 
 
<dt>cvterm</dt> 
 
<dt>cvterm_relationship</dt> 
 
<dt>cvtermsynonym</dt> 
 
<dt>cvterm_dbxref</dt> 
 
<dt>cvtermprop</dt> 

</dl><p>Terms that are in the database but not in the file are set to is_obsolete=1. All the terms that are present in the database are updated (if using -u option) to reflect the term definitions that are in the file. New terms that are in the file but not in the database are stored. The following data are associated with each term insert/update:</p><dl> 
<dt>Term name</dt> 
 
<dt>Term definition</dt> 
 
<dt>Relationships with other terms</dt> 
 
<dt>Synonyms</dt> 
 
<dt>Secondary ids</dt> 
 
<dt>Definition dbxrefs</dt> 
 
<dt>Comments</dt> 

</dl><h2>AUTHOR</h2>
<p>Lukas Mueller &lt;lam87@cornell.edu&gt;</p>
<p>Naama Menda &lt;nm249@cornell.edu&gt;</p> <h2>VERSION AND DATE</h2>
<p>Version 0.15, September 2010.</p>
