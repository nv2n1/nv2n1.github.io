---
title: "dealer.dpp(6)"
name: "dealer-dpp"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dealer-dpp/"
description: "dealer.dpp – preprocessor for dealer scripts"
---

<p>dealer.dpp – preprocessor for dealer scripts</p> <h2>SYNOPSIS</h2>
<pre><code>dealer.dpp [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>dealer.dpp stands for dealer-pre-processor. Its main purpose it to preprocess input files for Hans van Staveren's great dealer program.</p> <h2>SYNTAX</h2>
<p>The program expands shape specifications of the form:</p>

<pre>    shape{COMPASS, shp1 + shp2 + ... + shpM - shm1 - ... - shmN}
</pre> <h3>regular shapes</h3>
<p>7xxx, 4432, 4xx5 have the same meaning as in original dealer.</p> <h3>the `at least' operator</h3>
<p>whenever you put a `+' after a suit-length, it means `at least'.</p>

<pre>    shape{north, 5+xx5+}: at least 5/5 in the blacks,
 --&gt;shape(north,5xx5 + 5xx6 + 6xx5 + 5xx7 + 6xx6 + 7xx5 + 5008 + 6007
                + 7006 + 8005)
</pre> <h3>the `at most' operator:</h3>
<p>same as the `at least', just use a `-':</p>

<pre>    shape{north, 2-xxx}: at most 2 spades,
 --&gt;shape(north,0xxx + 1xxx + 2xxx)
</pre> <h3>the `range' operator:</h3>
<p>the range operator operates on a single suit. It comes with [], like in Perl.</p>

<pre>    shape{north, x[3-5]x[13]}: (3 to 5) hearts, and one or 3 clubs 
 --&gt;shape(north,x3x1 + x4x1 + x3x3 + x5x1 + x4x3 + x5x3)
</pre>
<p>Note that shape{north, 3-xxx} is equivalent to shape{north,[0-3]xxx} You can write compound ranges if you want:</p>

<pre>    shape{north, [013-68]xxx} means: 0,1,3,4,5,6 or 8 spades.
</pre> <h3>the `permutation' operator:</h3>
<p>the permutation operator will appears as () like in the WBF rules of specifying shapes.</p>

<pre>    shape{north, (4432)}: any 4432 hand.
 --&gt;shape(north,any 4432)
</pre>
<p>what's best is that the () operator can operate on restricted groups of cards:</p>

<pre>    shape{north, 5s(431)}: 5 spades, the others suits being (431).
 --&gt;shape(north,5134 + 5314 + 5143 + 5341 + 5413 + 5431)
</pre>
<p>What you have to do is:</p>
<ul> <li>specify the suit names (s,h,d,c in english) in the left part of the shape, in any order,</li> <li>and enclose the rest of the permutation into () in the right part.</li>
</ul>
<p>A (complicated) example:</p>

<pre>    shape{north, 4+c3+d(2+2+)}: at least 5 clubs, at least 3 diamonds, 
                               and no short major.
 --&gt;shape(north,3334 + 4234 + 2434 + 3244 + 2344 + 2254 + 3235 + 2335 + 2245 + 2236)
</pre> <h3>the `Major' operator:</h3>
<p>has to be used together with the () operator. `M' stands for `a major' The `M' operator can only be used in the left part (never put a M inside the parens)</p>

<pre>    shape{north, 5M(xxx)}
 --&gt;shape(north,x5xx + 5xxx)
    shape{north, 5+M3+c(31)}
 --&gt;shape(north,1534 + 3514 + 1633 + 3613 + 5134 + 5314 + 6133 + 6313)
</pre> <h3>the `minor' operator:</h3>
<p>same as the `Major' operator, but in lowercase `m'.</p>

<pre>    shape{north, 5M5m(xx)}
 --&gt;shape(north,x5x5 + 5xx5 + x55x + 5x5x)
</pre> <h3>the `conditional' operator:</h3>
<p>you've got the possibility of specifying complex conditions to be verified that cannot be simply expressed by other operators. In order to do that, you use the `:' operator, just after the atomic-shape specification:</p>

<pre>    shape{north, shp1:condition1,condition2,...}
</pre>
<p>The conditions use the letters (s,h,d,c) as variables for the suit lengths, and the usual C-operators (*,+,-,/,&gt;,&lt;,==,!,?, and so on). Note that the `,' stands for the `and-logical' operator. You can use `or' for the `or-logical' operator.</p>

<pre>    shape{north, 4+s4+h(xx):d&gt;c,h+s==10}
 --&gt;shape(north,6421 + 6430 + 5521 + 5530 + 4621 + 4630)
</pre> <h2>EXAMPLES</h2>
<dl> 
<dt>a balanced hand</dt> 
<dd> <pre> (3+3+3+2+)
    </pre> </dd> 
<dt>a french 1H opening</dt> 
<dd> <pre> x5+xx:h&gt;s,h&gt;=d,h&gt;=c
    </pre> </dd> 
<dt>my No_trump opening</dt> 
<dd> <pre> hn = hcp(north)
 n1NT = (hn &gt; 14 and hn &lt; 18 and shape{north, 5m(332) + 5m2s(42)} )
     or (hn &gt; 13 and hn &lt; 17 and shape{north, 6m(322)}            )
     or (hn &gt; 15 and hn &lt; 18 and shape{north, 5M(332)}            )
     or (hn &gt; 15 and hn &lt; 19 and shape{north, (4432) + (4333)}    )
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dealer</b>(6), <i>/usr/share/doc/dealer/Manual</i>.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Francois Dellacherie</dt> 
 
<dt>Manpage: Christoph Berg &lt;cb@df7cb.de&gt;</dt> 

</dl> <h2>LICENSE</h2>
<p>This program is hereby put in the public domain. Do with it whatever you want, but I would like you not to redistribute it in modified form without mentioning the fact of modification. I will accept bug reports and modification requests, without any obligation of course, but fixing bugs someone else put in is beyond me.</p>
