---
title: "redund(1)"
name: "redund"
section: "1"
letter: "r"
url: "/docs/linux/man/1-redund/"
description: "redund"
---

<h3>Name</h3>
<p>redund|minrep - Remove redundant inequalities from an H-representation or redundant vertices (non-extreme points) from a V-representation. <b>minrep</b> also identifies hidden linearities.</p> <h3>Synopsis</h3>
<p><b>redund</b> <i>[input-file] [output-file]</i></p>
<p><b>minrep</b> <i>[input-file] [output-file]</i></p>
<p><b>mpirun</b> -np [procs] <b>mplrs -minrep</b> <i>[input-file] [output-file] [option...]</i></p> <h3>Description</h3>
<p><b>redund</b> and <b>minrep</b> are aliases to <b>lrs</b> which is part of the C library <b>lrslib(5)</b>. This functionality can also be performed by <b>lrs</b> directly by using the options described below. All computations are done in exact arithmetic. For input file descriptions see <b><a href="/docs/linux/man/1-lrs/">lrs</a>(1)</b>. A parallel version of <b>minrep</b> is given by <b>mplrs -minrep</b>. The <b>-redund</b> option performs the same function and is retained for legacy. (see <b>mplrs(1)</b>)</p>
<p><i>redund</i> <br/> <i>H-representation:</i> redundant inequalities in an input H-representation are removed and the remaining inequalities output. Hidden linearities are not detected unless the <b>testlin</b> option is included, in which case the output is a minimum representation and the dimension is reported. <br/> <i>V-representation:</i> outputs all extreme points and extreme rays, often called the <i>convex hull</i> problem. The <b>testlin</b> option cause linearities to be detected and explicitly output. <br/> Outputs can be piped directly into <i>lrs</i>. <i>redund</i> is a link to <i>lrs</i> which can also perform these functions via the <b>testlin</b>, <b>redund</b> and <b>redund_list</b> options. <b>mplrs -redund</b> always sets the <b>testlin</b> option, so always produces minimum representations.</p>
<p><i>minrep</i> <br/> Equivalent to <b>redund</b> with the <b>testlin</b> option.</p>

<p>With no options minrep|redund will process the entire input file.</p>
<p><b>redund start end </b> <br/> Check input lines with line numbers from start to end and remove any redundant lines. <br/> <b>redund 0 0</b> will check all input lines.</p>
<p><b>redund_list k i_1 i_2 ... i_k</b> <br/> Check the k input line numbers with indices i_1 i_2 ... i_k and remove any redundant lines.</p>
<p><b>testlin</b> <b>(before the begin line only)</b> (new 7.3) <br/> <i>redund</i> An LP test will be made for hidden linearities at the beginning of the run and is reported. If there are no hidden linearities one LP per constraint tests for redundancy. If hidden linearities exist two LPs per constraint search for hidden linearities and remove redundancies. In both cases the run ends with a minimum set of linearities and inequalities (ie. no hidden inequalities or duplicates) and the dimension is reported. <br/> <i>lrs</i> If neither <b>redund</b> or <b>redund_list</b> options are present the initial LP test is made, reported and the run halted. Otherwise as above for <i>redund</i>. <br/> <i>mplrs</i> This option is ignored. In redund/minrep mode a minimum representation is always found.</p>
<p><b>verbose</b> <br/> As each input line is checked a message is printed telling its status <br/> *nr :non-redundant <br/> *re :redundant <br/> *sr :strongly redundant <br/> For an H-representation strongly redundant means the feasible region lies in its open half-space. For a V-representation it means that the point lies in the (relative) interior of the convex hull. <br/> In addition <i>minrep</i> may report <br/> *li :linearity</p> <h3>Examples</h3>
<p>(1) Remove hidden linearities and minimum representation of an H-representation. <br/> % cat cube.ine <br/> H-representation <br/> begin <br/> 7 4 rational <br/> 0 1 0 0 <br/> 0 0 1 0 <br/> 0 0 0 1 <br/> 1 -1 0 0 <br/> 1 0 -1 0 <br/> 1 0 0 -1 <br/> -1 0 0 1 <br/> end <br/> verbose</p>
<p> <br/> % minrep cube.ine <br/> minrep:lrslib_v.7.3_2024.1.10(64bit,lrslong.h,hybrid_arithmetic) <br/> *Input taken from cube.ine <br/> *hidden linearities exist <br/> *finding minimum representation <br/> *nr 0 1 0 0 <br/> *nr 0 0 1 0 <br/> *sr 0 0 0 1 <br/> *nr 1 -1 0 0 <br/> *nr 1 0 -1 0 <br/> *li 1 0 0 -1 <br/> *li-1 0 0 1 <br/> *linearity in row=6 removed or in cobasis, independent <br/> *linearity in row=7 dependent, made redundant <br/> H-representation <br/> linearity 1 1 <br/> begin <br/> 5 4 rational <br/> 1 0 0 -1 <br/> 0 1 0 0 <br/> 0 0 1 0 <br/> 1 -1 0 0 <br/> 1 0 -1 0 <br/> end</p>
<p> <br/> *input had 7 rows and 4 columns <br/> * 2 redundant row(s) found <br/> 3 7 <br/> * 1 hidden linearity found</p>

<p>(2) Compute the extreme points of a set of 10 points in R^3</p>
<p> <br/> % cat c.ext <br/> V-representation <br/> begin <br/> 10 4 rational <br/> 1 1 1 1 <br/> 1 0 1 1 <br/> 1 1/2 0 1/3 <br/> 1 1 1 0 <br/> 1 0 1 0 <br/> 1 1 0 0 <br/> 1 0 0 0 <br/> 1 0 1/3 1/4 <br/> 1 1 0 1 <br/> 1 0 0 1 <br/> end</p>
<p> <br/> % redund c.ext</p>
<p> <br/> *redund:lrslib v.7.2 2020.6.8(64bit,lrslong.h,hybrid arithmetic) <br/> *Input taken from c.ext <br/> V-representation <br/> begin <br/> 8 4 rational <br/> 1 1 1 1 <br/> 1 0 1 1 <br/> 1 1 1 0 <br/> 1 0 1 0 <br/> 1 1 0 0 <br/> 1 0 0 0 <br/> 1 1 0 1 <br/> 1 0 0 1 <br/> end <br/> *Input had 10 rows and 4 columns <br/> * 2 redundant row(s) found: <br/> 3 8</p>
 <h3>Notes</h3>
<dl> 
<dt> 1.</dt> 
<dd>FAQ page</dd>
</dl>
<p>https://inf.ethz.ch/personal/fukudak/polyfaq/polyfaq.html</p>
<dl> 
<dt>2.</dt> 
<dd>redund: extreme point enumeration and eliminating redundant inequalities</dd>
</dl>
<p>http://cgm.cs.mcgill.ca/%7Eavis/C/lrslib/USERGUIDE.html#redund</p>
<dl> 
<dt>3.</dt> 
<dd>User's guide for lrslib</dd>
</dl>
<p>http://cgm.cs.mcgill.ca/%7Eavis/C/lrslib/USERGUIDE.html</p> <h3>Author</h3>
<p>David Avis &lt;avis at cs dot mcgill dot ca &gt;</p> <h3>See also</h3>
<p><b><a href="/docs/linux/man/1-lrs/">lrs</a></b>(1), <b>mplrs</b>(1), <b>lrslib</b>(5),</p>
