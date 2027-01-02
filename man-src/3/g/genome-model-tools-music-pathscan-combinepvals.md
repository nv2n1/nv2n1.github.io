---
title: "Genome::Model::Tools::Music::PathScan::CombinePvals(3)"
name: "genome-model-tools-music-pathscan-combinepvals"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-pathscan-combinepvals/"
description: "CombinePvals – combining probabilities from independent tests of significance into a single aggregate figure"
---

<p>CombinePvals – combining probabilities from independent tests of significance into a single aggregate figure</p> <h2>SYNOPSIS</h2>
<pre><code>        use CombinePvals;
        my $obj = CombinePvals-&gt;new ($reference_to_list_of_pvals);
        my $pval = $obj-&gt;method_name;
        my $pval = $obj-&gt;method_name (@arguments);</code></pre><h2>DESCRIPTION</h2>
<p>There are a variety of circumstances under which one might have a number of different kinds of tests and/or separate instances of the same kind of test for one particular null hypothesis, where each of these tests returns a p-value. The problem is how to properly condense this list of probabilities into a single value so as to be able to make a statistical inference, e.g. whether to reject the null hypothesis. This problem was examined heavily starting about the 1930s, during which time numerous mathematical contintencies were treated, e.g. dependence vs. independence of tests, optimality, inter-test weighting, computational efficiency, continuous vs. discrete tests and combinations thereof, etc. There is quite a large mathematical literature on this topic (see &quot;REFERENCES&quot; below) and any one particular situation might incur some of the above subtleties. This package concentrates on some of the more straightforward scenarios, furnishing various methods for combining p-vals. The main consideration will usually be the trade-off between the exactness of the p-value (according to strict frequentist modeling) and the computational efficiency, or even its actual feasibility. Tests should be chosen with this factor in mind.</p>
<p>Note also that this scenario of combining p-values (many tests of a single hypothesis) is fundamentally different from that where a given hypothesis is tested multiple times. The latter instance usually calls for some method of multiple testing correction.</p> <h2>REFERENCES</h2>
<p>Here is an abbreviated list of the substantive works on the topic of combining probabilities.</p>
<ul> <li>Birnbaum, A. (1954) <i>Combining Independent Tests of Significance</i>, Journal of the American Statistical Association <b>49</b>(267), 559-574.</li> <li>David, F. N. and Johnson, N. L. (1950) <i>The Probability Integral Transformation When the Variable is Discontinuous</i>, Biometrika <b>37</b>(1/2), 42-49.</li> <li>Fisher, R. A. (1958) <i>Statistical Methods for Research Workers</i>, 13-th Ed. Revised, Hafner Publishing Co., New York.</li> <li>Lancaster, H. O. (1949) <i>The Combination of Probabilities Arising from Data in Discrete Distributions</i>, Biometrika <b>36</b>(3/4), 370-382.</li> <li>Littell, R. C. and Folks, J. L. (1971) <i>Asymptotic Optimality of Fisher's Method of Combining Independent Tests</i>, Journal of the American Statistical Association <b>66</b>(336), 802-806.</li> <li>Pearson, E. S. (1938) <i>The Probability Integral Transformation for Testing Goodness of Fit and</i> <i>Combining Independent Tests of Significance</i>, Biometrika <b>30</b>(12), 134-148.</li> <li>Pearson, E. S. (1950) <i>On Questions Raised by the Combination of Tests Based on Discontonuous</i> <i>Distributions</i>, Biometrika <b>37</b>(3/4), 383-398.</li> <li>Pearson, K. (1933) <i>On a Method of Determining Whether a Sample Of Size N Supposed to</i> <i>Have Been Drawn From a Parent Population Having a Known Probability</i> <i>Integral Has Probably Been Drawn at Random</i> Biometrika <b>25</b>(3/4), 379-410.</li> <li>Van Valen, L. (1964) <i>Combining the Probabilities from Significance Tests</i>, Nature <b>201</b>(4919), 642.</li> <li>Wallis, W. A. (1942) <i>Compounding Probabilities from Independent Significance Tests</i>, Econometrica <b>10</b>(3/4), 229-248.</li> <li>Zelen, M. and Joel, L. S. (1959) <i>The Weighted Compounding of Two Independent Significance Tests</i>, Annals of Mathematical Statistics <b>30</b>(4), 885-895.</li>
</ul> <h2>AUTHOR</h2>
<p>Michael C. Wendl</p>
<p>mwendl@wustl.edu</p>
<p>Copyright (C) 2009 Washington University</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>GENERAL REMARKS ON METHODS</h2>
<p>The available methods are listed below. Each of computational techniques assumes that tests, as well as their associated p-values, are independent of one another and none considers any form of differential weighting.</p> <h2>CONSTRUCTOR METHODS</h2>
<p>These methods return an object in the CombinePvals class.</p> <h3>new</h3>
<p>This is the usual object constructor, which takes a mandatory, but otherwise un-ordered (reference to a) list of the p-values obtained by a set of independent tests.</p>

<pre>        my $obj = CombinePvals-&gt;new ([0.103, 0.078, 0.03, 0.2,...]);
</pre>
<p>The method checks to make sure that all elements are actual p-values, i.e. they are real numbers and they have values bounded by 0 and 1.</p> <h2>EXACT ENUMERATIVE PROCEDURES FOR STRICTLY DISCRETE DISTRIBUTIONS</h2>
<p>When all the individual p-vals are derived from tests based on discrete distributions, the &quot;standard&quot; continuum methods cannot be used in the strictest sense. Both Wallis (1942) and Lancaster (1949) discuss the option of full enumeration, which will only be feasible when there are a limited number of p-values and their range is not too large. Feasibility experiments are suggested, depending upon the type of hardware and size of calculation.</p> <h3>exact_enum_arbitrary</h3>
<p>This routine is designed for combining p-values from completely arbitrary discrete probability distributions. It takes a list-of-lists data structure, each list being the probability tails <i>ordered from most extreme to least extreme</i> (i.e. as a probability cumulative density function) associated with each individual test. However, the ordering of the lists themselves is not important. For instance, Wallis (1942) gives the example of two binomials, a one-tailed test having tail values of 0.0625, 0.3125, 0.6875, 0.9375, and 1, and a two-tailed test having tail values 0.125, 0.625, and 1. We would then call this method using</p>

<pre>        my $pval = $obj-&gt;exact_enum_arbitrary (
           [0.0625, 0.3125, 0.6875, 0.9375, 1],
           [0.125, 0.625, 1]
        );
</pre>
<p>The internal computational method is relatively straightforard and described in detail by Wallis (1942). Note that this method does &quot;all-by-all&quot; multiplication, so it is the least efficient, although entirely exact.</p> <h3>exact_enum_identical</h3>
<p>This routine is designed for combining a set of p-values that all come from a single probability distribution.</p>

<pre>        NOT IMPLEMENTED YET
</pre> <h2>TRANSFORMS FOR CONTINUOUS DISTRIBUTIONS</h2>
<p>The mathematical literature furnishes several straightforward options for combining p-vals if all of the distributions underlying all of the individual tests are continuous.</p> <h3>fisher_chisq_transform</h3>
<p>This routine implements R.A. Fisher's (1958, originally 1932) chi-square transform method for combining p-vals from continuous distributions, which is essentially a CPU-efficient approximation of K. Pearson's log-based result (see e.g. Wallis (1942) pp 232). Note that the underlying distributions are not actually relevant, so no arguments are passed.</p>

<pre>        my $pval = $obj-&gt;fisher_chisq_transform;
</pre>
<p>This is certainly the fastest and easiest method for combining p-vals, but its accuracy for discrete distributions will not usually be very good. For such cases, an exact or a corrected method are better choices.</p> <h2>CORRECTION PROCEDURES FOR DISCRETE DISTRIBUTIONS: LANCASTER'S MODELS</h2>
<p>Enumerative procedures quickly become infeasible if the number of tests and/or the support of each test grow large. A number of procedures have been described for correcting the methodologies designed for continuum testing, mostly in the context of applying so-called continuity corrections. Essentially, these seek to &quot;spread&quot; dicrete data out into a pseudo-continuous configuration as appropriate as possible, and then apply standard transforms. Accuracy varies and should be suitably established in each case.</p>
<p>The methods in this section are due to H.O. Lancaster (1949), who discussed two corrections based upon the idea of describing how a chi-square transformed statistic varies between the points of a discrete distribution. Unfortunately, these methods require one to pass some extra information to the routines, i.e. not only the CDF (the p-val of each test), but the CDF value associated with the next-most-extreme statistic. These two pieces of information are the basis of interpolating. For example, if an underlying distribution has the possible tail values of 0.0625, 0.3125, 0.6875, 0.9375, 1 and the test itself has a value of 0.6875, then you would pass <i>both</i> 0.3125 <i>and</i> 0.6875 to the routine. <i>In all cases, the lower value, i.e. the more</i> <i>extreme one, precedes higher value in the argument</i> <i>list.</i> While there generally will be some extra inconvenience in obtaining this information, the accuracy is much improved over Fisher's method.</p> <h3>lancaster_mean_corrected_transform</h3>
<p>This method is based on the mean value of the chi-squared transformed statistic.</p>

<pre>        my $pval = $obj-&gt;lancaster_mean_corrected_transform (@cdf_pairs);
</pre>
<p>Its accuracy is good, but the method is not strictly defined if one of the tests has either the most extreme or second-to-most-extreme statistic.</p> <h3>lancaster_median_corrected_transform</h3>
<p>This method is based on the median value of the chi-squared transformed statistic.</p>

<pre>        my $pval = $obj-&gt;lancaster_median_corrected_transform (@cdf_pairs);
</pre>
<p>Its accuracy may sometimes be not quite as good as when using the average, but the method is strictly defined for <i>all</i> values of the statistic.</p> <h3>lancaster_mixed_corrected_transform</h3>
<p>This method is a mixture of both the mean and median methods. Specifically, mean correction is used wherever it is well-defined, otherwise median correction is used.</p>

<pre>        my $pval = $obj-&gt;lancaster_mixed_corrected_transform (@cdf_pairs);
</pre>
<p>This will be a good way to handle certain cases.</p> <h3>additional methods</h3>
<p>The basic functionality of this package is encompassed in the methods described above. However, some lower-level functions can also sometimes be useful.</p>
<p><i>exact_enum_arbitrary_2</i></p>
<p>Hard-wired precursor of <i>exact_enum_arbitrary</i> for 2 distributions. Does no pre-checking, but may be useful for comparing to the output of the general program.</p>
<p><i>exact_enum_arbitrary_3</i></p>
<p>Hard-wired precursor of <i>exact_enum_arbitrary</i> for 3 distributions. Does no pre-checking, but may be useful for comparing to the output of the general program.</p>
<p><i>binom_coeffs</i></p>
<p>Calculates the binomial coefficients needed in the binomial (convolution) approximate solution.</p>

<pre>        $pmobj-&gt;binom_coeffs;
</pre>
<p>The internal data structure is essentially the symmetric half of the appropriately-sized Pascal triangle. Considerable memory is saved by not storing the full triangle.</p>
