---
title: "filter.pl(1)"
name: "filter-pl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filter-pl/"
description: "filter.pl – filters output from murasaki based on various filters"
---

<p>filter.pl – filters output from murasaki based on various filters</p> <h2>SYNOPSIS</h2>
<pre><code>filter.pl [options] &lt;detailed murasaki ailgnment file&gt; [output file]</code></pre><h2>OPTIONS</h2>
<pre> Filtering options:
Filtering can be performed on &quot;length&quot;, &quot;hits&quot;, &quot;tfidf&quot;, or &quot;score&quot;.
You can filter by either setting either a &quot;min&quot; or &quot;max&quot;.
For example: &quot;--minlength 50&quot; filters out any anchors with an average
length shorter than 50. (average length is used because an anchor
may be different sizes on different sequences).
Filters can also use the average(x), standard deviation(s),
variance(v), or anchor count(a) in an expression to set a filter.
For example: &quot;--minscore=2x&quot; sets the minimum score threshold to
twice the average score. &quot;--minlength=x+s/2&quot; sets the minimum length
threshold to the average length plus half a standard deviation.
 Input modification:
 &quot;--widen=500&quot; =&gt; extends each anchor 500 bases in both directions
 &quot;--randomwiden=500&quot; =&gt; extends each anchor 500 bases _at random_
   (ie: to compare to --widen)
 Output options:
 &quot;--statdump&quot; =&gt; dump all available stats into 1 file with a header row
 &quot;--dumpstats tfidf,length&quot; =&gt; dumps stats tfidf and length to separate files
                               one line per anchor
 &quot;--dumpstats&quot; =&gt; assumes &quot;--dumpstats all&quot;
 Plot options:
filter.pl can plot any or all of the statistics gathered by using
the &quot;--plot&quot; option.
 Examples:
 &quot;--plot hits,length&quot; =&gt; plots both hits and length
 &quot;--plot&quot; =&gt; assumes &quot;--plot all&quot;
 &quot;--plotopts&quot; allows setting of various gnuplot and special plot options.
Different statistics can be targeted separately by prefixing the setting
name with the statistic(s) of your choice followed by a &quot;.&quot;
For example:
  &quot;--plotopts hits,length.flatx&quot; =&gt; disables the log scale on the x axis
                                    of the hits and length plots only
  &quot;--plotopts with=points&quot; =&gt; uses points instead of bars on all plots
  &quot;--plotopts &lt;gnuplot option&gt;=&lt;value&gt;&quot; =&gt; can be used to set arbitrary
       gnuplot options of the form &quot;set &lt;gnuplot option&gt; &lt;value&gt;&quot;
 &quot;--bins&quot; can be used to specify the number of bins.
 &quot;--nobins&quot; turns off binning and plots a raw (likely bumpy) histogram
 &quot;--showall=crop&quot; sends all data to gnuplot even on logscale plots (by
    default for logscale plots values &lt;=1 at the extreme right end are
    chopped off because they don't show up in gnuplot (1 is the baseline)
    but they  do affect the visible range, and thus causes some scrunching.
 &quot;--showall=scale&quot; manually sets to the X and Y ranges to the range of the
    data (so 1's are visibly different from 0's).
 &quot;--showall=&lt;anything else&gt;&quot; disables scaling/cropping
</pre>
<p>The Gnuplot commands for generating the plots are also dumped to &lt;something&gt;.&lt;stat-type&gt;.plot and can be run interactively in gnuplot by typing: load &quot;&lt;something&gt;.&lt;stat-type&gt;.plot&quot;</p>

<pre> Statistical Options:
 &quot;--all/--quick&quot; =&gt; standard deviation calculations require a second
    pass through the data, and as histogram plots are generally much
    more useful than a standard deviation statistic (especially considering
    not all of these statistics may be gaussian), so unless one of your
    constraints calls for standard deviation, this calculation is skipped.
    It can be forced by applying --all. (--quick is the default)
 &quot;--nodetails&quot; =&gt; disables reconstruction of term indicies (this will
    disable tfidf stats).
 &quot;--tags&quot; =&gt; enables reading of annotation.
    This produces &quot;good, miss, shuffle&quot; stats (which can also be plotted)
    and specificity/sensitivity information
 &quot;--notags&quot; =&gt; disables reading of annotation (by default)
 COG/KOG Statistics:
 At any rate:
 &quot;--kogfile=path/to/kog&quot; =&gt; enables kog-based alignment
 &quot;--kogmap 3=hsa&quot; =&gt; forces sequence 3 (note: sequences are 0 indexed) to
    be assigned to the &quot;hsa&quot; kog. If the file name includes one of the
    kog species abbreviations, it is assumed to belong to that kog.
 Debugging:
 &quot;--linear&quot; =&gt; forces linear scans for CDS's instead of binary searches
    (if this returns different results, it means something is very wrong)
 [output file]:
If the input filename is of the form &lt;something&gt;.anchors.details, then the
[output file] defaults to &lt;something&gt;.filtered.
</pre>
<p>Incidentally, if you don't provide a &lt;something&gt;.anchors.details file, it probably won't work anyway...</p> <h2>DESCRIPTION</h2>
<p>Filters murasaki alignments based on various statistics. Various statistics can be plotted using --plot. Annotation data is processed from input files using BioPerl.</p>
<p>ROC data can be calculated using KOG data (which is much more reliable than just gene names). To do so you need to specify a KOG data file which can be downloaded from the COG database at: http://www.ncbi.nlm.nih.gov/COG/ You'll be looking for either the &quot;whog&quot; file for COGs or the &quot;kog&quot; file on the KOG side. KOG locus naming sometimes differs from GBK file to file, and locus names are sometimes missing, so KOG based assessment is currently best effort (capitalization is ignored, locii which don't appear in the annotation are ignored, and domain-specific _x endings are ignored).</p>
