---
title: "asn2gb(1)"
name: "asn2gb"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn2gb/"
description: "asn2gb – convert ASN.1 biological data to a GenBank-style flat format"
---

<p>asn2gb – convert ASN.1 biological data to a GenBank-style flat format</p> <h2>SYNOPSIS</h2>
<pre><code>asn2gb [-] [-A accession] [-F] [-a asn-type] [-b] [-c] [-d] [-f format] [-g N] [-h N] [-i filename] [-j N] [-k N] [-l filename] [-m mode] [-n filename] [-o filename] [-p] [-q filename] [-r] [-s style] [-t N] [-u N] [-y N]</code></pre><h2>DESCRIPTION</h2>
<p><b>asn2gb</b> converts descriptions of biological sequences from NCBI's ASN.1 format to one of several flat-file formats, and is the successor to <b>asn2ff</b>(1).</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-A</b> <i>accession</i></dt> 
<dd>Accession to fetch; may take the form <i>accession</i><b>,</b><i>complexity</i><b>,</b><i>flags</i> where <i>complexity</i> should normally be <b>0</b> and a <i>flags</i> value of <b>-1</b> enables fetching of external features (as with the legacy <b>-F</b> option)</dd> 
<dt><b>-F</b></dt> 
<dd>Fetch remote annotations (equivalent to specifying <b>-A</b> <i>accession</i><b>,0,-1</b>)</dd> 
<dt><b>-a</b> <i>asn-type</i></dt> 
<dd>ASN.1 Type:</dd>
</dl> <dl> 
<dt>[Single record]</dt> 
 
<dt>a</dt> 
<dd>Any (autodetected; default)</dd> 
<dt>e</dt> 
<dd>seq-Entry</dd> 
<dt>b</dt> 
<dd>Bioseq</dd> 
<dt>s</dt> 
<dd>bioseq-Set</dd> 
<dt>m</dt> 
<dd>seq-subMit</dd> 
<dt>q</dt> 
<dd>Catenated</dd> 
<dt>[Release file; components individually processed and freed]</dt> 
 
<dt>t</dt> 
<dd>baTch bioseq-set</dd> 
<dt>u</dt> 
<dd>batch seq-sUbmit</dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>Input file is binary</dd> 
<dt><b>-c</b></dt> 
<dd>Batch file is compressed</dd> 
<dt><b>-d</b></dt> 
<dd>Seq-loc minus strand</dd> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Format:</dd>
</dl> <dl> 
<dt>b</dt> 
<dd>GenBank (default)</dd> 
<dt>bp or pb</dt> 
<dd>GenBank and GenPept</dd> 
<dt>e</dt> 
<dd>EMBL</dd> 
<dt>p</dt> 
<dd>GenPept</dd> 
<dt>q</dt> 
<dd>nucleotide GBSet (XML)</dd> 
<dt>r</dt> 
<dd>protein GBSet (XML)</dd> 
<dt>t</dt> 
<dd>Feature table only</dd> 
<dt>x</dt> 
<dd>nucleotide INSDSet (XML)</dd> 
<dt>y</dt> 
<dd>tiny seq (XML)</dd> 
<dt>Y</dt> 
<dd>FASTA</dd> 
<dt>z</dt> 
<dd>protein INSDSet (XML)</dd>
</dl> <dl> 
<dt><b>-g</b> <i>N</i></dt> 
<dd>Bit flags (all default to off):</dd>
</dl> <dl> 
<dt>1</dt> 
<dd>HTML</dd> 
<dt>2</dt> 
<dd>XML</dd> 
<dt>4</dt> 
<dd>ContigFeats</dd> 
<dt>8</dt> 
<dd>ContigSrcs</dd> 
<dt>16</dt> 
<dd>FarTransl</dd>
</dl> <dl> 
<dt><b>-h</b> <i>N</i></dt> 
<dd>Lock/Lookup Flags (all default to off):</dd>
</dl> <dl> 
<dt>8</dt> 
<dd>LockProd</dd> 
<dt>16</dt> 
<dd>LookupComp</dd> 
<dt>64</dt> 
<dd>LookupProd</dd>
</dl> <dl> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Input file name (default = stdin)</dd> 
<dt><b>-j</b> <i>N</i></dt> 
<dd>Start location (default is 0, beginning of sequence)</dd> 
<dt><b>-k</b> <i>N</i></dt> 
<dd>End location (default is 0, end of sequence)</dd> 
<dt><b>-l</b> <i>filename</i></dt> 
<dd>Log file</dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>Mode:</dd>
</dl> <dl> 
<dt>r</dt> 
<dd>Release</dd> 
<dt>e</dt> 
<dd>Entrez</dd> 
<dt>s</dt> 
<dd>Sequin (default)</dd> 
<dt>d</dt> 
<dd>Dump</dd>
</dl> <dl> 
<dt><b>-n</b> <i>filename</i></dt> 
<dd>Asn2Flat Executable (default = asn2flat)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Output file name (default = stdout)</dd> 
<dt><b>-p</b></dt> 
<dd>Propagate top descriptors</dd> 
<dt><b>-q</b> <i>filename</i></dt> 
<dd>Ffdiff Executable (default = /netopt/genbank/subtool/bin/ffdiff)</dd> 
<dt><b>-r</b></dt> 
<dd>Enable remote fetching</dd> 
<dt><b>-s</b> <i>style</i></dt> 
<dd>Style:</dd>
</dl> <dl> 
<dt>n</dt> 
<dd>Normal (default)</dd> 
<dt>s</dt> 
<dd>Segment</dd> 
<dt>m</dt> 
<dd>Master</dd> 
<dt>c</dt> 
<dd>Contig</dd>
</dl> <dl> 
<dt><b>-t</b> <i>N</i></dt> 
<dd>Batch:</dd>
</dl> <dl> 
<dt>1</dt> 
<dd>Report</dd> 
<dt>2</dt> 
<dd>Sequin/Release</dd> 
<dt>3</dt> 
<dd>asn2gb SSEC/nocleanup</dd> 
<dt>4</dt> 
<dd>asn2flat BSEC/nocleanup</dd> 
<dt>5</dt> 
<dd>asn2gb/asn2flat</dd> 
<dt>6</dt> 
<dd>asn2gb NEW dbxref/OLD dbxref</dd> 
<dt>7</dt> 
<dd>oldasn2gb/newasn2gb</dd>
</dl><p><b>-u</b> <i>N</i> Custom flags (all default to off):</p><dl> 
<dt>4</dt> 
<dd>Hide features</dd> 
<dt>1792</dt> 
<dd>Hide references</dd> 
<dt>8192</dt> 
<dd>Hide sources</dd> 
<dt>262144</dt> 
<dd>Hide translations</dd>
</dl> <dl> 
<dt><b>-y</b> <i>N</i></dt> 
<dd>Feature itemID</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2all</b>(1), <b>asn2asn</b>(1), <b>asn2ff</b>(1), <b>asn2fsa</b>(1), <b>asn2xml</b>(1), <b>asndhuff</b>(1), <b>insdseqget</b>(1), /usr/share/doc/libncbi6-dev/asn2gb.txt.gz.</p>
