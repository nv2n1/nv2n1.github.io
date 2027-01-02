---
title: "EstimateError.py(1)"
name: "estimateerror-py"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estimateerror-py/"
description: "EstimateError.py – Calculates annotation set error rates"
---

<p>EstimateError.py – Calculates annotation set error rates</p> <h2>DESCRIPTION</h2>
<p>usage: EstimateError.py [--version] [-h] ...</p>
<p>Calculates annotation set error rates</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Estimation method</dd>
</dl>
<dl> 
<dt>set</dt> 
<dd>Estimates error statistics within annotation sets.</dd> 
<dt>barcode</dt> 
<dd>Calculates pairwise distance metrics of barcode sequences.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>error-position</dd> 
 
<dd>estimated error by read position.</dd> 
 
<dd>error-quality</dd> 
 
<dd>estimated error by the quality score assigned within the input file.</dd> 
 
<dd>error-nucleotide</dd> 
 
<dd>estimated error by nucleotide.</dd> 
 
<dd>error-set</dd> 
 
<dd>estimated error by annotation set size.</dd> 
 
<dd>distance-set</dd> 
 
<dd>pairwise hamming distances by annotation set.</dd> 
 
<dd>threshold-set</dd> 
 
<dd>thresholds from pairwise hamming distances for annotation sets.</dd> 
 
<dd>distance-barcode</dd> 
 
<dd>estimated error by pairwise hamming distances</dd> 
 
<dd>threshold-barcode</dd> 
 
<dd>thresholds from pairwise hamming distances for clustering barcodes</dd>
</dl> <h3>output fields:</h3>
<dl> 
 
<dd>POSITION</dd> 
 
<dd>read position with base zero indexing.</dd> 
 
<dd>Q</dd> 
 
<dd>Phred quality score.</dd> 
 
<dd>OBSERVED</dd> 
 
<dd>observed nucleotide value.</dd> 
 
<dd>REFERENCE</dd> 
 
<dd>consensus nucleotide for the barcode read group.</dd> 
 
<dd>SET_COUNT</dd> 
 
<dd>barcode read group size.</dd> 
 
<dd>REPORTED_Q</dd> 
 
<dd>mean Phred quality score reported within the input file for the given position, quality score, nucleotide or read group.</dd> 
 
<dd>MISMATCHES</dd> 
 
<dd>count of observed mismatches from consensus for the given position, quality score, nucleotide or read group.</dd> 
 
<dd>OBSERVATIONS</dd> 
 
<dd>total count of observed values for each position, quality score, nucleotide or read group size.</dd> 
 
<dd>ERROR</dd> 
 
<dd>estimated error rate.</dd> 
 
<dd>EMPIRICAL_Q</dd> 
 
<dd>estimated error rate converted to a Phred quality score.</dd> 
 
<dd>ALL</dd> 
 
<dd>histogram (count) of all pairwise distance distribution.</dd> 
 
<dd>DTN</dd> 
 
<dd>histogram (count) of distance to nearest distribution.</dd> 
 
<dd>DISTANCE</dd> 
 
<dd>length normalized hamming distance.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
