---
title: "vmatchselect(1)"
name: "vmatchselect"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmatchselect/"
description: "vmatchselect – sort and select matches"
---

<p>vmatchselect – sort and select matches</p> <h2>SYNOPSIS</h2>
<pre><code>vmatchselect [options] matchfile</code></pre><h2>DESCRIPTION</h2>
<p><b>vmatchselect</b> allows one to select interesting matches from the output of vmatch as specified by user-defined criteria. It delivers matches of chosen length, degeneracy or significance into further analysis routines.</p>
<p><b>vmatchselect</b> removes from the input all those matches that are contained in another match. To do this efficiently, the matches are sorted by their position in the database sequence, and hence in the order in which the matches are output, unless the user specifies otherwise. Moreover, the sequences of the virtual suffix tree for which the match filewas produced can be clustered according to the matches. The input for <b>vmatchselect</b> is a file produced by vmatch, called a match file.</p>
<p>The output of <b>vmatchselect</b> goes to standard output and is sorted in ascending order of the positions of the left instance of a match. Two matches where the left instance occurs at the same position, are sorted in descending order of their length. Two matches of the same length where the left instance occurs in the same position, are sorted in ascending order of the position of the right instance of the match.</p>
<p><b>vmatchselect</b> provides a subset of the options of <b>vmatch</b>. The main difference to <b>vmatch</b> is that <b>vmatchselect</b> gets the matches from a match file, while <b>vmatch</b> computes the matches from scratch. Therefore options specifying the index and/or the query sequences to be matched, as well as options specifying how to match are not available in <b>vmatchselect</b>. The options of <b>vmatchselect</b> have the same meaning as in the program <b>vmatch</b>. Thus, for a description, see the corresponding documentation. Note that <b>vmatchselect</b> also supports the option &quot;-dbcluster&quot;. If <b>vmatchselect</b> is called with this option, then it parses the given match file and performs single linkage clustering based on the matches in this file. Thus <b>vmatch</b> and <b>vmatchselect</b> can perform hierarchical clustering. In a first step an initial set of matches with loose matching criteria is computed, using <b>vmatch</b>. Then one clusters these matches by calling <b>vmatchselect</b>. In a second round one applies more strict choices for the matches by the using the options &quot;-l&quot;, &quot;-leastscore&quot;, &quot;-evalue&quot;, or &quot;-identity&quot;, etc. This facilitates stepwise refinement of clusters without much computational effort and no new index construction for the sequence of a cluster. The output of <b>vmatchselect</b> is the same as the output of <b>vmatch</b>.</p> <h2>OPTIONS</h2>
<p><b>-dbcluster</b> &lt;args&gt;</p>
<p>Cluster the database sequences.</p>
<p>•first argument is percentage of shorter string to be included in match,</p>

<p>•second argument is percentage of larger string to be included in match,</p>

<p>•third optional argument is filenameprefix,</p>

<p>•fourth optional argument is (minclustersize, maxclustersize)</p> <p><b>-nonredundant</b></p>
<p>Generate file with non-redundant set of sequences; only works together with option <b>-dbcluster</b>.</p>
<p><b>-selfun</b> &lt;file&gt;</p>
<p>Specify shared object file containing selection function.</p>
<p><b>-l</b> &lt;length&gt;</p>
<p>Specify that match must have the given length, optionally specify minimum and maximum size of gaps between repeat instances.</p>
<p><b>-leastscore</b> &lt;score&gt;</p>
<p>Specify the minimum score of a match.</p>
<p><b>-evalue</b> &lt;value&gt;</p>
<p>Specify the maximum E-value of a match.</p>
<p><b>-identity</b> &lt;value&gt;</p>
<p>Specify minimum identity of match in range [1..100%].</p>
<p><b>-sort</b> &lt;mode&gt;</p>
<p>Sort the matches, additional argument is mode: la: ascending order of length ld: descending order of length ia: ascending order of first position id: descending order of first position ja: ascending order of second position jd: descending order of second position ea: ascending order of Evalue ed: descending order of Evalue sa: ascending order of score sd: descending order of score ida: ascending order of identity idd: descending order of identity</p>
<p><b>-best</b> &lt;n&gt;</p>
<p>Show the best matches (those with smallest E-values), default is best 50.</p>
<p><b>-s</b></p>
<p>Show the alignment of matching sequences.</p>
<p><b>-showdesc</b></p>
<p>Show sequence description of match.</p>
<p><b>-f</b></p>
<p>Show filename where match occurs.</p>
<p><b>-absolute</b></p>
<p>Show absolute positions.</p>
<p><b>-nodist</b></p>
<p>Do not show distance of match.</p>
<p><b>-noevalue</b></p>
<p>Do not show E-value of match.</p>
<p><b>-noscore</b></p>
<p>Do not show score of match.</p>
<p><b>-noidentity</b></p>
<p>Do not show identity of match.</p>
<p><b>-v</b></p>
<p>Verbose mode.</p>
<p><b>-version</b></p>
<p>Show the version of the Vmatch package.</p>
<p><b>-help</b></p>
<p>Show help.</p> <h2>SEE ALSO</h2>
<p>vmatch(1)</p>
