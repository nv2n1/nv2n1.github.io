---
title: "RNAhybrid(1)"
name: "rnahybrid"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnahybrid/"
description: "RNAhybrid – calculate secondary structure hybridisations of RNAs"
---

<p>RNAhybrid – calculate secondary structure hybridisations of RNAs</p> <h2>SYNOPSIS</h2>
<pre><code>RNAhybrid [-h] [-b hit_number] [-e energy_cutoff] [-p p-value_cutoff] [-c] [-d xi,theta] [-s set_name] [-f from,to] [-m max_target_length] [-n max_query_length] [-u iloop_upper_limit] [-v bloop_upper_limit] [-g (ps|png|jpg|all)] [-t target_file] [-q query_file] [target] [query]</code></pre><h2>DESCRIPTION</h2>
<p><i>RNAhybrid</i> is a tool for finding minimum free energy (mfe) hybridisations of a long (target) and a short (query) RNA. The hybridisation is performed in a kind of domain mode, ie. the short sequence is hybridised to the best fitting parts of the long one. The tool is primarily meant as a means for microRNA target prediction. In addition to mfes, the program calculates p-values based on extreme value distributions of length normalised energies.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Give a short summary of command line options.</dd> 
<dt><b>-b <i>hit_number</i></b></dt> 
<dd>Maximal number of hits to show. <i>hit_number</i> hits with increasing minimum free energy (reminder: larger energies are worse) are shown, unless the -e option is used and the energy cut-off has been exceeded (see -e option below) or there are no more hits. Hits may only overlap at dangling bases (5' or 3' unpaired end of target).</dd> 
<dt><b>-c</b></dt> 
<dd>Produce compact output. For each target/query pair one line of output is generated. Each line is a colon (:) separated list of the following fields: target name, query name, minimum free energy, position in target, alignment line 1, line 2, line 3, line 4. If a target or a query is given on command line (ie. no -t or -q respectively), its name in the output will be &quot;command line&quot;.</dd> 
<dt><b>-d <i>xi,theta</i></b></dt> 
<dd>xi and theta are the position and shape parameters, respectively, of an extreme value distribution (evd). p-values of duplex energies are assumed to be distributed according to such an evd. For a length normalised energy en, we have P[X &lt;= en] = 1 - exp(-exp(-(-en-xi)/theta)), where en = e/log(m*n) with m and n being the lengths of the target and the query, respectively. If the -d option is omitted, xi and theta are estimated from the maximal duplex energy of the query, assuming a linear dependence. The parameters of this linear dependence are coded into the program, but the option -s has to be given to choose from the appropriate set. Note that the evd is mirrored, since good mfes are large negative values.</dd> 
<dt><b>-s <i>set_name</i></b></dt> 
<dd>Used for quick estimate of extreme value distribution parameters (see -d option above). Tells RNAhybrid which target dataset to assume. Valid parameters are 3utr_fly, 3utr_worm and 3utr_human.</dd> 
<dt><b>-e <i>energy_cutoff</i></b></dt> 
<dd>Hits with increasing minimum free energy (reminder: larger energies are worse) less than or equal to <i>energy_cutoff</i> are shown, unless the -b option is used and the number of already reported hits has reached the maximal <i>hit_number</i> (see -b option above). Hits may only overlap at dangling bases (5' or 3' unpaired end of target).</dd> 
<dt><b>-p <i>p-value_cutoff</i></b></dt> 
<dd>Only hits with p-values not larger than <i>p-value_cutoff</i> are reported. See also options -d and -s.</dd> 
<dt><b>-f <i>from,to</i></b></dt> 
<dd>Forces all structures to have a helix from position <i>from</i> to position <i>to</i> with respect to the query. The first base has position 1.</dd> 
<dt><b>-m <i>max_target_length</i></b></dt> 
<dd>The maximum allowed length of a target sequence. The default value is 2000. This option only has an effect if a target file is given with the -t option (see below).</dd> 
<dt><b>-n <i>max_query_length</i></b></dt> 
<dd>The maximum allowed length of a query sequence. The default value is 30. This option only has an effect if a query file is given with the -q option (see below).</dd> 
<dt><b>-u <i>iloop_upper_limit</i></b></dt> 
<dd>The maximally allowed number of unpaired nucleotides in either side of an internal loop.</dd> 
<dt><b>-v <i>bloop_upper_limit</i></b></dt> 
<dd>The maximally allowed number of unpaired nucleotides in a bulge loop.</dd> 
<dt><b>-g (ps|png|jpg|all)</b></dt> 
<dd>Produce a plot of the hybridisation, either in ps, png or jpg format, or for all formats together. The plots are saved in files whose names are created from the target and query names (&quot;command_line&quot; if given on the command line). This option only works, if the appropriate graphics libraries are present.</dd> 
<dt><b>-t <i>target_file</i></b></dt> 
<dd>Each of the target sequences in <i>target_file</i> is subject to hybridisation with each of the queries (which either are from the <i>query_file</i> or is the one query given on command line; see -q below). The sequences in the <i>target_file</i> have to be in FASTA format, ie. one line starting with a &gt; and directly followed by a name, then one or more following lines with the sequence itself. Each individual sequence line must not have more than 1000 characters. If no -t is given, either the last argument (if a -q is given) or the second last argument (if no -q is given) to RNAhybrid is taken as a target.</dd> 
<dt><b>-q <i>query_file</i></b></dt> 
<dd>See -t option above.</dd>
</dl> <h2>REFERENCES</h2>
<p>The energy parameters are taken from:</p>
<p>Mathews DH, Sabina J, Zuker M, Turner DH. &quot;Expanded sequence dependence of thermodynamic parameters improves prediction of RNA secondary structure&quot; J Mol Biol., 288 (5), pp 911-940, 1999</p>
<p>The graphical output uses code from the Vienna RNA package:</p>
<p>Hofacker IL. &quot;Vienna RNA secondary structure server.&quot; Nucleic Acids Research, 31 (13), pp 3429-3431, 2003</p>
 <h2>VERSION</h2>
<p>This man page documents version 2.0 of RNAhybrid.</p>
 <h2>AUTHORS</h2>
<p>Marc Rehmsmeier, Peter Steffen, Matthias Hoechsmann.</p>
 <h2>LIMITATIONS</h2>
<p>Character dependent energy values are only defined for [acgtuACGTU]. All other characters lead to values of zero in these cases.</p>

 <h2>BUGS</h2>
<p>In suboptimal hits, dangling ends appear as Ns if they were in the first or last hybridising position of a previous hit.</p>

 <h2>SEE ALSO</h2>
<p>RNAcalibrate, RNAeffective</p>
