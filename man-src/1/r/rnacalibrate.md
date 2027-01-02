---
title: "RNAcalibrate(1)"
name: "rnacalibrate"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnacalibrate/"
description: "RNAcalibrate – calibrate statistics of secondary structure hybridisations of RNAs"
---

<p>RNAcalibrate – calibrate statistics of secondary structure hybridisations of RNAs</p> <h2>SYNOPSIS</h2>
<pre><code>RNAcalibrate [-h] [-d frequency_file] [-f from,to] [-k sample_size] [-l mean,std] [-m max_target_length] [-n max_query_length] [-u iloop_upper_limit] [-v bloop_upper_limit] [-s] [-t target_file] [-q query_file] [target] [query]</code></pre><h2>DESCRIPTION</h2>
<p><i>RNAcalibrate</i> is a tool for calibrating minimum free energy (mfe) hybridisations performed with RNAhybrid. It searches a random database that can be given on the command line or otherwise generates random sequences according to given sample size, length distribution parameters and dinucleotide frequencies. To the empirical distribution of length normalised minimum free energies, parameters of an extreme value distribution (evd) are fitted. The output gives for each miRNA its name (or &quot;command_line&quot; if it was submitted on the command line), the number of data points the evd fit was done on, the location and the scale parameter. The location and scale parameters of the evd can then be given to RNAhybrid for the calculation of mfe p-values.</p>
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
<dd>Generate random sequences with a normal length distribution of mean <i>mean</i> and standard deviation <i>std</i>. Default values are 500 and 300, respectively.</dd> 
<dt><b>-m <i>max_target_length</i></b></dt> 
<dd>The maximum allowed length of a target sequence. The default value is 2000. This option only has an effect if a target file is given with the -t option (see below).</dd> 
<dt><b>-n <i>max_query_length</i></b></dt> 
<dd>The maximum allowed length of a query sequence. The default value is 30. This option only has an effect if a query file is given with the -q option (see below).</dd> 
<dt><b>-u <i>iloop_upper_limit</i></b></dt> 
<dd>The maximally allowed number of unpaired nucleotides in either side of an internal loop.</dd> 
<dt><b>-v <i>bloop_upper_limit</i></b></dt> 
<dd>The maximally allowed number of unpaired nucleotides in a bulge loop.</dd> 
<dt><b>-s</b></dt> 
<dd>Generate random sequences according to the dinucleotide distribution of given targets (either with the -t option or on command line. If no -t is given, either the last argument (if a -q is given) or the second last argument (if no -q is given) to RNAcalibrate is taken as a target). See -t option.</dd> 
<dt><b>-t <i>target_file</i></b></dt> 
<dd>Without the -s option, each of the target sequences in <i>target_file</i> is subject to hybridisation with each of the queries (which either are from the <i>query_file</i> or is the one query given on command line; see -q below). The sequences in the <i>target_file</i> have to be in FASTA format, ie. one line starting with a &gt; and directly followed by a name, then one or more following lines with the sequence itself. Each individual sequence line must not have more than 1000 characters. <p>With the -s option, the target (or target file) dinucleotide distribution is counted, and random sequences are generated according to this distribution.</p> <p>If no -t is given, random sequences are generated as described above (see -d option).</p> </dd> 
<dt><b>-q <i>query_file</i></b></dt> 
<dd>See -t option above. If no -q is given, the last argument to RNAcalibrate is taken as a query.</dd>
</dl> <h2>REFERENCES</h2>
<p>The energy parameters are taken from:</p>
<p>Mathews DH, Sabina J, Zuker M, Turner DH. &quot;Expanded sequence dependence of thermodynamic parameters improves prediction of RNA secondary structure&quot; J Mol Biol., 288 (5), pp 911-940, 1999</p>
 <h2>VERSION</h2>
<p>This man page documents version 2.0 of RNAcalibrate.</p>
 <h2>AUTHORS</h2>
<p>Marc Rehmsmeier, Peter Steffen, Matthias Hoechsmann.</p>
 <h2>LIMITATIONS</h2>
<p>Character dependent energy values are only defined for [acgtuACGTU]. All other characters lead to values of zero in these cases.</p>
 <h2>SEE ALSO</h2>
<p>RNAhybrid, RNAeffective</p>
