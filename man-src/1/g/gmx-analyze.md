---
title: "gmx-analyze(1)"
name: "gmx-analyze"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-analyze/"
description: "gmx-analyze – Analyze data sets"
---

<p>gmx-analyze – Analyze data sets</p> <h2>SYNOPSIS</h2>
<pre><code>gmx analyze [-f [&lt;.xvg&gt;]] [-ac [&lt;.xvg&gt;]] [-msd [&lt;.xvg&gt;]] [-cc [&lt;.xvg&gt;]]
            [-dist [&lt;.xvg&gt;]] [-av [&lt;.xvg&gt;]] [-ee [&lt;.xvg&gt;]]
            [-fitted [&lt;.xvg&gt;]] [-g [&lt;.log&gt;]] [-[no]w] [-xvg &lt;enum&gt;]
            [-[no]time] [-b &lt;real&gt;] [-e &lt;real&gt;] [-n &lt;int&gt;] [-[no]d]
            [-bw &lt;real&gt;] [-errbar &lt;enum&gt;] [-[no]integrate]
            [-aver_start &lt;real&gt;] [-[no]xydy] [-[no]regression]
            [-[no]luzar] [-temp &lt;real&gt;] [-fitstart &lt;real&gt;]
            [-fitend &lt;real&gt;] [-filter &lt;real&gt;] [-[no]power]
            [-[no]subav] [-[no]oneacf] [-acflen &lt;int&gt;]
            [-[no]normalize] [-P &lt;enum&gt;] [-fitfn &lt;enum&gt;]
            [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx analyze</b> reads an ASCII file and analyzes data sets. A line in the input file may start with a time (see option <b>-time</b>) and any number of <i>y</i>-values may follow. Multiple sets can also be read when they are separated by &amp; (option <b>-n</b>); in this case only one <i>y</i>-value is read from each line. All lines starting with # and @ are skipped. All analyses can also be done for the derivative of a set (option <b>-d</b>).</p>
<p>All options, except for <b>-av</b> and <b>-power</b>, assume that the points are equidistant in time.</p>
<p><b>gmx analyze</b> always shows the average and standard deviation of each set, as well as the relative deviation of the third and fourth cumulant from those of a Gaussian distribution with the same standard deviation.</p>
<p>Option <b>-ac</b> produces the autocorrelation function(s). Be sure that the time interval between data points is much shorter than the time scale of the autocorrelation.</p>
<p>Option <b>-cc</b> plots the resemblance of set i with a cosine of i/2 periods. The formula is:</p> 
<pre>2 (integral from 0 to T of y(t) cos(i pi t) dt)^2
/ integral from 0 to T of y^2(t) dt
</pre>
<p>This is useful for principal components obtained from covariance analysis, since the principal components of random diffusion are pure cosines.</p>
<p>Option <b>-msd</b> produces the mean square displacement(s).</p>
<p>Option <b>-dist</b> produces distribution plot(s).</p>
<p>Option <b>-av</b> produces the average over the sets. Error bars can be added with the option <b>-errbar</b>. The errorbars can represent the standard deviation, the error (assuming the points are independent) or the interval containing 90% of the points, by discarding 5% of the points at the top and the bottom.</p>
<p>Option <b>-ee</b> produces error estimates using block averaging. A set is divided in a number of blocks and averages are calculated for each block. The error for the total average is calculated from the variance between averages of the m blocks B_i as follows: error^2 = sum (B_i - &lt;B&gt;)^2 / (m*(m-1)). These errors are plotted as a function of the block size. Also an analytical block average curve is plotted, assuming that the autocorrelation is a sum of two exponentials. The analytical curve for the block average is:</p> 
<pre>f(t) = sigma``*``sqrt(2/T (  alpha
(tau_1 ((exp(-t/tau_1) - 1)
tau_1/t + 1)) +
(1-alpha) (tau_2
((exp(-t/tau_2) - 1) tau_2/t +
1)))),
</pre>
<p>where T is the total time. alpha, tau_1 and tau_2 are obtained by fitting f^2(t) to error^2. When the actual block average is very close to the analytical curve, the error is sigma``*``sqrt(2/T (a tau_1 + (1-a) tau_2)). The complete derivation is given in B. Hess, J. Chem. Phys. 116:209-217, 2002.</p>
<p>Option <b>-filter</b> prints the RMS high-frequency fluctuation of each set and over all sets with respect to a filtered average. The filter is proportional to cos(pi t/len) where t goes from -len/2 to len/2. len is supplied with the option <b>-filter</b>. This filter reduces oscillations with period len/2 and len by a factor of 0.79 and 0.33 respectively.</p>
<p>Option <b>-g</b> fits the data to the function given with option <b>-fitfn</b>.</p>
<p>Option <b>-power</b> fits the data to b t^a, which is accomplished by fitting to a t + b on log-log scale. All points after the first zero or with a negative value are ignored.</p>
<p>Option <b>-luzar</b> performs a Luzar &amp; Chandler kinetics analysis on output from <i>gmx hbond</i>. The input file can be taken directly from <b>gmx hbond -ac</b>, and then the same result should be produced.</p>
<p>Option <b>-fitfn</b> performs curve fitting to a number of different curves that make sense in the context of molecular dynamics, mainly exponential curves. More information is in the manual. To check the output of the fitting procedure the option <b>-fitted</b> will print both the original data and the fitted function to a new data file. The fitting parameters are stored as comment in the output file.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xvg&gt;] (graph.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ac</b> [&lt;.xvg&gt;] (autocorr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-msd</b> [&lt;.xvg&gt;] (msd.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-cc</b> [&lt;.xvg&gt;] (coscont.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dist</b> [&lt;.xvg&gt;] (distr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-av</b> [&lt;.xvg&gt;] (average.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ee</b> [&lt;.xvg&gt;] (errest.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-fitted</b> [&lt;.xvg&gt;] (fitted.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-g</b> [&lt;.log&gt;] (fitlog.log) (Optional)</b></dt> 
<dd>Log file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]time</b> (yes)</b></dt> 
<dd>Expect a time in the input</dd> 
<dt><b><b>-b</b> &lt;real&gt; (-1)</b></dt> 
<dd>First time to read from set</dd> 
<dt><b><b>-e</b> &lt;real&gt; (-1)</b></dt> 
<dd>Last time to read from set</dd> 
<dt><b><b>-n</b> &lt;int&gt; (1)</b></dt> 
<dd>Read this number of sets separated by &amp;</dd> 
<dt><b><b>-[no]d</b> (no)</b></dt> 
<dd>Use the derivative</dd> 
<dt><b><b>-bw</b> &lt;real&gt; (0.1)</b></dt> 
<dd>Binwidth for the distribution</dd> 
<dt><b><b>-errbar</b> &lt;enum&gt; (none)</b></dt> 
<dd>Error bars for <b>-av</b>: none, stddev, error, 90</dd> 
<dt><b><b>-[no]integrate</b> (no)</b></dt> 
<dd>Integrate data function(s) numerically using trapezium rule</dd> 
<dt><b><b>-aver_start</b> &lt;real&gt; (0)</b></dt> 
<dd>Start averaging the integral from here</dd> 
<dt><b><b>-[no]xydy</b> (no)</b></dt> 
<dd>Interpret second data set as error in the y values for integrating</dd> 
<dt><b><b>-[no]regression</b> (no)</b></dt> 
<dd>Perform a linear regression analysis on the data. If <b>-xydy</b> is set a second set will be interpreted as the error bar in the Y value. Otherwise, if multiple data sets are present a multilinear regression will be performed yielding the constant A that minimize chi^2 = (y - A_0 x_0 - A_1 x_1 - ... - A_N x_N)^2 where now Y is the first data set in the input file and x_i the others. Do read the information at the option <b>-time</b>.</dd> 
<dt><b><b>-[no]luzar</b> (no)</b></dt> 
<dd>Do a Luzar and Chandler analysis on a correlation function and related as produced by <i>gmx hbond</i>. When in addition the <b>-xydy</b> flag is given the second and fourth column will be interpreted as errors in c(t) and n(t).</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (298.15)</b></dt> 
<dd>Temperature for the Luzar hydrogen bonding kinetics analysis (K)</dd> 
<dt><b><b>-fitstart</b> &lt;real&gt; (1)</b></dt> 
<dd>Time (ps) from which to start fitting the correlation functions in order to obtain the forward and backward rate constants for HB breaking and formation</dd> 
<dt><b><b>-fitend</b> &lt;real&gt; (60)</b></dt> 
<dd>Time (ps) where to stop fitting the correlation functions in order to obtain the forward and backward rate constants for HB breaking and formation. Only with <b>-gem</b></dd> 
<dt><b><b>-filter</b> &lt;real&gt; (0)</b></dt> 
<dd>Print the high-frequency fluctuation after filtering with a cosine filter of this length</dd> 
<dt><b><b>-[no]power</b> (no)</b></dt> 
<dd>Fit data to: b t^a</dd> 
<dt><b><b>-[no]subav</b> (yes)</b></dt> 
<dd>Subtract the average before autocorrelating</dd> 
<dt><b><b>-[no]oneacf</b> (no)</b></dt> 
<dd>Calculate one ACF over all sets</dd> 
<dt><b><b>-acflen</b> &lt;int&gt; (-1)</b></dt> 
<dd>Length of the ACF, default is half the number of frames</dd> 
<dt><b><b>-[no]normalize</b> (yes)</b></dt> 
<dd>Normalize ACF</dd> 
<dt><b><b>-P</b> &lt;enum&gt; (0)</b></dt> 
<dd>Order of Legendre polynomial for ACF (0 indicates none): 0, 1, 2, 3</dd> 
<dt><b><b>-fitfn</b> &lt;enum&gt; (none)</b></dt> 
<dd>Fit function: none, exp, aexp, exp_exp, exp5, exp7, exp9</dd> 
<dt><b><b>-beginfit</b> &lt;real&gt; (0)</b></dt> 
<dd>Time where to begin the exponential fit of the correlation function</dd> 
<dt><b><b>-endfit</b> &lt;real&gt; (-1)</b></dt> 
<dd>Time where to end the exponential fit of the correlation function, -1 is until the end</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
