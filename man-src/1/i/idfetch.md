---
title: "idfetch(1)"
name: "idfetch"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idfetch/"
description: "idfetch – retrieve biological data from the NCBI ID1 server"
---

<p>idfetch – retrieve biological data from the NCBI ID1 server</p> <h2>SYNOPSIS</h2>
<pre><code>idfetch [-] [-F str] [-G filename] [-Q filename] [-c N] [-d str] [-e N] [-f str] [-g N] [-i N] [-l filename] [-n] [-o filename] [-q str] [-s str] [-t N]</code></pre><h2>DESCRIPTION</h2>
<p><b>idfetch</b> is a client for NCBI's ID1 server, which contains a large database of annotated biological sequences.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-F</b> <i>str</i></dt> 
<dd>Add the specified feature types (comma-delimited); allowed values are CDD, SNP, SNP_graph, MGC, HPRD, STS, tRNA, and microRNA.</dd> 
<dt><b>-G</b> <i>filename</i></dt> 
<dd>File with list of GIs, (versioned) accessions, FASTA SeqIDs to dump</dd> 
<dt><b>-Q</b> <i>filename</i></dt> 
<dd>Generate GI list by Entrez query in <i>filename</i>; requires <b>-dn</b> or <b>-dp</b>.</dd> 
<dt><b>-c</b> <i>N</i></dt> 
<dd>Max complexity:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>get the whole blob (default)</dd> 
<dt>1</dt> 
<dd>get the bioseq of interest</dd> 
<dt>2</dt> 
<dd>get the minimal bioseq-set containing the bioseq of interest</dd> 
<dt>3</dt> 
<dd>get the minimal nuc-prot containing the bioseq of interest</dd> 
<dt>4</dt> 
<dd>get the minimal pub-set containing the bioseq of interest</dd>
</dl> <dl> 
<dt><b>-d</b> <i>str</i></dt> 
<dd>Database to use (with <b>-q</b>, can be either <b>n</b> for nucleotides or <b>p</b> for proteins).</dd> 
<dt><b>-e</b> <i>N</i></dt> 
<dd>Entity number (retrieval number) to dump</dd> 
<dt><b>-f</b> <i>str</i></dt> 
<dd>Flattened SeqId. Possible formats: <br/> <i>type</i>([<i>name</i>][,[<i>accession</i>][,[<i>release</i>][,<i>version</i>]]]) as '5(HUMHBB)' <br/> <i>type</i>=<i>accession</i> <br/> <i>type</i>:<i>number</i> <br/> (<i>type</i> is a number indicating the ASN.1 Seq-id subtype.)</dd> 
<dt><b>-g</b> <i>N</i></dt> 
<dd>GI id for single Entity to dump</dd> 
<dt><b>-i</b> <i>N</i></dt> 
<dd>Type of lookup:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>get Seq-entry (default)</dd> 
<dt>1</dt> 
<dd>get GI state (output to stderr)</dd> 
<dt>2</dt> 
<dd>get SeqIds</dd> 
<dt>3</dt> 
<dd>get GI history (sequence change only)</dd> 
<dt>4</dt> 
<dd>get revision history (any change to ASN.1)</dd>
</dl> <dl> 
<dt><b>-l</b> <i>filename</i></dt> 
<dd>Log file</dd> 
<dt><b>-n</b></dt> 
<dd>Output only the list of GIs (with <b>-q</b> and <b>-Q</b>).</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Filename for output (default = <b>stdout</b>)</dd> 
<dt><b>-q</b> <i>str</i></dt> 
<dd>Generate gi list by Entrez query. Requires <b>-dn</b> or <b>-dp</b>.</dd> 
<dt><b>-s</b> <i>str</i></dt> 
<dd>FASTA style SeqId ENCLOSED IN QUOTES. Formats: <br/> <b>lcl|</b><i>int or str</i> <br/> <b>bbs|</b><i>int</i> <br/> <b>bbm|</b><i>int</i> <br/> <b>gb|</b><i>acc</i><b>|</b><i>loc</i> <br/> <b>emb|</b><i>acc</i><b>|</b><i>loc</i> <br/> <b>pir|</b><i>acc</i><b>|</b><i>name</i> <br/> <b>sp|</b><i>acc</i><b>|</b><i>name</i> <br/> <b>pat|</b><i>country</i><b>|</b><i>patent</i><b>|</b><i>seq</i> <br/> <b>gi|</b><i>int</i> <br/> <b>dbj|</b><i>acc</i><b>|</b><i>loc</i> <br/> <b>prf|</b><i>acc</i><b>|</b><i>name</i> <br/> <b>pdb|</b><i>entry</i><b>|</b><i>chain</i></dd> 
<dt><b>-t</b> <i>N</i></dt> 
<dd>Output type:</dd>
</dl> <dl> 
<dt>1</dt> 
<dd>text ASN.1 (default)</dd> 
<dt>2</dt> 
<dd>binary ASN.1</dd> 
<dt>3</dt> 
<dd>GenBank (Seq-entry only)</dd> 
<dt>4</dt> 
<dd>GenPept (Seq-entry only)</dd> 
<dt>5</dt> 
<dd>FASTA (table for history)</dd> 
<dt>6</dt> 
<dd>quality scores (Seq-entry only)</dd> 
<dt>7</dt> 
<dd>Entrez DocSums</dd> 
<dt>8</dt> 
<dd>FASTA reverse complement</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p>
