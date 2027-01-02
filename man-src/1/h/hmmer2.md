---
title: "hmmer2(1)"
name: "hmmer2"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmer2/"
description: "hmmer2 – These programs use profile hidden Markov models (profile HMMs) to model the primary structure consensus of a family of protein or nucleic acid sequences."
---

<dl> 
<dt>HMMER - profile hidden Markov model software</dt> 

</dl> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>hmm2align</b></dt> 
<dd>Align multiple sequences to a profile HMM.  </dd> 
<dt><b>hmm2build</b></dt> 
<dd>Build a profile HMM from a given multiple sequence alignment.  </dd> 
<dt><b>hmm2calibrate</b></dt> 
<dd>Determine appropriate statistical significance parameters for a profile HMM prior to doing database searches.  </dd> 
<dt><b>hmm2convert</b></dt> 
<dd>Convert HMMER profile HMMs to other formats, such as GCG profiles.  </dd> 
<dt><b>hmm2emit</b></dt> 
<dd>Generate sequences probabilistically from a profile HMM.  </dd> 
<dt><b>hmm2fetch</b></dt> 
<dd>Retrieve an HMM from an HMM database  </dd> 
<dt><b>hmm2index</b></dt> 
<dd>Create a binary SSI index for an HMM database  </dd> 
<dt><b>hmm2pfam</b></dt> 
<dd>Search a profile HMM database with a sequence (i.e., annotate various kinds of domains in the query sequence).  </dd> 
<dt><b>hmm2search</b></dt> 
<dd>Search a sequence database with a profile HMM (i.e., find additional homologues of a modeled family).  </dd>
</dl><h2>DESCRIPTION</h2>
<p>These programs use profile hidden Markov models (profile HMMs) to model the primary structure consensus of a family of protein or nucleic acid sequences.</p>
 <h2>OPTIONS</h2>
<p>All <b>HMMER</b> programs give a brief summary of their command-line syntax and options if invoked without any arguments. When invoked with the single argument, <b>-h</b> (i.e., help), a program will report more verbose command-line usage information, including rarely used, experimental, and expert options. <b>-h</b> will report version numbers which are useful if you need to report a bug or problem to me.</p>

<p>Each <b>HMMER</b> program has its own man page briefly summarizing command line usage. There is also a user's guide that came with the software distribution, which includes a tutorial introduction and more detailed descriptions of the programs.</p>
<p>See http://hmmer.janelia.org/ for on-line documentation and the current HMMER release.</p>

<p>In general, no command line options should be needed by beginning users. The defaults are set up for optimum performance in most situations. Options that are single lowercase letters (e.g. <b>-a</b> ) are &quot;common&quot; options that are expected to be frequently used and will be important in many applications. Options that are single uppercase letters (e.g. <b>-B</b> ) are usually less common options, but also may be important in some applications. Options that are full words (e.g. <b>--verbose</b> ) are either rarely used, experimental, or expert options. Some experimental options are only there for my own ongoing experiments with HMMER, and may not be supported or documented adequately.</p>

 <h2>SEQUENCE FILE FORMATS</h2>
<p>In general, <b>HMMER</b> attempts to read most common biological sequence file formats. It autodetects the format of the file. It also autodetects whether the sequences are protein or nucleic acid. Standard IUPAC degeneracy codes are allowed in addition to the usual 4-letter or 20-letter codes.</p>

<dl> 
<dt><b>Unaligned sequences</b></dt> 
<dd>Unaligned sequence files may be in FASTA, Swissprot, EMBL, GenBank, PIR, Intelligenetics, Strider, or GCG format. These formats are documented in the User's Guide.  </dd> 
<dt><b>Sequence alignments</b></dt> 
<dd>Multiple sequence alignments may be in CLUSTALW, SELEX, or GCG MSF format. These formats are documented in the User's Guide.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>For ease of using large stable sequence and HMM databases, <b>HMMER</b> looks for sequence files and HMM files in the current working directory as well as in system directories specified by environment variables.</p>

<dl> 
<dt><b>BLASTDB</b></dt> 
<dd>Specifies the directory location of sequence databases. Example: <b>/seqlibs/blast-db/.</b> In installations that use BLAST software, this environment variable is likely to already be set.  </dd> 
<dt><b>HMMERDB</b></dt> 
<dd>Specifies the directory location of HMM databases. Example: <b>/seqlibs/pfam/.</b>  </dd>
</dl>
