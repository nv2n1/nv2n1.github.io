---
title: "SWISS::DRs(3)"
name: "swiss-drs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-drs/"
description: "SWISS::DRs"
---

<p>SWISS::DRs</p> <h2>Description</h2>
<p><b>SWISS::DRs</b> represents the DR (database crossreference) lines within an SWISS-PROT + TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html .</p> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;list&quot;</dt> 
<dd>An array of arrays. Each element is an array (Database_identifier, primary_key, secondary_key[,further elements]).</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 
 
<dt>sort</dt> 

</dl> <h3>Reading methods</h3>
<dl> 
<dt>emblacs</dt> 
<dd>Returns a list of all EMBL accession numbers. These are the primary keys of EMBL crossreferences.</dd> 
<dt>pids [$dropVersion]</dt> 
<dd>Returns a list of all PIDs. These are the secondary keys of EMBL crossreferences. <p><b>ATTENTION:</b> The EMBL protein identifiers introduced in 1999 are of the form xxxxx.yy, e.g. CAA33128.1 If $dropVersion is set, the version number (.yy) will be dropped from each PID.</p> <p>Example:</p> <p>If the EMBL DR line is</p> <p>DR EMBL; L37685; AAC41668.1; -.</p> <p><b>pids</b>(1) will only return AAC41668, NOT AAC41668.1</p> </dd>
</dl> <h3>Filter functions</h3>
<dl> 
<dt>dbName($dbTargetName)</dt> 
<dd>True if the first element of a DR line (the DB name) matches $dbTargetName. $dbTargetName has to match in full, not only a partial match.</dd> 
<dt>notDbName($dbTargetName)</dt> 
<dd>True if the first element of a DR line (the DB name) does NOT macht $dbTargetName.</dd>
</dl> <h3>** lines (SWISS-PROT internal format)</h3>
<p>Each DR line may be followed by a ** line like</p>

<pre> **   DR   PROSITE; PS12345; XXX_PAT; FALSE_POS_1
 These will be stored internally as DR lines with the DB identifier 
 '_HIDDEN_'. Therefore adding a ** PROSITE line is done as:
 $entry-&gt;DRs-&gt;add(['_HIDDEN_', 'PS12345', 'XXX_PAT', 'FALSE_POS_1']);
</pre>
