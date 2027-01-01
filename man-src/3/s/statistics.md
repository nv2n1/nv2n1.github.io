---
title: "statistics(3)"
name: "statistics"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics/"
description: "math::statistics – Basic statistical functions and procedures"
---

<p>math::statistics – Basic statistical functions and procedures</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math::statistics 1.6.1</p><p>::math::statistics::mean data</p><p>::math::statistics::min data</p><p>::math::statistics::max data</p><p>::math::statistics::number data</p><p>::math::statistics::stdev data</p><p>::math::statistics::var data</p><p>::math::statistics::pstdev data</p><p>::math::statistics::pvar data</p><p>::math::statistics::median data</p><p>::math::statistics::basic-stats data</p><p>::math::statistics::histogram limits values ?weights?</p><p>::math::statistics::histogram-alt limits values ?weights?</p><p>::math::statistics::corr data1 data2</p><p>::math::statistics::interval-mean-stdev data confidence</p><p>::math::statistics::t-test-mean data est_mean est_stdev alpha</p><p>::math::statistics::test-normal data significance</p><p>::math::statistics::lillieforsFit data</p><p>::math::statistics::test-Duckworth list1 list2 significance</p><p>::math::statistics::test-anova-F alpha args</p><p>::math::statistics::test-Tukey-range alpha args</p><p>::math::statistics::test-Dunnett alpha control args</p><p>::math::statistics::quantiles data confidence</p><p>::math::statistics::quantiles limits counts confidence</p><p>::math::statistics::autocorr data</p><p>::math::statistics::crosscorr data1 data2</p><p>::math::statistics::mean-histogram-limits mean stdev number</p><p>::math::statistics::minmax-histogram-limits min max number</p><p>::math::statistics::linear-model xdata ydata intercept</p><p>::math::statistics::linear-residuals xdata ydata intercept</p><p>::math::statistics::test-2x2 n11 n21 n12 n22</p><p>::math::statistics::print-2x2 n11 n21 n12 n22</p><p>::math::statistics::control-xbar data ?nsamples?</p><p>::math::statistics::control-Rchart data ?nsamples?</p><p>::math::statistics::test-xbar control data</p><p>::math::statistics::test-Rchart control data</p><p>::math::statistics::test-Kruskal-Wallis confidence args</p><p>::math::statistics::analyse-Kruskal-Wallis args</p><p>::math::statistics::test-Levene groups</p><p>::math::statistics::test-Brown-Forsythe groups</p><p>::math::statistics::group-rank args</p><p>::math::statistics::test-Wilcoxon sample_a sample_b</p><p>::math::statistics::spearman-rank sample_a sample_b</p><p>::math::statistics::spearman-rank-extended sample_a sample_b</p><p>::math::statistics::kernel-density data opt -option value ...</p><p>::math::statistics::bootstrap data sampleSize ?numberSamples?</p><p>::math::statistics::wasserstein-distance prob1 prob2</p><p>::math::statistics::kl-divergence prob1 prob2</p><p>::math::statistics::logistic-model xdata ydata</p><p>::math::statistics::logistic-probability coeffs x</p><p>::math::statistics::tstat dof ?alpha?</p><p>::math::statistics::mv-wls weights_and_values</p><p>::math::statistics::mv-ols values</p><p>::math::statistics::pdf-normal mean stdev value</p><p>::math::statistics::pdf-lognormal mean stdev value</p><p>::math::statistics::pdf-exponential mean value</p><p>::math::statistics::pdf-uniform xmin xmax value</p><p>::math::statistics::pdf-triangular xmin xmax value</p><p>::math::statistics::pdf-symmetric-triangular xmin xmax value</p><p>::math::statistics::pdf-gamma alpha beta value</p><p>::math::statistics::pdf-poisson mu k</p><p>::math::statistics::pdf-chisquare df value</p><p>::math::statistics::pdf-student-t df value</p><p>::math::statistics::pdf-gamma a b value</p><p>::math::statistics::pdf-beta a b value</p><p>::math::statistics::pdf-weibull scale shape value</p><p>::math::statistics::pdf-gumbel location scale value</p><p>::math::statistics::pdf-pareto scale shape value</p><p>::math::statistics::pdf-cauchy location scale value</p><p>::math::statistics::pdf-laplace location scale value</p><p>::math::statistics::pdf-kumaraswamy a b value</p><p>::math::statistics::pdf-negative-binomial r p value</p><p>::math::statistics::cdf-normal mean stdev value</p><p>::math::statistics::cdf-lognormal mean stdev value</p><p>::math::statistics::cdf-exponential mean value</p><p>::math::statistics::cdf-uniform xmin xmax value</p><p>::math::statistics::cdf-triangular xmin xmax value</p><p>::math::statistics::cdf-symmetric-triangular xmin xmax value</p><p>::math::statistics::cdf-students-t degrees value</p><p>::math::statistics::cdf-gamma alpha beta value</p><p>::math::statistics::cdf-poisson mu k</p><p>::math::statistics::cdf-beta a b value</p><p>::math::statistics::cdf-weibull scale shape value</p><p>::math::statistics::cdf-gumbel location scale value</p><p>::math::statistics::cdf-pareto scale shape value</p><p>::math::statistics::cdf-cauchy location scale value</p><p>::math::statistics::cdf-F nf1 nf2 value</p><p>::math::statistics::cdf-laplace location scale value</p><p>::math::statistics::cdf-kumaraswamy a b value</p><p>::math::statistics::cdf-negative-binomial r p value</p><p>::math::statistics::empirical-distribution values</p><p>::math::statistics::random-normal mean stdev number</p><p>::math::statistics::random-lognormal mean stdev number</p><p>::math::statistics::random-exponential mean number</p><p>::math::statistics::random-uniform xmin xmax number</p><p>::math::statistics::random-triangular xmin xmax number</p><p>::math::statistics::random-symmetric-triangular xmin xmax number</p><p>::math::statistics::random-gamma alpha beta number</p><p>::math::statistics::random-poisson mu number</p><p>::math::statistics::random-chisquare df number</p><p>::math::statistics::random-student-t df number</p><p>::math::statistics::random-beta a b number</p><p>::math::statistics::random-weibull scale shape number</p><p>::math::statistics::random-gumbel location scale number</p><p>::math::statistics::random-pareto scale shape number</p><p>::math::statistics::random-cauchy location scale number</p><p>::math::statistics::random-laplace location scale number</p><p>::math::statistics::random-kumaraswamy a b number</p><p>::math::statistics::random-negative-binomial r p number</p><p>::math::statistics::histogram-uniform xmin xmax limits number</p><p>::math::statistics::incompleteGamma x p ?tol?</p><p>::math::statistics::incompleteBeta a b x ?tol?</p><p>::math::statistics::estimate-pareto values</p><p>::math::statistics::estimate-exponential values</p><p>::math::statistics::estimate-laplace values</p><p>::math::statistics::estimante-negative-binomial r values</p><p>::math::statistics::filter varname data expression</p><p>::math::statistics::map varname data expression</p><p>::math::statistics::samplescount varname list expression</p><p>::math::statistics::subdivide</p><p>::math::statistics::plot-scale canvas xmin xmax ymin ymax</p><p>::math::statistics::plot-xydata canvas xdata ydata tag</p><p>::math::statistics::plot-xyline canvas xdata ydata tag</p><p>::math::statistics::plot-tdata canvas tdata tag</p><p>::math::statistics::plot-tline canvas tdata tag</p><p>::math::statistics::plot-histogram canvas counts limits tag</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>math::statistics</b> package contains functions and procedures for basic statistical data analysis, such as:</p>
<ul> <li>Descriptive statistical parameters (mean, minimum, maximum, standard deviation)</li> <li>Estimates of the distribution in the form of histograms and quantiles</li> <li>Basic testing of hypotheses</li> <li>Probability and cumulative density functions</li>
</ul>
<p>It is meant to help in developing data analysis applications or doing ad hoc data analysis, it is not in itself a full application, nor is it intended to rival with full (non-)commercial statistical packages.</p>
<p>The purpose of this document is to describe the implemented procedures and provide some examples of their usage. As there is ample literature on the algorithms involved, we refer to relevant text books for more explanations. The package contains a fairly large number of public procedures. They can be distinguished in three sets: general procedures, procedures that deal with specific statistical distributions, list procedures to select or transform data and simple plotting procedures (these require Tk). <i>Note:</i> The data that need to be analyzed are always contained in a simple list. Missing values are represented as empty list elements. <i>Note:</i> With version 1.0.1 a mistake in the procs <i>pdf-lognormal</i>, <i>cdf-lognormal</i> and <i>random-lognormal</i> has been corrected. In previous versions the argument for the standard deviation was actually used as if it was the variance.</p> <h2>GENERAL PROCEDURES</h2>
<p>The general statistical procedures are:</p>
<dl> 
<dt><b>::math::statistics::mean</b> <i>data</i></dt> 
<dd>Determine the <i>mean</i> value of the given list of data.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::min</b> <i>data</i></dt> 
<dd>Determine the <i>minimum</i> value of the given list of data.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::max</b> <i>data</i></dt> 
<dd>Determine the <i>maximum</i> value of the given list of data.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::number</b> <i>data</i></dt> 
<dd>Determine the <i>number</i> of non-missing data in the given list</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::stdev</b> <i>data</i></dt> 
<dd>Determine the <i>sample standard deviation</i> of the data in the given list</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::var</b> <i>data</i></dt> 
<dd>Determine the <i>sample variance</i> of the data in the given list</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pstdev</b> <i>data</i></dt> 
<dd>Determine the <i>population standard deviation</i> of the data in the given list</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pvar</b> <i>data</i></dt> 
<dd>Determine the <i>population variance</i> of the data in the given list</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::median</b> <i>data</i></dt> 
<dd>Determine the <i>median</i> of the data in the given list (Note that this requires sorting the data, which may be a costly operation)</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::basic-stats</b> <i>data</i></dt> 
<dd>Determine a list of all the descriptive parameters: mean, minimum, maximum, number of data, sample standard deviation, sample variance, population standard deviation and population variance. <p>(This routine is called whenever either or all of the basic statistical parameters are required. Hence all calculations are done and the relevant values are returned.)</p> </dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::histogram</b> <i>limits</i> <i>values</i> ?weights?</dt> 
<dd>Determine histogram information for the given list of data. Returns a list consisting of the number of values that fall into each interval. (The first interval consists of all values lower than the first limit, the last interval consists of all values greater than the last limit. There is one more interval than there are limits.) <p>Optionally, you can use weights to influence the histogram.</p> </dd>
</dl> <dl> 
<dt>list <i>limits</i></dt> 
<dd>- List of upper limits (in ascending order) for the intervals of the histogram.</dd> 
<dt>list <i>values</i></dt> 
<dd>- List of data</dd> 
<dt>list <i>weights</i></dt> 
<dd>- List of weights, one weight per value</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::histogram-alt</b> <i>limits</i> <i>values</i> ?weights?</dt> 
<dd>Alternative implementation of the histogram procedure: the open end of the intervals is at the lower bound instead of the upper bound.</dd>
</dl> <dl> 
<dt>list <i>limits</i></dt> 
<dd>- List of upper limits (in ascending order) for the intervals of the histogram.</dd> 
<dt>list <i>values</i></dt> 
<dd>- List of data</dd> 
<dt>list <i>weights</i></dt> 
<dd>- List of weights, one weight per value</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::corr</b> <i>data1</i> <i>data2</i></dt> 
<dd>Determine the correlation coefficient between two sets of data.</dd>
</dl> <dl> 
<dt>list <i>data1</i></dt> 
<dd>- First list of data</dd> 
<dt>list <i>data2</i></dt> 
<dd>- Second list of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::interval-mean-stdev</b> <i>data</i> <i>confidence</i></dt> 
<dd>Return the interval containing the mean value and one containing the standard deviation with a certain level of confidence (assuming a normal distribution)</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of raw data values (small sample)</dd> 
<dt>float <i>confidence</i></dt> 
<dd>- Confidence level (0.95 or 0.99 for instance)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::t-test-mean</b> <i>data</i> <i>est_mean</i> <i>est_stdev</i> <i>alpha</i></dt> 
<dd>Test whether the mean value of a sample is in accordance with the estimated normal distribution with a certain probability. Returns 1 if the test succeeds or 0 if the mean is unlikely to fit the given distribution.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of raw data values (small sample)</dd> 
<dt>float <i>est_mean</i></dt> 
<dd>- Estimated mean of the distribution</dd> 
<dt>float <i>est_stdev</i></dt> 
<dd>- Estimated stdev of the distribution</dd> 
<dt>float <i>alpha</i></dt> 
<dd>- Probability level (0.95 or 0.99 for instance)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-normal</b> <i>data</i> <i>significance</i></dt> 
<dd>Test whether the given data follow a normal distribution with a certain level of significance. Returns 1 if the data are normally distributed within the level of significance, returns 0 if not. The underlying test is the Lilliefors test. Smaller values of the significance mean a stricter testing.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of raw data values</dd> 
<dt>float <i>significance</i></dt> 
<dd>- Significance level (one of 0.01, 0.05, 0.10, 0.15 or 0.20). For compatibility reasons the values &quot;1-significance&quot;, 0.80, 0.85, 0.90, 0.95 or 0.99 are also accepted.</dd>
</dl> <p>Compatibility issue: the original implementation and documentation used the term &quot;confidence&quot; and used a value 1-significance (see ticket 2812473fff). This has been corrected as of version 0.9.3.</p>

<dl> 
<dt><b>::math::statistics::lillieforsFit</b> <i>data</i></dt> 
<dd>Returns the goodness of fit to a normal distribution according to Lilliefors. The higher the number, the more likely the data are indeed normally distributed. The test requires at least <i>five</i> data points.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of raw data values</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Duckworth</b> <i>list1</i> <i>list2</i> <i>significance</i></dt> 
<dd>Determine if two data sets have the same median according to the Tukey-Duckworth test. The procedure returns 0 if the medians are unequal, 1 if they are equal, -1 if the test can not be conducted (the smallest value must be in a different set than the greatest value). # # Arguments: # list1 Values in the first data set # list2 Values in the second data set # significance Significance level (either 0.05, 0.01 or 0.001) # # Returns: Test whether the given data follow a normal distribution with a certain level of significance. Returns 1 if the data are normally distributed within the level of significance, returns 0 if not. The underlying test is the Lilliefors test. Smaller values of the significance mean a stricter testing.</dd>
</dl> <dl> 
<dt>list <i>list1</i></dt> 
<dd>- First list of data</dd> 
<dt>list <i>list2</i></dt> 
<dd>- Second list of data</dd> 
<dt>float <i>significance</i></dt> 
<dd>- Significance level (either 0.05, 0.01 or 0.001)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-anova-F</b> <i>alpha</i> <i>args</i></dt> 
<dd>Determine if two or more groups with normally distributed data have the same means. The procedure returns 0 if the means are likely unequal, 1 if they are. This is a one-way ANOVA test. The groups may also be stored in a nested list: The procedure returns a list of the comparison results for each pair of groups. Each element of this list contains: the index of the first group and that of the second group, whether the means are likely to be different (1) or not (0) and the confidence interval the conclusion is based on. The groups may also be stored in a nested list:</dd>
</dl> <pre>    test-anova-F 0.05 $A $B $C
    #
    # Or equivalently:
    #
    test-anova-F 0.05 [list $A $B $C]
</pre> <dl> 
<dt>float <i>alpha</i></dt> 
<dd>- Significance level</dd> 
<dt>list <i>args</i></dt> 
<dd>- Two or more groups of data to be checked</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Tukey-range</b> <i>alpha</i> <i>args</i></dt> 
<dd>Determine if two or more groups with normally distributed data have the same means, using Tukey's range test. It is complementary to the ANOVA test. The procedure returns a list of the comparison results for each pair of groups. Each element of this list contains: the index of the first group and that of the second group, whether the means are likely to be different (1) or not (0) and the confidence interval the conclusion is based on. The groups may also be stored in a nested list, just as with the ANOVA test.</dd>
</dl> <dl> 
<dt>float <i>alpha</i></dt> 
<dd>- Significance level - either 0.05 or 0.01</dd> 
<dt>list <i>args</i></dt> 
<dd>- Two or more groups of data to be checked</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Dunnett</b> <i>alpha</i> <i>control</i> <i>args</i></dt> 
<dd>Determine if one or more groups with normally distributed data have the same means as the group of control data, using Dunnett's test. It is complementary to the ANOVA test. The procedure returns a list of the comparison results for each group with the control group. Each element of this list contains: whether the means are likely to be different (1) or not (0) and the confidence interval the conclusion is based on. The groups may also be stored in a nested list, just as with the ANOVA test. <p>Note: some care is required if there is only one group to compare the control with:</p> </dd>
</dl> <pre>    test-Dunnett-F 0.05 $control [list $A]
</pre> <dl> 
 
<dd>Otherwise the group A is split up into groups of one element - this is due to an ambiguity.</dd>
</dl> <dl> 
<dt>float <i>alpha</i></dt> 
<dd>- Significance level - either 0.05 or 0.01</dd> 
<dt>list <i>args</i></dt> 
<dd>- One or more groups of data to be checked</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::quantiles</b> <i>data</i> <i>confidence</i></dt> 
<dd>Return the quantiles for a given set of data</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of raw data values  </dd> 
<dt>float <i>confidence</i></dt> 
<dd>- Confidence level (0.95 or 0.99 for instance) or a list of confidence levels.  </dd>
</dl> 
<dl> 
<dt><b>::math::statistics::quantiles</b> <i>limits</i> <i>counts</i> <i>confidence</i></dt> 
<dd>Return the quantiles based on histogram information (alternative to the call with two arguments)</dd>
</dl> <dl> 
<dt>list <i>limits</i></dt> 
<dd>- List of upper limits from histogram</dd> 
<dt>list <i>counts</i></dt> 
<dd>- List of counts for for each interval in histogram</dd> 
<dt>float <i>confidence</i></dt> 
<dd>- Confidence level (0.95 or 0.99 for instance) or a list of confidence levels.</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::autocorr</b> <i>data</i></dt> 
<dd>Return the autocorrelation function as a list of values (assuming equidistance between samples, about 1/2 of the number of raw data) <p>The correlation is determined in such a way that the first value is always 1 and all others are equal to or smaller than 1. The number of values involved will diminish as the &quot;time&quot; (the index in the list of returned values) increases</p> </dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- Raw data for which the autocorrelation must be determined</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::crosscorr</b> <i>data1</i> <i>data2</i></dt> 
<dd>Return the cross-correlation function as a list of values (assuming equidistance between samples, about 1/2 of the number of raw data) <p>The correlation is determined in such a way that the values can never exceed 1 in magnitude. The number of values involved will diminish as the &quot;time&quot; (the index in the list of returned values) increases.</p> </dd>
</dl> <dl> 
<dt>list <i>data1</i></dt> 
<dd>- First list of data</dd> 
<dt>list <i>data2</i></dt> 
<dd>- Second list of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::mean-histogram-limits</b> <i>mean</i> <i>stdev</i> <i>number</i></dt> 
<dd>Determine reasonable limits based on mean and standard deviation for a histogram Convenience function - the result is suitable for the histogram function.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean of the data</dd> 
<dt>float <i>stdev</i></dt> 
<dd>- Standard deviation</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of limits to generate (defaults to 8)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::minmax-histogram-limits</b> <i>min</i> <i>max</i> <i>number</i></dt> 
<dd>Determine reasonable limits based on a minimum and maximum for a histogram <p>Convenience function - the result is suitable for the histogram function.</p> </dd>
</dl> <dl> 
<dt>float <i>min</i></dt> 
<dd>- Expected minimum</dd> 
<dt>float <i>max</i></dt> 
<dd>- Expected maximum</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of limits to generate (defaults to 8)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::linear-model</b> <i>xdata</i> <i>ydata</i> <i>intercept</i></dt> 
<dd>Determine the coefficients for a linear regression between two series of data (the model: Y = A + B*X). Returns a list of parameters describing the fit</dd>
</dl> <dl> 
<dt>list <i>xdata</i></dt> 
<dd>- List of independent data</dd> 
<dt>list <i>ydata</i></dt> 
<dd>- List of dependent data to be fitted</dd> 
<dt>boolean <i>intercept</i></dt> 
<dd>- (Optional) compute the intercept (1, default) or fit to a line through the origin (0) <p>The result consists of the following list:</p> </dd>
</dl> <ul> <li>(Estimate of) Intercept A</li> <li>(Estimate of) Slope B</li> <li>Standard deviation of Y relative to fit</li> <li>Correlation coefficient R2</li> <li>Number of degrees of freedom df</li> <li>Standard error of the intercept A</li> <li>Significance level of A</li> <li>Standard error of the slope B</li> <li>Significance level of B</li>
</ul> 
<dl> 
<dt><b>::math::statistics::linear-residuals</b> <i>xdata</i> <i>ydata</i> <i>intercept</i></dt> 
<dd>Determine the difference between actual data and predicted from the linear model. <p>Returns a list of the differences between the actual data and the predicted values.</p> </dd>
</dl> <dl> 
<dt>list <i>xdata</i></dt> 
<dd>- List of independent data</dd> 
<dt>list <i>ydata</i></dt> 
<dd>- List of dependent data to be fitted</dd> 
<dt>boolean <i>intercept</i></dt> 
<dd>- (Optional) compute the intercept (1, default) or fit to a line through the origin (0)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-2x2</b> <i>n11</i> <i>n21</i> <i>n12</i> <i>n22</i></dt> 
<dd>Determine if two set of samples, each from a binomial distribution, differ significantly or not (implying a different parameter). <p>Returns the &quot;chi-square&quot; value, which can be used to the determine the significance.</p> </dd>
</dl> <dl> 
<dt>int <i>n11</i></dt> 
<dd>- Number of outcomes with the first value from the first sample.</dd> 
<dt>int <i>n21</i></dt> 
<dd>- Number of outcomes with the first value from the second sample.</dd> 
<dt>int <i>n12</i></dt> 
<dd>- Number of outcomes with the second value from the first sample.</dd> 
<dt>int <i>n22</i></dt> 
<dd>- Number of outcomes with the second value from the second sample.</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::print-2x2</b> <i>n11</i> <i>n21</i> <i>n12</i> <i>n22</i></dt> 
<dd>Determine if two set of samples, each from a binomial distribution, differ significantly or not (implying a different parameter). <p>Returns a short report, useful in an interactive session.</p> </dd>
</dl> <dl> 
<dt>int <i>n11</i></dt> 
<dd>- Number of outcomes with the first value from the first sample.</dd> 
<dt>int <i>n21</i></dt> 
<dd>- Number of outcomes with the first value from the second sample.</dd> 
<dt>int <i>n12</i></dt> 
<dd>- Number of outcomes with the second value from the first sample.</dd> 
<dt>int <i>n22</i></dt> 
<dd>- Number of outcomes with the second value from the second sample.</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::control-xbar</b> <i>data</i> ?nsamples?</dt> 
<dd>Determine the control limits for an xbar chart. The number of data in each subsample defaults to 4. At least 20 subsamples are required. <p>Returns the mean, the lower limit, the upper limit and the number of data per subsample.</p> </dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of observed data</dd> 
<dt>int <i>nsamples</i></dt> 
<dd>- Number of data per subsample</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::control-Rchart</b> <i>data</i> ?nsamples?</dt> 
<dd>Determine the control limits for an R chart. The number of data in each subsample (nsamples) defaults to 4. At least 20 subsamples are required. <p>Returns the mean range, the lower limit, the upper limit and the number of data per subsample.</p> </dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- List of observed data</dd> 
<dt>int <i>nsamples</i></dt> 
<dd>- Number of data per subsample</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-xbar</b> <i>control</i> <i>data</i></dt> 
<dd>Determine if the data exceed the control limits for the xbar chart. <p>Returns a list of subsamples (their indices) that indeed violate the limits.</p> </dd>
</dl> <dl> 
<dt>list <i>control</i></dt> 
<dd>- Control limits as returned by the &quot;control-xbar&quot; procedure</dd> 
<dt>list <i>data</i></dt> 
<dd>- List of observed data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Rchart</b> <i>control</i> <i>data</i></dt> 
<dd>Determine if the data exceed the control limits for the R chart. <p>Returns a list of subsamples (their indices) that indeed violate the limits.</p> </dd>
</dl> <dl> 
<dt>list <i>control</i></dt> 
<dd>- Control limits as returned by the &quot;control-Rchart&quot; procedure</dd> 
<dt>list <i>data</i></dt> 
<dd>- List of observed data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Kruskal-Wallis</b> <i>confidence</i> <i>args</i></dt> 
<dd>Check if the population medians of two or more groups are equal with a given confidence level, using the Kruskal-Wallis test.</dd>
</dl> <dl> 
<dt>float <i>confidence</i></dt> 
<dd>- Confidence level to be used (0-1)</dd> 
<dt>list <i>args</i></dt> 
<dd>- Two or more lists of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::analyse-Kruskal-Wallis</b> <i>args</i></dt> 
<dd>Compute the statistical parameters for the Kruskal-Wallis test. Returns the Kruskal-Wallis statistic and the probability that that value would occur assuming the medians of the populations are equal.</dd>
</dl> <dl> 
<dt>list <i>args</i></dt> 
<dd>- Two or more lists of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Levene</b> <i>groups</i></dt> 
<dd>Compute the Levene statistic to determine if groups of data have the same variance (are homoscadastic) or not. The data are organised in groups. This version uses the mean of the data as the measure to determine the deviations. The statistic is equivalent to an F statistic with degrees of freedom k-1 and N-k, k being the number of groups and N the total number of data.</dd>
</dl> <dl> 
<dt>list <i>groups</i></dt> 
<dd>- List of groups of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Brown-Forsythe</b> <i>groups</i></dt> 
<dd>Compute the Brown-Forsythe statistic to determine if groups of data have the same variance (are homoscadastic) or not. Like the Levene test, but this version uses the median of the data.</dd>
</dl> <dl> 
<dt>list <i>groups</i></dt> 
<dd>- List of groups of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::group-rank</b> <i>args</i></dt> 
<dd>Rank the groups of data with respect to the complete set. Returns a list consisting of the group ID, the value and the rank (possibly a rational number, in case of ties) for each data item.</dd>
</dl> <dl> 
<dt>list <i>args</i></dt> 
<dd>- Two or more lists of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::test-Wilcoxon</b> <i>sample_a</i> <i>sample_b</i></dt> 
<dd>Compute the Wilcoxon test statistic to determine if two samples have the same median or not. (The statistic can be regarded as standard normal, if the sample sizes are both larger than 10.) Returns the value of this statistic.</dd>
</dl> <dl> 
<dt>list <i>sample_a</i></dt> 
<dd>- List of data comprising the first sample</dd> 
<dt>list <i>sample_b</i></dt> 
<dd>- List of data comprising the second sample</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::spearman-rank</b> <i>sample_a</i> <i>sample_b</i></dt> 
<dd>Return the Spearman rank correlation as an alternative to the ordinary (Pearson's) correlation coefficient. The two samples should have the same number of data.</dd>
</dl> <dl> 
<dt>list <i>sample_a</i></dt> 
<dd>- First list of data</dd> 
<dt>list <i>sample_b</i></dt> 
<dd>- Second list of data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::spearman-rank-extended</b> <i>sample_a</i> <i>sample_b</i></dt> 
<dd>Return the Spearman rank correlation as an alternative to the ordinary (Pearson's) correlation coefficient as well as additional data. The two samples should have the same number of data. The procedure returns the correlation coefficient, the number of data pairs used and the z-score, an approximately standard normal statistic, indicating the significance of the correlation.</dd>
</dl> <dl> 
<dt>list <i>sample_a</i></dt> 
<dd>- First list of data</dd> 
<dt>list <i>sample_b</i></dt> 
<dd>- Second list of data</dd>
</dl> <dl> 
<dt><b>::math::statistics::kernel-density</b> <i>data</i> opt <i>-option value</i> ...</dt> 
<dd>Return the density function based on kernel density estimation. The procedure is controlled by a small set of options, each of which is given a reasonable default. <p>The return value consists of three lists: the centres of the bins, the associated probability density and a list of computational parameters (begin and end of the interval, mean and standard deviation and the used bandwidth). The computational parameters can be used for further analysis.</p> </dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- The data to be examined</dd> 
<dt>list <i>args</i></dt> 
<dd>- Option-value pairs:</dd>
</dl> <dl> 
<dt><b>-weights</b> <i>weights</i></dt> 
<dd>Per data point the weight (default: 1 for all data)</dd> 
<dt><b>-bandwidth</b> <i>value</i></dt> 
<dd>Bandwidth to be used for the estimation (default: determined from standard deviation)</dd> 
<dt><b>-number</b> <i>value</i></dt> 
<dd>Number of bins to be returned (default: 100)</dd> 
<dt><b>-interval</b> <i>{begin end}</i></dt> 
<dd>Begin and end of the interval for which the density is returned (default: mean +/- 3*standard deviation)</dd> 
<dt><b>-kernel</b> <i>function</i></dt> 
<dd>Kernel to be used (One of: gaussian, cosine, epanechnikov, uniform, triangular, biweight, logistic; default: gaussian)</dd>
</dl> <dl> 
<dt><b>::math::statistics::bootstrap</b> <i>data</i> <i>sampleSize</i> ?numberSamples?</dt> 
<dd>Create a subsample or subsamples from a given list of data. The data in the samples are chosen from this list - multiples may occur. If there is only one subsample, the sample itself is returned (as a list of &quot;sampleSize&quot; values), otherwise a list of samples is returned.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>List of values to chose from</dd> 
<dt>int <i>sampleSize</i></dt> 
<dd>Number of values per sample</dd> 
<dt>int <i>numberSamples</i></dt> 
<dd>Number of samples (default: 1)</dd>
</dl> <dl> 
<dt><b>::math::statistics::wasserstein-distance</b> <i>prob1</i> <i>prob2</i></dt> 
<dd>Compute the Wasserstein distance or earth mover's distance for two equidstantly spaced histograms or probability densities. The histograms need not to be normalised to sum to one, but they must have the same number of entries. <p>Note: the histograms are assumed to be based on the same equidistant intervals. As the bounds are not passed, the value is expressed in the length of the intervals.</p> </dd>
</dl> <dl> 
<dt>list <i>prob1</i></dt> 
<dd>List of values for the first histogram/probability density</dd> 
<dt>list <i>prob2</i></dt> 
<dd>List of values for the second histogram/probability density</dd>
</dl> <dl> 
<dt><b>::math::statistics::kl-divergence</b> <i>prob1</i> <i>prob2</i></dt> 
<dd>Compute the Kullback-Leibler (KL) divergence for two equidstantly spaced histograms or probability densities. The histograms need not to be normalised to sum to one, but they must have the same number of entries. <p>Note: the histograms are assumed to be based on the same equidistant intervals. As the bounds are not passed, the value is expressed in the length of the intervals.</p> <p>Note also that the KL divergence is not symmetric and that the second histogram should not contain zeroes in places where the first histogram has non-zero values.</p> </dd>
</dl> <dl> 
<dt>list <i>prob1</i></dt> 
<dd>List of values for the first histogram/probability density</dd> 
<dt>list <i>prob2</i></dt> 
<dd>List of values for the second histogram/probability density</dd>
</dl> <dl> 
<dt><b>::math::statistics::logistic-model</b> <i>xdata</i> <i>ydata</i></dt> 
<dd>Estimate the coefficients of the logistic model that fits the data best. The data consist of independent x-values and the outcome 0 or 1 for each of the x-values. The result can be used to estimate the probability that a certain x-value gives 1.</dd>
</dl> <dl> 
<dt>list <i>xdata</i></dt> 
<dd>List of values for which the success (1) or failure (0) is known</dd> 
<dt>list <i>ydata</i></dt> 
<dd>List of successes or failures corresponding to each value in <i>xdata</i>.</dd>
</dl> <dl> 
<dt><b>::math::statistics::logistic-probability</b> <i>coeffs</i> <i>x</i></dt> 
<dd>Calculate the probability of success for the value <i>x</i> given the coefficients of the logistic model.</dd>
</dl> <dl> 
<dt>list <i>coeffs</i></dt> 
<dd>List of coefficients as determine by the <b>logistic-model</b> command</dd> 
<dt>float <i>x</i></dt> 
<dd>X-value for which the probability needs to be determined</dd>
</dl> <h2>MULTIVARIATE LINEAR REGRESSION</h2>
<p>Besides the linear regression with a single independent variable, the statistics package provides two procedures for doing ordinary least squares (OLS) and weighted least squares (WLS) linear regression with several variables. They were written by Eric Kemp-Benedict.</p>
<p>In addition to these two, it provides a procedure (tstat) for calculating the value of the t-statistic for the specified number of degrees of freedom that is required to demonstrate a given level of significance.</p>
<p>Note: These procedures depend on the math::linearalgebra package.</p>
<p><i>Description of the procedures</i></p>
<dl> 
<dt><b>::math::statistics::tstat</b> <i>dof</i> ?alpha?</dt> 
<dd>Returns the value of the t-distribution t* satisfying</dd>
</dl> <pre>    P(t*)  =  1 - alpha/2
    P(-t*) =  alpha/2
</pre> <dl> 
 
<dd>for the number of degrees of freedom dof. <p>Given a sample of normally-distributed data x, with an estimate xbar for the mean and sbar for the standard deviation, the alpha confidence interval for the estimate of the mean can be calculated as</p> </dd>
</dl> <pre>      ( xbar - t* sbar , xbar + t* sbar)
</pre> <dl> 
 
<dd>The return values from this procedure can be compared to an estimated t-statistic to determine whether the estimated value of a parameter is significantly different from zero at the given confidence level.</dd>
</dl> <dl> 
<dt>int <i>dof</i></dt> 
<dd>Number of degrees of freedom</dd> 
<dt>float <i>alpha</i></dt> 
<dd>Confidence level of the t-distribution. Defaults to 0.05.</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::mv-wls</b> <i>weights_and_values</i></dt> 
<dd>Carries out a weighted least squares linear regression for the data points provided, with weights assigned to each point. <p>The linear model is of the form</p> </dd>
</dl> <pre>    y = b0 + b1 * x1 + b2 * x2 ... + bN * xN + error
</pre> <dl> 
 
<dd>and each point satisfies</dd>
</dl> <pre>    yi = b0 + b1 * xi1 + b2 * xi2 + ... + bN * xiN + Residual_i
</pre> <p>The procedure returns a list with the following elements:</p> <ul> <li>The r-squared statistic</li> <li>The adjusted r-squared statistic</li> <li>A list containing the estimated coefficients b1, ... bN, b0 (The constant b0 comes last in the list.)</li> <li>A list containing the standard errors of the coefficients</li> <li>A list containing the 95% confidence bounds of the coefficients, with each set of bounds returned as a list with two values</li>
</ul> <dl> 
 
<dd>Arguments:</dd>
</dl> <dl> 
<dt>list <i>weights_and_values</i></dt> 
<dd>A list consisting of: the weight for the first observation, the data for the first observation (as a sublist), the weight for the second observation (as a sublist) and so on. The sublists of data are organised as lists of the value of the dependent variable y and the independent variables x1, x2 to xN.</dd>
<dd><i>Example of the use:</i> The weight factors are quite simple: 0.2 for negative values to indicate we put less trust in these observations and 1.0 for all positive values.</dd></dl> <pre># Store the value of the unicode value for the &quot;+/-&quot; character
set pm &quot;\u00B1&quot;
# Provide some data
set data { 0.2 {  -.67  14.18  60.03 -7.5  }
           1.0 { 36.97  15.52  34.24 14.61 }
           0.2 {-29.57  21.85  83.36 -7.   }
           0.2 {-16.9   11.79  51.67 -6.56 }
           1.0 { 14.09  16.24  36.97 -12.84}
           1.0 { 31.52  20.93  45.99 -25.4 }
           1.0 { 24.05  20.69  50.27  17.27}
           1.0 { 22.23  16.91  45.07  -4.3 }
           1.0 { 40.79  20.49  38.92  -.73 }
           0.2 {-10.35  17.24  58.77  18.78}}
# Call the ols routine
set results [::math::statistics::mv-ols $data]
# Pretty-print the results
puts &quot;R-squared: [lindex $results 0]&quot;
puts &quot;Adj R-squared: [lindex $results 1]&quot;
puts &quot;Coefficients $pm s.e. -- \[95% confidence interval\]:&quot;
foreach val [lindex $results 2] se [lindex $results 3] bounds [lindex $results 4] {
    set lb [lindex $bounds 0]
    set ub [lindex $bounds 1]
    puts &quot;   $val $pm $se -- \[$lb to $ub\]&quot;
}
</pre> 
<dl> 
<dt><b>::math::statistics::mv-ols</b> <i>values</i></dt> 
<dd>Carries out an ordinary least squares linear regression for the data points provided. <p>This procedure simply calls ::mvlinreg::wls with the weights set to 1.0, and returns the same information.</p> </dd>
</dl>
<p><i>Example of the use:</i></p> <pre># Store the value of the unicode value for the &quot;+/-&quot; character
set pm &quot;\u00B1&quot;
# Provide some data
set data {{  -.67  14.18  60.03 -7.5  }
          { 36.97  15.52  34.24 14.61 }
          {-29.57  21.85  83.36 -7.   }
          {-16.9   11.79  51.67 -6.56 }
          { 14.09  16.24  36.97 -12.84}
          { 31.52  20.93  45.99 -25.4 }
          { 24.05  20.69  50.27  17.27}
          { 22.23  16.91  45.07  -4.3 }
          { 40.79  20.49  38.92  -.73 }
          {-10.35  17.24  58.77  18.78}}
# Call the ols routine
set results [::math::statistics::mv-ols $data]
# Pretty-print the results
puts &quot;R-squared: [lindex $results 0]&quot;
puts &quot;Adj R-squared: [lindex $results 1]&quot;
puts &quot;Coefficients $pm s.e. -- \[95% confidence interval\]:&quot;
foreach val [lindex $results 2] se [lindex $results 3] bounds [lindex $results 4] {
    set lb [lindex $bounds 0]
    set ub [lindex $bounds 1]
    puts &quot;   $val $pm $se -- \[$lb to $ub\]&quot;
}
</pre> <h2>STATISTICAL DISTRIBUTIONS</h2>
<p>In the literature a large number of probability distributions can be found. The statistics package supports:</p>
<ul> <li>The normal or Gaussian distribution as well as the log-normal distribution</li> <li>The uniform distribution - equal probability for all data within a given interval</li> <li>The exponential distribution - useful as a model for certain extreme-value distributions.</li> <li>The gamma distribution - based on the incomplete Gamma integral</li> <li>The beta distribution</li> <li>The chi-square distribution</li> <li>The student's T distribution</li> <li>The Poisson distribution</li> <li>The Pareto distribution</li> <li>The Gumbel distribution</li> <li>The Weibull distribution</li> <li>The Cauchy distribution</li> <li>The F distribution (only the cumulative density function)</li> <li>PM - binomial.</li>
</ul>
<p>In principle for each distribution one has procedures for:</p>
<ul> <li>The probability density (pdf-*)</li> <li>The cumulative density (cdf-*)</li> <li>Quantiles for the given distribution (quantiles-*)</li> <li>Histograms for the given distribution (histogram-*)</li> <li>List of random values with the given distribution (random-*)</li>
</ul>
<p>The following procedures have been implemented:</p>
<dl> 
<dt><b>::math::statistics::pdf-normal</b> <i>mean</i> <i>stdev</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a normal distribution with given mean and standard deviation.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>stdev</i></dt> 
<dd>- Standard deviation of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-lognormal</b> <i>mean</i> <i>stdev</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a log-normal distribution with given mean and standard deviation.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>stdev</i></dt> 
<dd>- Standard deviation of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-exponential</b> <i>mean</i> <i>value</i></dt> 
<dd>Return the probability of a given value for an exponential distribution with given mean.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-uniform</b> <i>xmin</i> <i>xmax</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a uniform distribution with given extremes.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmin</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-triangular</b> <i>xmin</i> <i>xmax</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a triangular distribution with given extremes. If the argument min is lower than the argument max, then smaller values have higher probability and vice versa. In the first case the probability density function is of the form <i>f(x) = 2(1-x)</i> and the other case it is of the form <i>f(x) = 2x</i>.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmin</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-symmetric-triangular</b> <i>xmin</i> <i>xmax</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a symmetric triangular distribution with given extremes.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmin</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-gamma</b> <i>alpha</i> <i>beta</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Gamma distribution with given shape and rate parameters</dd>
</dl> <dl> 
<dt>float <i>alpha</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>beta</i></dt> 
<dd>- Rate parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-poisson</b> <i>mu</i> <i>k</i></dt> 
<dd>Return the probability of a given number of occurrences in the same interval (k) for a Poisson distribution with given mean (mu)</dd>
</dl> <dl> 
<dt>float <i>mu</i></dt> 
<dd>- Mean number of occurrences</dd> 
<dt>int <i>k</i></dt> 
<dd>- Number of occurences</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-chisquare</b> <i>df</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a chi square distribution with given degrees of freedom</dd>
</dl> <dl> 
<dt>float <i>df</i></dt> 
<dd>- Degrees of freedom</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-student-t</b> <i>df</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Student's t distribution with given degrees of freedom</dd>
</dl> <dl> 
<dt>float <i>df</i></dt> 
<dd>- Degrees of freedom</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-gamma</b> <i>a</i> <i>b</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Gamma distribution with given shape and rate parameters</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>b</i></dt> 
<dd>- Rate parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-beta</b> <i>a</i> <i>b</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Beta distribution with given shape parameters</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- First shape parameter</dd> 
<dt>float <i>b</i></dt> 
<dd>- Second shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-weibull</b> <i>scale</i> <i>shape</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Weibull distribution with given scale and shape parameters</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-gumbel</b> <i>location</i> <i>scale</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Gumbel distribution with given location and shape parameters</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-pareto</b> <i>scale</i> <i>shape</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Pareto distribution with given scale and shape parameters</dd>
</dl> <dl> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>shape</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-cauchy</b> <i>location</i> <i>scale</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Cauchy distribution with given location and shape parameters. Note that the Cauchy distribution has no finite higher-order moments.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-laplace</b> <i>location</i> <i>scale</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Laplace distribution with given location and shape parameters. The Laplace distribution consists of two exponential functions, is peaked and has heavier tails than the normal distribution.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter (mean)</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-kumaraswamy</b> <i>a</i> <i>b</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a Kumaraswamy distribution with given parameters a and b. The Kumaraswamy distribution is related to the Beta distribution, but has a tractable cumulative distribution function.</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- Parameter a</dd> 
<dt>float <i>b</i></dt> 
<dd>- Parameter b</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::pdf-negative-binomial</b> <i>r</i> <i>p</i> <i>value</i></dt> 
<dd>Return the probability of a given value for a negative binomial distribution with an allowed number of failures and the probability of success.</dd>
</dl> <dl> 
<dt>int <i>r</i></dt> 
<dd>- Allowed number of failures (at least 1)</dd> 
<dt>float <i>p</i></dt> 
<dd>- Probability of success</dd> 
<dt>int <i>value</i></dt> 
<dd>- Number of successes for which the probability is to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-normal</b> <i>mean</i> <i>stdev</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a normal distribution with given mean and standard deviation, that is the probability for values up to the given one.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>stdev</i></dt> 
<dd>- Standard deviation of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-lognormal</b> <i>mean</i> <i>stdev</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a log-normal distribution with given mean and standard deviation, that is the probability for values up to the given one.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>stdev</i></dt> 
<dd>- Standard deviation of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-exponential</b> <i>mean</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for an exponential distribution with given mean.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-uniform</b> <i>xmin</i> <i>xmax</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a uniform distribution with given extremes.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmin</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-triangular</b> <i>xmin</i> <i>xmax</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a triangular distribution with given extremes. If xmin &lt; xmax, then lower values have a higher probability and vice versa, see also <i>pdf-triangular</i></dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmin</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-symmetric-triangular</b> <i>xmin</i> <i>xmax</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a symmetric triangular distribution with given extremes.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmin</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-students-t</b> <i>degrees</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Student's t distribution with given number of degrees.</dd>
</dl> <dl> 
<dt>int <i>degrees</i></dt> 
<dd>- Number of degrees of freedom</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-gamma</b> <i>alpha</i> <i>beta</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Gamma distribution with given shape and rate parameters.</dd>
</dl> <dl> 
<dt>float <i>alpha</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>beta</i></dt> 
<dd>- Rate parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the cumulative probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-poisson</b> <i>mu</i> <i>k</i></dt> 
<dd>Return the cumulative probability of a given number of occurrences in the same interval (k) for a Poisson distribution with given mean (mu).</dd>
</dl> <dl> 
<dt>float <i>mu</i></dt> 
<dd>- Mean number of occurrences</dd> 
<dt>int <i>k</i></dt> 
<dd>- Number of occurences</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-beta</b> <i>a</i> <i>b</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Beta distribution with given shape parameters</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- First shape parameter</dd> 
<dt>float <i>b</i></dt> 
<dd>- Second shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-weibull</b> <i>scale</i> <i>shape</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Weibull distribution with given scale and shape parameters.</dd>
</dl> <dl> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>shape</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-gumbel</b> <i>location</i> <i>scale</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Gumbel distribution with given location and scale parameters.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-pareto</b> <i>scale</i> <i>shape</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Pareto distribution with given scale and shape parameters</dd>
</dl> <dl> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>shape</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-cauchy</b> <i>location</i> <i>scale</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Cauchy distribution with given location and scale parameters.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-F</b> <i>nf1</i> <i>nf2</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for an F distribution with nf1 and nf2 degrees of freedom.</dd>
</dl> <dl> 
<dt>float <i>nf1</i></dt> 
<dd>- Degrees of freedom for the numerator</dd> 
<dt>float <i>nf2</i></dt> 
<dd>- Degrees of freedom for the denominator</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-laplace</b> <i>location</i> <i>scale</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Laplace distribution with given location and shape parameters. The Laplace distribution consists of two exponential functions, is peaked and has heavier tails than the normal distribution.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter (mean)</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-kumaraswamy</b> <i>a</i> <i>b</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a Kumaraswamy distribution with given parameters a and b. The Kumaraswamy distribution is related to the Beta distribution, but has a tractable cumulative distribution function.</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- Parameter a</dd> 
<dt>float <i>b</i></dt> 
<dd>- Parameter b</dd> 
<dt>float <i>value</i></dt> 
<dd>- Value for which the probability is required</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::cdf-negative-binomial</b> <i>r</i> <i>p</i> <i>value</i></dt> 
<dd>Return the cumulative probability of a given value for a negative binomial distribution with an allowed number of failures and the probability of success.</dd>
</dl> <dl> 
<dt>int <i>r</i></dt> 
<dd>- Allowed number of failures (at least 1)</dd> 
<dt>float <i>p</i></dt> 
<dd>- Probability of success</dd> 
<dt>int <i>value</i></dt> 
<dd>- Greatest number of successes</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::empirical-distribution</b> <i>values</i></dt> 
<dd>Return a list of values and their empirical probability. The values are sorted in increasing order. (The implementation follows the description at the corresponding Wikipedia page)</dd>
</dl> <dl> 
<dt>list <i>values</i></dt> 
<dd>- List of data to be examined</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-normal</b> <i>mean</i> <i>stdev</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a normal distribution with given mean and standard deviation.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>stdev</i></dt> 
<dd>- Standard deviation of the distribution</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-lognormal</b> <i>mean</i> <i>stdev</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a log-normal distribution with given mean and standard deviation.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>float <i>stdev</i></dt> 
<dd>- Standard deviation of the distribution</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-exponential</b> <i>mean</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying an exponential distribution with given mean.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>- Mean value of the distribution</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-uniform</b> <i>xmin</i> <i>xmax</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a uniform distribution with given extremes.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmax</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-triangular</b> <i>xmin</i> <i>xmax</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a triangular distribution with given extremes. If xmin &lt; xmax, then lower values have a higher probability and vice versa (see also <i>pdf-triangular</i>.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmax</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-symmetric-triangular</b> <i>xmin</i> <i>xmax</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a symmetric triangular distribution with given extremes.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmax</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-gamma</b> <i>alpha</i> <i>beta</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Gamma distribution with given shape and rate parameters.</dd>
</dl> <dl> 
<dt>float <i>alpha</i></dt> 
<dd>- Shape parameter</dd> 
<dt>float <i>beta</i></dt> 
<dd>- Rate parameter</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-poisson</b> <i>mu</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Poisson distribution with given mean.</dd>
</dl> <dl> 
<dt>float <i>mu</i></dt> 
<dd>- Mean of the distribution</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-chisquare</b> <i>df</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a chi square distribution with given degrees of freedom.</dd>
</dl> <dl> 
<dt>float <i>df</i></dt> 
<dd>- Degrees of freedom</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-student-t</b> <i>df</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Student's t distribution with given degrees of freedom.</dd>
</dl> <dl> 
<dt>float <i>df</i></dt> 
<dd>- Degrees of freedom</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-beta</b> <i>a</i> <i>b</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Beta distribution with given shape parameters.</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- First shape parameter</dd> 
<dt>float <i>b</i></dt> 
<dd>- Second shape parameter</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-weibull</b> <i>scale</i> <i>shape</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Weibull distribution with given scale and shape parameters.</dd>
</dl> <dl> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>shape</i></dt> 
<dd>- Shape parameter</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-gumbel</b> <i>location</i> <i>scale</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Gumbel distribution with given location and scale parameters.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-pareto</b> <i>scale</i> <i>shape</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Pareto distribution with given scale and shape parameters.</dd>
</dl> <dl> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>float <i>shape</i></dt> 
<dd>- Shape parameter</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-cauchy</b> <i>location</i> <i>scale</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Cauchy distribution with given location and scale parameters.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Scale parameter</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-laplace</b> <i>location</i> <i>scale</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisfying a Laplace distribution with given location and shape parameters. The Laplace distribution consists of two exponential functions, is peaked and has heavier tails than the normal distribution.</dd>
</dl> <dl> 
<dt>float <i>location</i></dt> 
<dd>- Location parameter (mean)</dd> 
<dt>float <i>scale</i></dt> 
<dd>- Shape parameter</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-kumaraswamy</b> <i>a</i> <i>b</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisying a Kumaraswamy distribution with given parameters a and b. The Kumaraswamy distribution is related to the Beta distribution, but has a tractable cumulative distribution function.</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- Parameter a</dd> 
<dt>float <i>b</i></dt> 
<dd>- Parameter b</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::random-negative-binomial</b> <i>r</i> <i>p</i> <i>number</i></dt> 
<dd>Return a list of &quot;number&quot; random values satisying a negative binomial distribution.</dd>
</dl> <dl> 
<dt>int <i>r</i></dt> 
<dd>- Allowed number of failures (at least 1)</dd> 
<dt>float <i>p</i></dt> 
<dd>- Probability of success</dd> 
<dt>int <i>number</i></dt> 
<dd>- Number of values to be returned</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::histogram-uniform</b> <i>xmin</i> <i>xmax</i> <i>limits</i> <i>number</i></dt> 
<dd>Return the expected histogram for a uniform distribution.</dd>
</dl> <dl> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum value of the distribution</dd> 
<dt>float <i>xmax</i></dt> 
<dd>- Maximum value of the distribution</dd> 
<dt>list <i>limits</i></dt> 
<dd>- Upper limits for the buckets in the histogram</dd> 
<dt>int <i>number</i></dt> 
<dd>- Total number of &quot;observations&quot; in the histogram</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::incompleteGamma</b> <i>x</i> <i>p</i> ?tol?</dt> 
<dd>Evaluate the incomplete Gamma integral</dd>
</dl> <pre>                    1       / x               p-1
      P(p,x) =  --------   |   dt exp(-t) * t
                Gamma(p)  / 0
</pre> <dl> 
<dt>float <i>x</i></dt> 
<dd>- Value of x (limit of the integral)</dd> 
<dt>float <i>p</i></dt> 
<dd>- Value of p in the integrand</dd> 
<dt>float <i>tol</i></dt> 
<dd>- Required tolerance (default: 1.0e-9)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::incompleteBeta</b> <i>a</i> <i>b</i> <i>x</i> ?tol?</dt> 
<dd>Evaluate the incomplete Beta integral</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>- First shape parameter</dd> 
<dt>float <i>b</i></dt> 
<dd>- Second shape parameter</dd> 
<dt>float <i>x</i></dt> 
<dd>- Value of x (limit of the integral)</dd> 
<dt>float <i>tol</i></dt> 
<dd>- Required tolerance (default: 1.0e-9)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::estimate-pareto</b> <i>values</i></dt> 
<dd>Estimate the parameters for the Pareto distribution that comes closest to the given values. Returns the estimated scale and shape parameters, as well as the standard error for the shape parameter.</dd>
</dl> <dl> 
<dt>list <i>values</i></dt> 
<dd>- List of values, assumed to be distributed according to a Pareto distribution</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::estimate-exponential</b> <i>values</i></dt> 
<dd>Estimate the parameter for the exponential distribution that comes closest to the given values. Returns an estimate of the one parameter and of the standard error.</dd>
</dl> <dl> 
<dt>list <i>values</i></dt> 
<dd>- List of values, assumed to be distributed according to an exponential distribution</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::estimate-laplace</b> <i>values</i></dt> 
<dd>Estimate the parameters for the Laplace distribution that comes closest to the given values. Returns an estimate of respectively the location and scale parameters, based on maximum likelihood.</dd>
</dl> <dl> 
<dt>list <i>values</i></dt> 
<dd>- List of values, assumed to be distributed according to an exponential distribution</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::estimante-negative-binomial</b> <i>r</i> <i>values</i></dt> 
<dd>Estimate the probability of success for the negative binomial distribution that comes closest to the given values. The allowed number of failures must be given.</dd>
</dl> <dl> 
<dt>int <i>r</i></dt> 
<dd>- Allowed number of failures (at least 1)</dd> 
<dt>int <i>number</i></dt> 
<dd>- List of values, assumed to be distributed according to a negative binomial distribution.</dd>
</dl> 
<p>TO DO: more function descriptions to be added</p> <h2>DATA MANIPULATION</h2>
<p>The data manipulation procedures act on lists or lists of lists:</p>
<dl> 
<dt><b>::math::statistics::filter</b> <i>varname</i> <i>data</i> <i>expression</i></dt> 
<dd>Return a list consisting of the data for which the logical expression is true (this command works analogously to the command <b>foreach</b>).</dd>
</dl> <dl> 
<dt>string <i>varname</i></dt> 
<dd>- Name of the variable used in the expression</dd> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd> 
<dt>string <i>expression</i></dt> 
<dd>- Logical expression using the variable name</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::map</b> <i>varname</i> <i>data</i> <i>expression</i></dt> 
<dd>Return a list consisting of the data that are transformed via the expression.</dd>
</dl> <dl> 
<dt>string <i>varname</i></dt> 
<dd>- Name of the variable used in the expression</dd> 
<dt>list <i>data</i></dt> 
<dd>- List of data</dd> 
<dt>string <i>expression</i></dt> 
<dd>- Expression to be used to transform (map) the data</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::samplescount</b> <i>varname</i> <i>list</i> <i>expression</i></dt> 
<dd>Return a list consisting of the <i>counts</i> of all data in the sublists of the &quot;list&quot; argument for which the expression is true.</dd>
</dl> <dl> 
<dt>string <i>varname</i></dt> 
<dd>- Name of the variable used in the expression</dd> 
<dt>list <i>data</i></dt> 
<dd>- List of sublists, each containing the data</dd> 
<dt>string <i>expression</i></dt> 
<dd>- Logical expression to test the data (defaults to &quot;true&quot;).</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::subdivide</b></dt> 
<dd>Routine <i>PM</i> - not implemented yet  </dd>
</dl> <h2>PLOT PROCEDURES</h2>
<p>The following simple plotting procedures are available:</p>
<dl> 
<dt><b>::math::statistics::plot-scale</b> <i>canvas</i> <i>xmin</i> <i>xmax</i> <i>ymin</i> <i>ymax</i></dt> 
<dd>Set the scale for a plot in the given canvas. All plot routines expect this function to be called first. There is no automatic scaling provided.</dd>
</dl> <dl> 
<dt>widget <i>canvas</i></dt> 
<dd>- Canvas widget to use</dd> 
<dt>float <i>xmin</i></dt> 
<dd>- Minimum x value</dd> 
<dt>float <i>xmax</i></dt> 
<dd>- Maximum x value</dd> 
<dt>float <i>ymin</i></dt> 
<dd>- Minimum y value</dd> 
<dt>float <i>ymax</i></dt> 
<dd>- Maximum y value</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::plot-xydata</b> <i>canvas</i> <i>xdata</i> <i>ydata</i> <i>tag</i></dt> 
<dd>Create a simple XY plot in the given canvas - the data are shown as a collection of dots. The tag can be used to manipulate the appearance.</dd>
</dl> <dl> 
<dt>widget <i>canvas</i></dt> 
<dd>- Canvas widget to use</dd> 
<dt>float <i>xdata</i></dt> 
<dd>- Series of independent data</dd> 
<dt>float <i>ydata</i></dt> 
<dd>- Series of dependent data</dd> 
<dt>string <i>tag</i></dt> 
<dd>- Tag to give to the plotted data (defaults to xyplot)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::plot-xyline</b> <i>canvas</i> <i>xdata</i> <i>ydata</i> <i>tag</i></dt> 
<dd>Create a simple XY plot in the given canvas - the data are shown as a line through the data points. The tag can be used to manipulate the appearance.</dd>
</dl> <dl> 
<dt>widget <i>canvas</i></dt> 
<dd>- Canvas widget to use</dd> 
<dt>list <i>xdata</i></dt> 
<dd>- Series of independent data</dd> 
<dt>list <i>ydata</i></dt> 
<dd>- Series of dependent data</dd> 
<dt>string <i>tag</i></dt> 
<dd>- Tag to give to the plotted data (defaults to xyplot)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::plot-tdata</b> <i>canvas</i> <i>tdata</i> <i>tag</i></dt> 
<dd>Create a simple XY plot in the given canvas - the data are shown as a collection of dots. The horizontal coordinate is equal to the index. The tag can be used to manipulate the appearance. This type of presentation is suitable for autocorrelation functions for instance or for inspecting the time-dependent behaviour.</dd>
</dl> <dl> 
<dt>widget <i>canvas</i></dt> 
<dd>- Canvas widget to use</dd> 
<dt>list <i>tdata</i></dt> 
<dd>- Series of dependent data</dd> 
<dt>string <i>tag</i></dt> 
<dd>- Tag to give to the plotted data (defaults to xyplot)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::plot-tline</b> <i>canvas</i> <i>tdata</i> <i>tag</i></dt> 
<dd>Create a simple XY plot in the given canvas - the data are shown as a line. See plot-tdata for an explanation.</dd>
</dl> <dl> 
<dt>widget <i>canvas</i></dt> 
<dd>- Canvas widget to use</dd> 
<dt>list <i>tdata</i></dt> 
<dd>- Series of dependent data</dd> 
<dt>string <i>tag</i></dt> 
<dd>- Tag to give to the plotted data (defaults to xyplot)</dd>
</dl> 
<dl> 
<dt><b>::math::statistics::plot-histogram</b> <i>canvas</i> <i>counts</i> <i>limits</i> <i>tag</i></dt> 
<dd>Create a simple histogram in the given canvas</dd>
</dl> <dl> 
<dt>widget <i>canvas</i></dt> 
<dd>- Canvas widget to use</dd> 
<dt>list <i>counts</i></dt> 
<dd>- Series of bucket counts</dd> 
<dt>list <i>limits</i></dt> 
<dd>- Series of upper limits for the buckets</dd> 
<dt>string <i>tag</i></dt> 
<dd>- Tag to give to the plotted data (defaults to xyplot)</dd>
</dl>  <h2>THINGS TO DO</h2>
<p>The following procedures are yet to be implemented:</p>
<ul> <li>F-test-stdev</li> <li>interval-mean-stdev</li> <li>histogram-normal</li> <li>histogram-exponential</li> <li>test-histogram</li> <li>test-corr</li> <li>quantiles-*</li> <li>fourier-coeffs</li> <li>fourier-residuals</li> <li>onepar-function-fit</li> <li>onepar-function-residuals</li> <li>plot-linear-model</li> <li>subdivide</li>
</ul> <h2>EXAMPLES</h2>
<p>The code below is a small example of how you can examine a set of data:</p>
 <pre># Simple example:
# - Generate data (as a cheap way of getting some)
# - Perform statistical analysis to describe the data
#
package require math::statistics
#
# Two auxiliary procs
#
proc pause {time} {
   set wait 0
   after [expr {$time*1000}] {set ::wait 1}
   vwait wait
}
proc print-histogram {counts limits} {
   foreach count $counts limit $limits {
      if { $limit != {} } {
         puts [format &quot;&lt;%12.4g\t%d&quot; $limit $count]
         set prev_limit $limit
      } else {
         puts [format &quot;&gt;%12.4g\t%d&quot; $prev_limit $count]
      }
   }
}
#
# Our source of arbitrary data
#
proc generateData { data1 data2 } {
   upvar 1 $data1 _data1
   upvar 1 $data2 _data2
   set d1 0.0
   set d2 0.0
   for { set i 0 } { $i &lt; 100 } { incr i } {
      set d1 [expr {10.0-2.0*cos(2.0*3.1415926*$i/24.0)+3.5*rand()}]
      set d2 [expr {0.7*$d2+0.3*$d1+0.7*rand()}]
      lappend _data1 $d1
      lappend _data2 $d2
   }
   return {}
}
#
# The analysis session
#
package require Tk
console show
canvas .plot1
canvas .plot2
pack   .plot1 .plot2 -fill both -side top
generateData data1 data2
puts &quot;Basic statistics:&quot;
set b1 [::math::statistics::basic-stats $data1]
set b2 [::math::statistics::basic-stats $data2]
foreach label {mean min max number stdev var} v1 $b1 v2 $b2 {
   puts &quot;$label\t$v1\t$v2&quot;
}
puts &quot;Plot the data as function of \&quot;time\&quot; and against each other&quot;
::math::statistics::plot-scale .plot1  0 100  0 20
::math::statistics::plot-scale .plot2  0 20   0 20
::math::statistics::plot-tline .plot1 $data1
::math::statistics::plot-tline .plot1 $data2
::math::statistics::plot-xydata .plot2 $data1 $data2
puts &quot;Correlation coefficient:&quot;
puts [::math::statistics::corr $data1 $data2]
pause 2
puts &quot;Plot histograms&quot;
.plot2 delete all
::math::statistics::plot-scale .plot2  0 20 0 100
set limits         [::math::statistics::minmax-histogram-limits 7 16]
set histogram_data [::math::statistics::histogram $limits $data1]
::math::statistics::plot-histogram .plot2 $histogram_data $limits
puts &quot;First series:&quot;
print-histogram $histogram_data $limits
pause 2
set limits         [::math::statistics::minmax-histogram-limits 0 15 10]
set histogram_data [::math::statistics::histogram $limits $data2]
::math::statistics::plot-histogram .plot2 $histogram_data $limits d2
.plot2 itemconfigure d2 -fill red
puts &quot;Second series:&quot;
print-histogram $histogram_data $limits
puts &quot;Autocorrelation function:&quot;
set  autoc [::math::statistics::autocorr $data1]
puts [::math::statistics::map $autoc {[format &quot;%.2f&quot; $x]}]
puts &quot;Cross-correlation function:&quot;
set  crossc [::math::statistics::crosscorr $data1 $data2]
puts [::math::statistics::map $crossc {[format &quot;%.2f&quot; $x]}]
::math::statistics::plot-scale .plot1  0 100 -1  4
::math::statistics::plot-tline .plot1  $autoc &quot;autoc&quot;
::math::statistics::plot-tline .plot1  $crossc &quot;crossc&quot;
.plot1 itemconfigure autoc  -fill green
.plot1 itemconfigure crossc -fill yellow
puts &quot;Quantiles: 0.1, 0.2, 0.5, 0.8, 0.9&quot;
puts &quot;First:  [::math::statistics::quantiles $data1 {0.1 0.2 0.5 0.8 0.9}]&quot;
puts &quot;Second: [::math::statistics::quantiles $data2 {0.1 0.2 0.5 0.8 0.9}]&quot;
</pre><p>If you run this example, then the following should be clear:</p><ul> <li>There is a strong correlation between two time series, as displayed by the raw data and especially by the correlation functions.</li> <li>Both time series show a significant periodic component</li> <li>The histograms are not very useful in identifying the nature of the time series - they do not show the periodic nature.</li>
</ul> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: statistics</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>data analysis, mathematics, statistics</p> <h2>CATEGORY</h2>
<p>Mathematics</p>
