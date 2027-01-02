---
title: "RNAeffective(1)"
name: "rnaeffective"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnaeffective/"
description: "RNAeffective – calculation of effective numbers of orthologous miRNA targets"
---

<p>RNAeffective – calculation of effective numbers of orthologous miRNA targets</p> <h2>SYNOPSIS</h2>
<pre><code>RNAeffective [-h] [-d frequency_file] [-f from,to] [-k sample_size] [-l mean,std] [-m max_target_length] [-n max_query_length] [-u iloop_upper_limit] [-v bloop_upper_limit] [-s] [-t target_file] [-q query_file] [query]</code></pre><h2>DESCRIPTION</h2>
<p><i>RNAeffective</i> is a tool for determining the effective number of orthologous miRNA targets. This number can be used for the calculation of more accurate joint p-values in multi-species analyses. RNAeffective searches a set of target sequences with random miRNAs that can be given on the command line or otherwise generates random sequences according to given sample size, length distribution parameters and dinucleotide frequencies. The empirical distribution of joint p-values is compared to the p-values themselves, and the effective number of independent targets is the one that reduces the deviation between the two distributions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Give a short summary of command line options.</dd> 
<dt><b>-d <i>frequency_file</i></b></dt> 
<dd>Generate random sequences according to dinucleotide frequencies given in <i>frequency_file</i>. See example directory for example files.</dd> 
<dt><b>-f <i>from,to</i></b></dt> 
<dd>Forces all structures to have a helix from position <i>from</i> to position <i>to</i> with respect to the query. The first base has position 1.</dd> 
<dt><b>-k <i>sample_size</i></b></dt> 
<dd>Generate <i>sample_size</i> random sequences. Default value is 5000.</dd> 
<dt><b>-l <i>mean,std</i></b></dt> 
<dd>Generate random sequences with a normal length distribution of mean <i>mean</i> and standard deviation <i>std</i>. Default values are 22 and 0, respectively.</dd> 
<dt><b>-m <i>max_target_length</i></b></dt> 
<dd>The maximum allowed length of a target sequence. The default value is 2000. This option only has an effect if a target file is given with the -t option (see below).</dd> 
<dt><b>-n <i>max_query_length</i></b></dt> 
<dd>The maximum allowed length of a query sequence. The default value is 30. This option only has an effect if a query file is given with the -q option (see below).</dd> 
<dt><b>-u <i>iloop_upper_limit</i></b></dt> 
<dd>The maximally allowed number of unpaired nucleotides in either side of an internal loop.</dd> 
<dt><b>-v <i>bloop_upper_limit</i></b></dt> 
<dd>The maximally allowed number of unpaired nucleotides in a bulge loop.</dd> 
<dt><b>-s</b></dt> 
<dd>Generate random sequences according to the dinucleotide distribution of given queries (either with the -q option or on command line. If no -q is given, the last argument to RNAeffective is taken as a query). See -q option.</dd> 
<dt><b>-q <i>query_file</i></b></dt> 
<dd>Without the -s option, each of the query sequences in <i>query_file</i> is subject to hybridisation with each of the targets (which are from the <i>target_file</i>; see -t below). The sequences in the <i>query_file</i> have to be in FASTA format, ie. one line starting with a &gt; and directly followed by a name, then one or more following lines with the sequence itself. Each individual sequence line must not have more than 1000 characters. <p>With the -s option, the query (or query file) dinucleotide distribution is counted, and random sequences are generated according to this distribution.</p> <p>If no -q is given, random sequences are generated as described above (see -d option).</p> </dd> 
<dt><b>-t <i>target_file</i></b></dt> 
<dd>See -q option above.</dd>
</dl> <h2>REFERENCES</h2>
<p>The energy parameters are taken from:</p>
<p>Mathews DH, Sabina J, Zuker M, Turner DH. &quot;Expanded sequence dependence of thermodynamic parameters improves prediction of RNA secondary structure&quot; J Mol Biol., 288 (5), pp 911-940, 1999</p>
 <h2>VERSION</h2>
<p>This man page documents version 2.0 of RNAeffective.</p>
 <h2>AUTHORS</h2>
<p>Marc Rehmsmeier, Peter Steffen, Matthias Hoechsmann.</p>
 <h2>LIMITATIONS</h2>
<p>Character dependent energy values are only defined for [acgtuACGTU]. All other characters lead to values of zero in these cases.</p>
 <h2>SEE ALSO</h2>
<p>RNAhybrid, RNAcalibrate</p>
