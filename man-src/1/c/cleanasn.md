---
title: "cleanasn(1)"
name: "cleanasn"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cleanasn/"
description: "cleanasn – clean up irregularities in NCBI ASN.1 objects"
---

<p>cleanasn – clean up irregularities in NCBI ASN.1 objects</p> <h2>SYNOPSIS</h2>
<pre><code>cleanasn [-] [-A filename] [-B str] [-C str] [-D str] [-F str] [-K str] [-L filename] [-M filename] [-N str] [-O str] [-P str] [-Q str] [-R] [-S str] [-T] [-U str] [-V str] [-X str] [-Z str] [-a str] [-b] [-c] [-d str] [-f str] [-i filename] [-j filename] [-k filename] [-m str] [-n path] [-o filename] [-p path] [-q path] [-r path] [-v path] [-x ext]</code></pre><h2>DESCRIPTION</h2>
<p><b>cleanasn</b> is a utility program to clean up irregularities in NCBI ASN.1 objects.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-A</b> <i>filename</i></dt> 
<dd>Accession list file</dd> 
<dt><b>-B</b> <i>str</i></dt> 
<dd>Branch, per the flags in str:</dd>
</dl> <dl> 
<dt>c</dt> 
<dd>Has coding regions</dd> 
<dt>d</dt> 
<dd>No coding regions</dd> 
<dt>p</dt> 
<dd>Passes validation</dd> 
<dt>q</dt> 
<dd>Validator errors or rejects</dd> 
<dt>r</dt> 
<dd>Only pop/phy/mut/eco/WGS sets</dd> 
<dt>s</dt> 
<dd>Exclude pop/phy/mut/eco/WGS sets</dd> 
<dt>t</dt> 
<dd>Only nuc-prot sets</dd> 
<dt>u</dt> 
<dd>Exclude nuc-prot sets</dd> 
<dt>v</dt> 
<dd>Only segmented sequences</dd> 
<dt>w</dt> 
<dd>Exclude segmented sequences</dd> 
<dt>x</dt> 
<dd>Only segmented proteins</dd> 
<dt>y</dt> 
<dd>Exclude segmented proteins</dd>
</dl> <dl> 
<dt><b>-C</b> <i>str</i></dt> 
<dd>Sequence operations, per the flags in str:</dd>
</dl> <dl> 
<dt>c</dt> 
<dd>Compress</dd> 
<dt>d</dt> 
<dd>Decompress</dd> 
<dt>l</dt> 
<dd>Recalculated segmented sequence length</dd> 
<dt>v</dt> 
<dd>Virtual gaps inside segmented sequence</dd> 
<dt>s</dt> 
<dd>Convert segmented set to delta sequence</dd> 
<dt>t</dt> 
<dd>Non-NucProt segmented set to delta sequence</dd> 
<dt>u</dt> 
<dd>Improved non-NucProt segmented set to delta sequence</dd> 
<dt>g</dt> 
<dd>Raw to delta by assembly gap</dd> 
<dt>m</dt> 
<dd>Merge assembly gap features</dd>
</dl> <dl> 
<dt><b>-D</b> <i>str</i></dt> 
<dd>Clean up descriptors, per the flags in str:</dd>
</dl> <dl> 
<dt>t</dt> 
<dd>Remove Title</dd> 
<dt>c</dt> 
<dd>Remove Comment</dd> 
<dt>n</dt> 
<dd>Remove Nuc-Prot Set title</dd> 
<dt>e</dt> 
<dd>Remove Pop/Phy/Mut/Eco Set title</dd> 
<dt>m</dt> 
<dd>Remove mRNA title</dd> 
<dt>p</dt> 
<dd>Remove Protein title</dd> 
<dt>a</dt> 
<dd>Title to name</dd> 
<dt>b</dt> 
<dd>AutoDef title or name</dd> 
<dt>x</dt> 
<dd>Prefix title with organism name</dd>
</dl> <dl> 
<dt><b>-F</b> <i>str</i></dt> 
<dd>Clean up features, per the flags in str:</dd>
</dl> <dl> 
<dt>u</dt> 
<dd>Remove User-objects</dd> 
<dt>d</dt> 
<dd>Remove db_xrefs</dd> 
<dt>e</dt> 
<dd>Remove <b>/evidence</b> and <b>/inference</b></dd> 
<dt>g</dt> 
<dd>Fuse multi-interval genes</dd> 
<dt>i</dt> 
<dd>Fuse adjacent-interval imported features</dd> 
<dt>r</dt> 
<dd>Remove redundant gene xrefs</dd> 
<dt>f</dt> 
<dd>Fuse duplicate features</dd> 
<dt>s</dt> 
<dd>Package features on referenced Bioseq</dd> 
<dt>k</dt> 
<dd>Package coding-region or parts features</dd> 
<dt>z</dt> 
<dd>Delete or update EC numbers</dd> 
<dt>b</dt> 
<dd>Set Best coding-region reading frame</dd> 
<dt>x</dt> 
<dd>Retranslate coding regions</dd> 
<dt>a</dt> 
<dd>Adjust for missing stop codon</dd>
</dl> <dl> 
<dt><b>-K</b> <i>str</i></dt> 
<dd>Perform a general cleanup, per the flags in str:</dd>
</dl> <dl> 
<dt>b</dt> 
<dd>BasicSeqEntryCleanup</dd> 
<dt>p</dt> 
<dd>C++ BasicCleanup (via an external utility)</dd> 
<dt>v</dt> 
<dd>AdvancedSeqEntryCleanup</dd> 
<dt>s</dt> 
<dd>SeriousSeqEntryCleanup</dd> 
<dt>x</dt> 
<dd>ExtendedSeqEntryCleanup</dd> 
<dt>g</dt> 
<dd>GpipeSeqEntryCleanup</dd> 
<dt>n</dt> 
<dd>Normalize descriptor order</dd> 
<dt>u</dt> 
<dd>Remove NcbiCleanup User Objects</dd> 
<dt>c</dt> 
<dd>Synchronize genetic Codes</dd> 
<dt>f</dt> 
<dd>CDS partial from translation</dd> 
<dt>e</dt> 
<dd>Impose CDS partials</dd> 
<dt>d</dt> 
<dd>Resynchronize CDS partials</dd> 
<dt>m</dt> 
<dd>Resynchronize mRNA partials</dd> 
<dt>t</dt> 
<dd>Resynchronize Peptide partials</dd> 
<dt>a</dt> 
<dd>Adjust consensus splice</dd> 
<dt>i</dt> 
<dd>Promote to &quot;worst&quot; Seq-ID</dd> 
<dt>r</dt> 
<dd>Reassign local IDs</dd> 
<dt>l</dt> 
<dd>Remove locus</dd>
</dl> <dl> 
<dt><b>-L</b> <i>filename</i></dt> 
<dd>Log file</dd> 
<dt><b>-M</b> <i>filename</i></dt> 
<dd>Macro file</dd> 
<dt><b>-N</b> <i>str</i></dt> 
<dd>Clean up links, per the flags in str:</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>Link CDS mRNA by Overlap</dd> 
<dt>p</dt> 
<dd>Link CDS mRNA by Product</dd> 
<dt>l</dt> 
<dd>Link CDS mRNA by Label and Location</dd> 
<dt>r</dt> 
<dd>Reassign feature IDs</dd> 
<dt>m</dt> 
<dd>Merge colliding feature IDs</dd> 
<dt>f</dt> 
<dd>Fix missing reciprocal feature IDs</dd> 
<dt>c</dt> 
<dd>Clear feature IDs</dd>
</dl> <dl> 
<dt><b>-O</b> <i>str</i></dt> 
<dd>Missing prot-ref name</dd> 
<dt><b>-P</b> <i>str</i></dt> 
<dd>Publication options:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Remove All publications</dd> 
<dt>s</dt> 
<dd>Remove Serial number</dd> 
<dt>f</dt> 
<dd>Remove Figure, numbering, and name</dd> 
<dt>r</dt> 
<dd>Remove Remark</dd> 
<dt>u</dt> 
<dd>Update PMID-only publication</dd> 
<dt>j</dt> 
<dd>Lookup ISO Journal title abbreviation</dd> 
<dt>m</dt> 
<dd>Merge identical publication features</dd> 
<dt>#</dt> 
<dd>Replace unpublished with PMID</dd>
</dl> <dl> 
<dt><b>-Q</b> <i>str</i></dt> 
<dd>Report:</dd>
</dl> <dl> 
<dt>c</dt> 
<dd>Record count</dd> 
<dt>r</dt> 
<dd>ASN.1 BSEC report</dd> 
<dt>s</dt> 
<dd>ASN.1 SSEC report</dd> 
<dt>n</dt> 
<dd>NORM vs. SSEC report</dd> 
<dt>e</dt> 
<dd>PopPhyMutEco AutoDef report</dd> 
<dt>o</dt> 
<dd>Overlap report</dd> 
<dt>l</dt> 
<dd>Latitude-longitude country diff</dd> 
<dt>d</dt> 
<dd>Log SSEC differences</dd> 
<dt>g</dt> 
<dd>GenBank SSEC diff</dd> 
<dt>f</dt> 
<dd>asn2gb/asn2flat diff</dd> 
<dt>h</dt> 
<dd>Seg-to-delta GenBank diff</dd> 
<dt>v</dt> 
<dd>Validator SSEC diff</dd> 
<dt>m</dt> 
<dd>Modernize Gene/RNA/PCR</dd> 
<dt>u</dt> 
<dd>Unpublished Pub lookup</dd> 
<dt>p</dt> 
<dd>Published Pub lookup</dd> 
<dt>j</dt> 
<dd>Unindexed Journal report</dd> 
<dt>t</dt> 
<dd>tRNA anticodon report</dd> 
<dt>w</dt> 
<dd>Component offset report</dd> 
<dt>x</dt> 
<dd>Custom scan</dd>
</dl> <dl> 
<dt><b>-R</b></dt> 
<dd>Remote fetching from ID (NCBI sequence databases)</dd> 
<dt><b>-S</b> <i>str</i></dt> 
<dd>Selective difference filter (capital letters skip)</dd>
</dl> <dl> 
<dt>s</dt> 
<dd>SSEC</dd> 
<dt>b</dt> 
<dd>BSEC</dd> 
<dt>A</dt> 
<dd>Author</dd> 
<dt>p</dt> 
<dd>Publication</dd> 
<dt>l</dt> 
<dd>Location</dd> 
<dt>r</dt> 
<dd>RNA</dd> 
<dt>q</dt> 
<dd>Qualifier sort order</dd> 
<dt>g</dt> 
<dd>Genbank block</dd> 
<dt>k</dt> 
<dd>Package CdRegion or parts features</dd> 
<dt>m</dt> 
<dd>Move publication</dd> 
<dt>o</dt> 
<dd>Leave duplicate Bioseq publication</dd> 
<dt>d</dt> 
<dd>Automatic definition line</dd> 
<dt>e</dt> 
<dd>Pop/Phy/Mut/Eco Set definition line</dd>
</dl> <dl> 
<dt><b>-T</b></dt> 
<dd>Taxonomy Lookup</dd> 
<dt><b>-U</b> <i>str</i></dt> 
<dd>Modernize, per the flags in str:</dd>
</dl> <dl> 
<dt>g</dt> 
<dd>Genes</dd> 
<dt>r</dt> 
<dd>RNA</dd> 
<dt>p</dt> 
<dd>PCR Primers</dd>
</dl> <dl> 
<dt><b>-V</b> <i>str</i></dt> 
<dd>Remove features by validator severity:</dd>
</dl> <dl> 
<dt>r</dt> 
<dd>Reject</dd> 
<dt>e</dt> 
<dd>Error</dd> 
<dt>w</dt> 
<dd>Warning</dd> 
<dt>i</dt> 
<dd>Info</dd>
</dl> <dl> 
<dt><b>-X</b> <i>str</i></dt> 
<dd>Miscellaneous options, per str:</dd>
</dl> <dl> 
<dt>d</dt> 
<dd>Automatic definition line</dd> 
<dt>s</dt> 
<dd>Automatic definition line with Source qualifiers</dd> 
<dt>e</dt> 
<dd>Pop/Phy/Mut/Eco Set definition line</dd> 
<dt>n</dt> 
<dd>Instantiate NC title</dd> 
<dt>m</dt> 
<dd>Instantiate NM titles</dd> 
<dt>x</dt> 
<dd>Special XM titles</dd> 
<dt>p</dt> 
<dd>Instantiate Protein titles</dd> 
<dt>g</dt> 
<dd>GPipe instantiate titles</dd> 
<dt>c</dt> 
<dd>Create mRNAs for coding sequences</dd> 
<dt>f</dt> 
<dd>Fix reciprocal protein_id/transcript_id</dd> 
<dt>v</dt> 
<dd>Revert preRNA or ncRNA transcript_id</dd> 
<dt>t</dt> 
<dd>Parse anticodon from Sequence</dd> 
<dt>b</dt> 
<dd>Batch cleanup of multireader output</dd> 
<dt>z</dt> 
<dd>Wrap SegSet with NucProt set</dd> 
<dt>w</dt> 
<dd>GFF/WGS genome cleanup</dd>
</dl> <dl> 
<dt><b>-Z</b> <i>str</i></dt> 
<dd>Remove indicated User-object</dd> 
<dt><b>-a</b> <i>str</i></dt> 
<dd>ASN.1 type</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Any (default)</dd> 
<dt>e</dt> 
<dd>Seq-entry</dd> 
<dt>b</dt> 
<dd>Bioseq</dd> 
<dt>s</dt> 
<dd>Bioseq-set</dd> 
<dt>m</dt> 
<dd>Seq-submit</dd> 
<dt>t</dt> 
<dd>Batch Bioseq-set</dd> 
<dt>u</dt> 
<dd>Batch Seq-submit</dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>Input ASN.1 is Binary</dd> 
<dt><b>-c</b></dt> 
<dd>Input ASN.1 is Compressed</dd> 
<dt><b>-d</b> <i>str</i></dt> 
<dd>Source database</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Any (default)</dd> 
<dt>g</dt> 
<dd>GenBank</dd> 
<dt>e</dt> 
<dd>EMBL</dd> 
<dt>d</dt> 
<dd>DDBJ</dd> 
<dt>b</dt> 
<dd>EMBL or DDBJ</dd> 
<dt>i</dt> 
<dd>INSD</dd> 
<dt>r</dt> 
<dd>RefSeq</dd> 
<dt>n</dt> 
<dd>NCBI</dd> 
<dt>x</dt> 
<dd>Exclude EMBL/DDBJ</dd> 
<dt>y</dt> 
<dd>Exclude gbcon, gbest, gbgss, gbhtg, gbpat, gbsts</dd>
</dl> <dl> 
<dt><b>-f</b> <i>str</i></dt> 
<dd>Substring filter</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single input file (defaults to stdin)</dd> 
<dt><b>-j</b> <i>filename</i></dt> 
<dd>First filename</dd> 
<dt><b>-k</b> <i>filename</i></dt> 
<dd>Last filename</dd> 
<dt><b>-m</b> <i>str</i></dt> 
<dd>Flatfile mode:</dd>
</dl> <dl> 
<dt>r</dt> 
<dd>Release</dd> 
<dt>e</dt> 
<dd>Entrez</dd> 
<dt>s</dt> 
<dd>Sequin</dd> 
<dt>d</dt> 
<dd>Dump</dd>
</dl> <dl> 
<dt><b>-n</b> <i>path</i></dt> 
<dd><b>asn2flat</b> executable (default is <b>/netopt/ncbi_tools/bin/asn2flat</b>)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Single output file (defaults to stdout)</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Process all matching files in <i>path</i></dd> 
<dt><b>-q</b> <i>path</i></dt> 
<dd><b>ffdiff</b> executable (default is <b>/netopt/genbank/subtool/bin/ffdiff</b>)</dd> 
<dt><b>-r</b> <i>path</i></dt> 
<dd>Path for results</dd> 
<dt><b>-v</b> <i>path</i></dt> 
<dd><b>asnval</b> executable (default is <b>/netopt/ncbi_tools/bin/asnval</b>)</dd> 
<dt><b>-x</b> <i>ext</i></dt> 
<dd>File selection suffix for use with <b>-p</b> (defaults to <b>.ent</b>)</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asndisc</b>(1), <b>asnval</b>(1), <b>sequin</b>(1).</p>
