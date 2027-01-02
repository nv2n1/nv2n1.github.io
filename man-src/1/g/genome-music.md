---
title: "genome-music(1)"
name: "genome-music"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genome-music/"
description: "genome music – Mutational Significance in Cancer (Cancer Mutation Analysis)"
---

<p>genome music – Mutational Significance in Cancer (Cancer Mutation Analysis)</p> <h2>VERSION</h2>
<p>This document describes genome music version 0.04 (2020-11-06 at 21:54:23)</p> <h2>SYNOPSIS</h2>
<pre><code>genome music ...</code></pre><h2>DESCRIPTION</h2>
<p>The MuSiC suite is a set of tools aimed at discovering the significance of somatic mutations found within a given cohort of cancer samples, and with respect to a variety of external data sources. The standard inputs required are:</p>
<dl> 
<dt>1. mapped reads in BAM format</dt> 
 
<dt>2. predicted or validated SNVs or indels in mutation annotation format (MAF)</dt> 
 
<dt>3. a list of regions of interest (typically the boundaries of coding exons)</dt> 
 
<dt>4. any relevant numeric or categorical clinical data.</dt> 

</dl>
<p>The formats for inputs 3. and 4. are:</p>
<dl> 
<dt>3. Regions of Interest File:</dt> 

</dl> <ul> <li>Do not use headers</li> <li>4 columns, which are [chromosome start-position(1-based) stop-position(1-based) gene_name]</li>
</ul> 
<dl> 
<dt>4. Clinical Data Files:</dt> 

</dl> <ul> <li>Headers are required</li> <li>At least 1 sample_id column and 1 attribute column, with the format being [sample_id clinical_data_attribute clinical_data_attribute ...]</li> <li>The sample_id must match the sample_id listed in the MAF under &quot;Tumor_Sample_Barcode&quot; for relating the mutations of this sample.</li> <li>The header for each clinical_data_attribute will appear in the output file to denote relationships with the mutation data from the MAF.</li>
</ul> 
<p>Descriptions for the usage of each tool (each sub-command) can be found separately.</p>
<p>The <b>play</b> command runs all of the sub-commands serially on a selected input set.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2007-2011 Washington University in St. Louis.</p>
<p>It is released under the Lesser GNU Public License (LGPL) version 3. See the associated LICENSE file in this distribution.</p> <h2>AUTHORS</h2>
<p>This software is developed by the analysis and engineering teams at The Genome Institute at Washington University School of Medicine in St. Louis, with funding from the National Human Genome Research Institute. Richard K. Wilson, P.I.</p>
<p>The primary authors of the MuSiC suite are:</p>

<pre> Nathan D. Dees, Ph.D.
 Cyriac Kandoth, Ph.D.
 Dan Koboldt, M.S.
 William Schierding, M.S.
 Michael Wendl, Ph.D.
 Qunyuan Zhang, Ph.D.
 Thomas B. Mooney, M.S.
</pre> <h2>CREDITS</h2>
<p>The MuSiC suite uses tabix, by Heng Li. See http://samtools.sourceforge.net/tabix.shtml.</p>
<p>MuSiC depends on copies of data from the following databases, packaged in a form useable for quick analysis:</p>

<pre> * KEGG - http://www.genome.jp/kegg/
 * COSMIC - http://www.sanger.ac.uk/genetics/CGP/cosmic/
 * OMIM - http://www.ncbi.nlm.nih.gov/omim
 * Pfam - http://pfam.sanger.ac.uk/
 * SMART - http://smart.embl-heidelberg.de/
 * SUPERFAMILY - http://supfam.cs.bris.ac.uk/SUPERFAMILY/
 * PatternScan - http://www.expasy.ch/prosite/
</pre> <h2>BUGS</h2>
<p>For defects with any software in the genome namespace, contact <br/> genome-dev ~at~ genome.wustl.edu.</p> <h2>SEE ALSO</h2>
<p><b>genome</b>(1)</p>
