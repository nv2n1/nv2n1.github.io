---
title: "lrsnash(1)"
name: "lrsnash"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lrsnash/"
description: "lrsnash"
---

<h3>Name</h3>
<p>lrsnash:   Compute Nash-equibria in 2-person games.</p> <h3>Synopsis</h3>
<p><b>lrsnash</b>  [options...] [input-file]</p>
<p><b>lrsnash1</b> [options...] [input-file]</p>
<p><b>lrsnash2</b> [options...] [input-file]</p>
<p><b>nashdemo</b> </p>
<p>options: <br/> -v, --verbose Prints a trace of the solution process <br/> -d, --debug Dumps lots of information for debugging <br/> -p, --printgame Prints the payoff matrix for the game <br/> -s, --standard Promise that input files have standard structure <br/> -o, --outfile &lt;file&gt; Send output to &lt;file&gt; <br/> -h, --help Prints this text <br/> Short options can be grouped, as in '-ps' and '-do out.txt'</p>

 <h3>Description</h3>
<p>These C programs are distributed as part of the <b>lsrslib</b>[2] package and must be compiled with it.</p>
<p>Alice has a payoff matrix A and Bob has a playoff matrix B, both of dimension m by n. Alice assigns probabilities x to the rows and Bob y to the columns. Alice receives payoff x^T A y and Bob receives x^T B y. A Nash equilibriam occurs for pairs x,y for which neither player can improve their expected payoff by unilateraly changing strategies.</p>

<p><i>lrsnash</i> is an application of <i>lrs</i> for finding Nash-equilibria in 2-person matrix games using a method described in [1]. It uses GMP exact extended precision arithmetic.</p>
<p><i>lrsnash1</i> is the same as <i>lrsnash</i> except that it uses 64 bit exact arithmetic and terminates if overflow is detected. It is about 3-4 times faster.</p>
<p><i>lrsnash2</i> is the same as <i>lrsnash</i> except that it uses 128 bit exact arithmetic and terminates if overflow is detected. It is about twice as fast. It requires a C compiler with __int128 support (eg. gcc v. 4.6.0 or later).</p>
<p><i>nashdemo</i> is a simple template for <i>lrsnash</i>. It builds two 3x4 matrices A and B and computes their equilibria.</p>
<p>The running time may be significantly different depending on the order of the two matrices in the input. For large problems it may be advantageous to run <i>lrsnash</i> twice in parallel with the matrices in different orders. There is also a more complex legacy input format recognized by <i>lrsnash</i> that is described in [1].</p>
 <h3>File formats</h3>
<p>The input file consists of two integers m and n on line 1 followed by two mxn payoff matrices A and B:</p>
<p> <br/> m n <br/> A (row by row) <br/> B (row by row)</p>
 <h3>Example</h3>
<p>The input file game has two 3x2 payoff matrices:</p>
<p> <br/> %cat game</p>
<p> <br/> 3 2</p>
<p> <br/> 0 6 <br/> 2 5 <br/> 3 3</p>
<p> <br/> 1 0 <br/> 0 2 <br/> 4 3</p>
<p> <br/> % lrsnash game</p>
<p> <br/> 2 1/3 2/3 4 <br/> 1 2/3 1/3 0 2/3</p>
<p> <br/> 2 2/3 1/3 3 <br/> 1 0 1/3 2/3 8/3</p>
<p> <br/> 2 1 0 3 <br/> 1 0 0 1 4</p>
<p> <br/> *Number of equilibria found: 3 <br/> *Player 1: vertices=5 bases=5 pivots=8 <br/> *Player 2: vertices=3 bases=1 pivots=8</p>
<p><b>Interpretation</b> There are 3 Nash equilibria. For the first one:</p>
<p> <br/> 2 1/3 2/3 4 <br/> Bob(player 2) plays column 1 and 2 with probablilities y=(1/3, 2/3) and the payoff to Alice(player 1) is 4.</p>
<p> <br/> 1 2/3 1/3 0 2/3 <br/> Alice plays rows 1,2,3 with probabilities x=(2/3, 1/3, 0) and the payoff to Bob is 2/3.</p>
 <h3>Notes</h3>
<dl> 
<dt>1.</dt> 
<dd>D. Avis, G. Rosenberg, R. Savani, B. von Stengel, <i>Enumeration of Nash Equilibria for Two-Player Games</i>, Economic Theory 42(2009) 9-37</dd> 
<dt>2.</dt> 
<dd>User's guide for lrslib</dd>
</dl>
<p>http://cgm.cs.mcgill.ca/%7Eavis/C/lrslib/USERGUIDE.html</p> <h3>Authors</h3>
<p>David Avis and Terje Lensberg</p> <h3>See also</h3>
<p><b>lrslib</b>(5)</p>
