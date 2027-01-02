---
title: "ssu(1)"
name: "ssu"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssu/"
description: "ssu – high-performance phylogenetic diversity calculations"
---

<p>ssu – high-performance phylogenetic diversity calculations</p> <h2>DESCRIPTION</h2>
<p>usage: ssu <b>-i</b> &lt;biom&gt; <b>-o</b> &lt;out.dm&gt; <b>-m</b> [METHOD] <b>-t</b> &lt;newick&gt; [-n threads] [-a alpha] [--vaw]</p>
<dl> 
 
<dd>[--mode [MODE]] [--start starting-stripe] [--stop stopping-stripe] [--partial-pattern &lt;glob&gt;] [--n-partials number_of_partitions] [--report-bare]</dd>
</dl>
<dl> 
<dt><b>-i</b></dt> 
<dd>The input BIOM table.</dd> 
<dt><b>-t</b></dt> 
<dd>The input phylogeny in newick.</dd> 
<dt><b>-m</b></dt> 
<dd>The method, [unweighted | weighted_normalized | weighted_unnormalized | generalized].</dd> 
<dt><b>-o</b></dt> 
<dd>The output distance matrix.</dd> 
<dt><b>-n</b></dt> 
<dd>[OPTIONAL] The number of threads, default is 1.</dd> 
<dt><b>-a</b></dt> 
<dd>[OPTIONAL] Generalized UniFrac alpha, default is 1.</dd> 
<dt><b>-f</b></dt> 
<dd>[OPTIONAL] Bypass tips, reduces compute by about 50%.</dd> 
<dt><b>--vaw</b></dt> 
<dd>[OPTIONAL] Variance adjusted, default is to not adjust for variance.</dd> 
<dt><b>--mode</b></dt> 
<dd>[OPTIONAL] Mode of operation: one-off : [DEFAULT] compute UniFrac. partial : Compute UniFrac over a subset of stripes. partial-report : Start and stop suggestions for partial compute. merge-partial : Merge partial UniFrac results.</dd> 
<dt><b>--start</b></dt> 
<dd>[OPTIONAL] If mode==partial, the starting stripe.</dd> 
<dt><b>--stop</b></dt> 
<dd>[OPTIONAL] If mode==partial, the stopping stripe.</dd> 
<dt><b>--partial-pattern</b></dt> 
<dd>[OPTIONAL] If mode==merge-partial, a glob pattern for partial outputs to merge.</dd> 
<dt><b>--n-partials</b></dt> 
<dd>[OPTIONAL] If mode==partial-report, the number of partitions to compute.</dd> 
<dt><b>--report-bare</b></dt> 
<dd>[OPTIONAL] If mode==partial-report, produce barebones output.</dd>
</dl> <h3>Citations:</h3>
<dl> 
 
<dd>For UniFrac, please see:</dd> 
 
<dd>McDonald et al. Nature Methods 2018; DOI: 10.1038/s41592-018-0187-8 Lozupone and Knight Appl Environ Microbiol 2005; DOI: 10.1128/AEM.71.12.8228-8235.2005 Lozupone et al. Appl Environ Microbiol 2007; DOI: 10.1128/AEM.01996-06 Hamady et al. ISME 2010; DOI: 10.1038/ismej.2009.97 Lozupone et al. ISME 2011; DOI: 10.1038/ismej.2010.133</dd> 
 
<dd>For Generalized UniFrac, please see:</dd> 
 
<dd>Chen et al. Bioinformatics 2012; DOI: 10.1093/bioinformatics/bts342</dd> 
 
<dd>For Variance Adjusted UniFrac, please see:</dd> 
 
<dd>Chang et al. BMC Bioinformatics 2011; DOI: 10.1186/1471-2105-12-118</dd>
</dl>
<p>Runtime progress can be obtained by issuing a SIGUSR1 signal. If running with multiple threads, this signal will only be honored if issued to the master PID. The report will yield the following information:</p>
<p>tid:&lt;thread ID&gt; start:&lt;starting stripe&gt; stop:&lt;stopping stripe&gt; k:&lt;postorder node index&gt; total:&lt;number of nodes&gt;</p>
<p>The proportion of the tree that has been evaluated can be determined from (k / total).</p> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
