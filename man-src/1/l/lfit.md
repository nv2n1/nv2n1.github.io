---
title: "lfit(1)"
name: "lfit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfit/"
description: "lfit – general purpose evaluation and regression analysis tool"
---

<p>lfit – general purpose evaluation and regression analysis tool</p> <h2>SYNOPSIS</h2>
<pre><code>lfit [method of analysis] [options] &lt;input&gt; [-o, --output &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The program `lfit` is a standalone command line driven tool designed for both interactive and batch processed data analysis and regression. In principle, the program may run in two modes. First, `lfit` supports numerous regression analysis methods that can be used to search for &quot;best fit&quot; parameters of model functions in order to model the input data (which are read from one or more input files in tabulated form). Second, `lfit` is capable to read input data and performs various arithmetic operations as it is specified by the user. Basically this second mode is used to evaluate the model functions with the parameters presumably derived by the actual regression methods (and in order to complete this evaluation, only slight changes are needed in the command line invocation arguments).</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>--functions</b>, <b>--list-functions</b>, <b>--function-list</b></dt> 
<dd>Lists the available arithmetic operations and built-in functions supported by the program.</dd> 
<dt><b>--wiki-functions</b>, <b>--functions-wiki</b></dt> 
<dd>Lists the available arithmetic operations and built-in functions supported by the program in Mediawiki format.</dd> 
<dt><b>--examples</b></dt> 
<dd>Prints some very basic examples for the program invocation.</dd>
</dl> <h3>Common options for regression analysis:</h3>
<dl> 
<dt><b>-v</b>, <b>--variable</b>, <b>--variables</b> &lt;list-of-variables&gt;</dt> 
<dd>Comma-separated list of regression variables. In case of non-linear regression analysis, all of these fit variables are expected to have some initial values (specified as &lt;name&gt;=&lt;value&gt;), otherwise the initial values are set to be zero. Note that in the case of some of the regression/analysis methods, additional parameters should be assigned to these fit/regression variables. See the section &quot;Regression analysis methods&quot; for additional details.</dd> 
<dt><b>-c</b>, <b>--column</b>, <b>--columns</b> &lt;independent&gt;[:&lt;column index&gt;],...</dt> 
<dd>Comma-separated list of independet variable names as read from the subsequent columns of the primary input data file. If the independent variables are not in sequential order in the input file, the optional column indices should be defined for each variable, by separating the column index with a colon after the name of the variable. In the case of multiple input files and data blocks, the user should assign the individual independent variables and the respective column names and definitions for each file (see later, Sec. &quot;Multiple data blocks&quot;).</dd> 
<dt><b>-f</b>, <b>--function</b> &lt;model function&gt;</dt> 
<dd>Model function of the analysis in a symbolic form. This expression for the model function should contain built-in arithmetic operators, built-in functions, user-defined macros (see <b>-x</b>, <b>--define</b>) or functions provided by the dynamically loaded external modules (see <b>-d</b>, <b>--dynamic</b>). The model function can depend on both the fit/regression variables (see <b>-v</b>, <b>--variables</b>) and the independent variables read from the input file (see <b>-c</b>, <b>--columns</b>). In the case of multiple input files and data blocks, the user should assign the respective model functions for each data block (see later). Note that some of the analysis methods expects the model function to be either differentiable or linear in the fit/regression variables. See &quot;Regression analysis methods&quot; later on about more details.</dd> 
<dt><b>-y</b>, <b>--dependent</b> &lt;dependent expression&gt;</dt> 
<dd>The dependent variable of the regression analysis, in a form of an arithmetic expression. This expression for the dependent variable can depend only on the variables read from the input file (see <b>-c</b>, <b>--columns</b>). In the case of multiple input files and data blocks, the user should assign the respective dependent expressions for each data block (see later).</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;output file&gt;</dt> 
<dd>Name of the output file into which the fit results (the values for the fit/regression variables) are written.</dd>
</dl> <h3>Common options for function evaluation:</h3>
<dl> 
<dt><b>-f</b>, <b>--function</b> &lt;function to evaluate&gt;[...]</dt> 
<dd>List of functions to be evaluated. More expressions can be specified by either separating the subsequent expressions by a comma or by specifying more <b>-f</b>, <b>--function</b> options in the command line.</dd>
</dl>
<p>Note that the two basic modes of `lfit` are distinguished only by the presence or the absence of the <b>-y</b>, <b>--dependent</b> command line argument. In other words, there isn't any explicit command line argument which specify the mode of `lfit`. If the <b>-y</b>, <b>--dependent</b> command line argument is omitted, `lfit` runs in function evaluation mode, otherwise the program runs in regression analysis mode.</p>
<dl> 
<dt><b>-o</b>, <b>--output</b> &lt;output file&gt;</dt> 
<dd>Name of the output file in which the results of the function evaluation are written.</dd>
</dl> <h3>Regression analysis methods:</h3>
<dl> 
<dt><b>-L</b>, <b>--clls</b>, <b>--linear</b></dt> 
<dd>The default mode of `lfit`, the classical linear least squares (CLLS) method. The model functions specified after <b>-f</b>, <b>--function</b> are expected to be both differentiable and linear with respect to the fit/regression variables. Otherwise, `lfit` detects the non-differentiable and non-linear property of the model function(s) and refuses the analysis. In this case, other types of regression analysis methods can be applied depending our needs, for instance the Levenberg-Marquardtalgorithm (NLLM, see <b>-N</b>, <b>--nllm</b>) or the downhill simplex minimization (DHSX, see <b>-D</b>, <b>--dhsx</b>).</dd> 
<dt><b>-N</b>, <b>--nllm</b>, <b>--nonlinear</b></dt> 
<dd>This option implies a regression involving the nonlinear Levenberg-Marquardt (NLLM) minimization algorithm. The model function(s) specified after <b>-f</b>, <b>--function</b> are expected to be differentiable with respect to the fit/regression variables. Otherwise, `lfit` detects the non-differentiable property and refuses the analysis. There some fine-tune parameters of the Levenberg-Marquardt algorithm, see also the secion &quot;Fine-tuning of regression analysis methods&quot; for more details how these additional regression parameters can be set. Note that all of the fit/regression variables should have a proper initial value, defined in the command line argument <b>-v</b>, <b>--variable</b> (see also there).</dd> 
<dt><b>-U</b>, <b>--lmnd</b></dt> 
<dd>Levenberg-Marquardt minimization with numerical partial derivatives (LMND). Same as the NLLM method, with the exception of that the partial derivatives of the model function(s) are calculated numerically. Therefore, the model function(s) may contain functions of which partial derivatives are not known in an analytic form. The differences used in the computations of the partial derivatives should be declared by the user, see also the command line option <b>-q</b>, <b>--differences</b>.</dd> 
<dt><b>-D</b>, <b>--dhsx</b>, <b>--downhill</b></dt> 
<dd>This option implies a regression involving the nonlinear downhill simplex (DHSX) minimization algorithm. The user should specify the proper inital values and their uncertainties as &lt;name&gt;=&lt;initial&gt;:&lt;uncertainty&gt;, unless the &quot;fisher&quot; option is passed to the <b>-P</b>, <b>--parameters</b> command line argument (see later in the section &quot;Fine-tuning of regression analysis methods&quot;). In the first case, the initial size of the simplex is based on the uncertainties provided by the user while in the second case, the initial simplex is derived from the eigenvalues and eigenvectors of the Fisher covariance matrix. Note that the model functions must be differentiable in the latter case.</dd> 
<dt><b>-M</b>, <b>--mcmc</b></dt> 
<dd>This option implies the method of Markov Chain Monte-Carlo (MCMC). The model function(s) can be arbitrary in the point of differentiability. However, each of the fit/regression variables must have an initial assumption for their uncertainties which must be specified via the command line argument <b>-v</b>, <b>--variable</b>. The user should specify the proper inital values and uncertainties of these as &lt;name&gt;=&lt;initial&gt;:&lt;uncertainty&gt;. In the actual implementation of `lfit`, each variable has an uncorrelated Gaussian a priori distribution with the specified uncertainty. The MCMC algorithm has some fine-tune parameters, see the section &quot;Fine-tuning of regression analysis methods&quot; for more details.</dd> 
<dt><b>-K</b>, <b>--mchi</b>, <b>--chi2</b></dt> 
<dd>With this option one can perform a &quot;brute force&quot; Chi^2 minimization by evaluating the value of the merit function of Chi^2 on a grid of the fit/regression variables. In this case the grid size and resolution must be specified in a specific form after the <b>-v</b>, <b>--variable</b> command line argument. Namely each of the fit/regression variables intended to be varied on a grid must have a format of &lt;name&gt;=[&lt;min&gt;:&lt;step&gt;:&lt;max&gt;] while the other ones specified as &lt;name&gt;=&lt;value&gt; are kept fixed. The output of this analysis will be a series of lines with N+1 columns, where the values of fit/regression variables are followed by the value of the merit function. Note that all of the declared fit/regression variables are written to the output, including the ones which are fixed (therefore the output is somewhat redundant).</dd> 
<dt><b>-E</b>, <b>--emce</b></dt> 
<dd>This option implies the method of &quot;refitting to synthetic data sets&quot;, or &quot;error Monte-Carlo estimation&quot; (EMCE). This method must have a primarily assigned minimization algorithm (that can be any of the CLLS, NLLM or DHSX methods). First, the program searches the best fit values for the fit/regression variables involving the assigned primary minimization algorithm and reports these best fit variables. Then, additional synthetic data sets are generated around this set of best fit variables and the minimization is repeated involving the same primary method. The synthetic data sets are generated independently for each input data block, taking into account the fit residuals. The noise added to the best fit data is generated from the power spectrum of the residuals.</dd> 
<dt><b>-X</b>, <b>--xmmc</b></dt> 
<dd>This option implies an improved/extended version of the Markov Chain Monte-Carlo analysis (XMMC). The major differences between the classic MCMC and XMMC methods are the following. 1/ The transition distribution is derived from the Fisher covariance matrix. 2/ The program performs an initial minimization of the merit function involving the method of downhill simplex. 3/ Various sanity checks are performed in order to verify the convergence of the Markov chains (including the comparison of the actual and theoretical transition probabilities, the computation of the autocorrelation lengths of each fit/regression variable series and the comparison of the statistical and Fisher covariance).</dd> 
<dt><b>-A</b>, <b>--fima</b></dt> 
<dd>Fisher information matrix analysis (FIMA). With this analysis method one can estimate the uncertainties and correlations of the fit/regression variables involving the method of Fisher matrix analysis. This method does not minimize the merit functions by adjusting the fit/regression variables, instead, the initial values (specified after the <b>-v</b>, <b>--variables</b> option) are expected to be the &quot;best fit&quot; ones.</dd>
</dl> <h3>Fine-tuning of regression analysis methods:</h3>
<dl> 
<dt><b>-e</b>, <b>--error</b> &lt;error expression&gt;</dt> 
<dd>Expression for the uncertainties. Note that zero or negative uncertainty is equivalent to zero weight, i.e. input lines with zero or negative errors are discarded from the fit.</dd> 
<dt><b>-w</b>, <b>--weight</b> &lt;weight expression&gt;</dt> 
<dd>Expression for the weights. The weight is simply the reciprocal of the uncertainty. The default error/uncertainty (and therefore the weight) is unity. Note that most of the analysis/regression methods are rather sensitive to the uncertainties since the merit function also depends on these.</dd> 
<dt><b>-P</b>, <b>--parameters</b> &lt;regression parameters&gt;</dt> 
<dd>This option is followed by a set of optional fine-tune parameters, that is different for each primary regression analysis method:</dd> 
<dt>default, defaults</dt> 
<dd>Use the default fine-tune parameters for the given regression method.</dd> 
<dt>clls, linear</dt> 
<dd>Use the classic linear least squares method as the primary minimization algorithm of the EMCE method. Like in the case of the CLLS regression analysis (see <b>-L</b>, <b>--clls</b>), the model function(s) must be both differentiable and linear with respect to the fit/regression variables.</dd> 
<dt>nllm, nonlinear</dt> 
<dd>Use the non-linear Levenberg-Marquardt minimization algorithm as the primary minimization algorithm of the EMCE method. Like in the case of the NLLM regression analysis (see <b>-N</b>, <b>--nllm</b>), the model function(s) must be differentiable with respect to the fit/regression variables.</dd> 
<dt>lmnd</dt> 
<dd>Use the non-linear Levenberg-Marquardt minimization algorithm as the primary minimization algorithm of the EMCE method. Like in the case of <b>-U</b>, <b>--lmnd</b> regression method, the parametric derivatives of the model function(s) are calculated by a numerical approximation (see also <b>-U</b>, <b>--lmnd</b> and <b>-q</b>, <b>--differences</b> for additional details).</dd> 
<dt>dhsx, downhill</dt> 
<dd>Use the downhill simplex (DHSX) minimization as the primary minimization algorithm of the EMCE method. Unless the additional 'fisher' option is specified directly, like in the default case of the DHSX regression method, the user should specify the uncertainties of the fit/regression variables that are used as an initial size of the simplex.</dd> 
<dt>mc, montecarlo</dt> 
<dd>Use a primitive Monte-Carlo diffusion minimization technique as the primary minimization algorithm of the EMCE method. The user should specify the uncertainties of the fit/regression variables which are then used to generate the Monte-Carlo transitions. This primary minimization technique is rather nasty (very slow), so its usage is not recommended.</dd> 
<dt>fisher</dt> 
<dd>In the case of the DHSX regression method or in the case of the EMCE method when the primary minimization is the downhill simplex algorithm, the initial size of the simplex is derived from the Fisher covariance approximation evaluated at the point represented by the initial values of the fit/regression variables. Since the derivation of the Fisher covariance requires the knowledge of the partial derivatives of the model function(s) with respect to the fit/regression variables, the(se) model function(s) must be differentiable. On the other hand, the user do not have to specify the initial uncertainties after the <b>-v</b>, <b>--variables</b> option since these uncertainties derived automatically from the Fisher covariance.</dd> 
<dt>skip</dt> 
<dd>In the case of EMCE and XMMC method, the initial minimization is skipped.</dd> 
<dt>lambda=&lt;value&gt;</dt> 
<dd>Initial value for the &quot;lambda&quot; parameter of the Levenberg-Marquardt algorithm.</dd> 
<dt>multiply=&lt;value&gt;</dt> 
<dd>Value of the &quot;lambda multiplicator&quot; parameter of the Levenberg-Marquardt algorithm.</dd> 
<dt>iterations=&lt;max.iterations&gt;</dt> 
<dd>Number of iterations during the Levenberg-Marquardt algorithm.</dd> 
<dt>accepted</dt> 
<dd>Count the accepted transitions in the MCMC and XMMC methods (default).</dd> 
<dt>nonaccepted</dt> 
<dd>Count the total (accepted plus non-accepted) transitions in the MCMC and XMMC methods.</dd> 
<dt>gibbs</dt> 
<dd>Use the Gibbs sampler in the MCMC method.</dd> 
<dt>adaptive</dt> 
<dd>Use the adaptive XMMC algorithm (i.e. the Fisher covariance is re-computed after each accepted transition).</dd> 
<dt>window=&lt;window size&gt;</dt> 
<dd>Window size for calculating the autocorrelation lengths for the Markov chains (these autocorrelation lengths are reported only in the case of XMMC method). The default value is 20, which is fine in the most cases since the typical autocorrelation lengths are between 1 and 2 for nice convergent chains.</dd> 
<dt><b>-q</b>, <b>--difference</b> &lt;variablename&gt;=&lt;difference&gt;[,...]</dt> 
<dd>The analysis method of LMND (Levenberg-Marquardt minimization using numerical derivatives, see <b>-U</b>, <b>--lmnd</b>) requires the differences that are used during the computations of the partial derivatives of the model function(s). With this option, one can specify these differences.</dd> 
<dt><b>-k</b>, <b>--separate</b> &lt;variablename&gt;[,...]</dt> 
<dd>In the case of non-linear regression methods (for instance, DHSX or XMMC) the fit/regression variables in which the model functions are linear can be separated from the nonlinear part and therefore make the minimization process more robust and reliable. Since the set of variables in which the model functions are linear is ambiguous, the user should explicitly specify this supposedly linear subset of regression variables. (For instance, the model function &quot;a*b*x+a*cos(x)+b*sin(x)+c*x^2&quot; is linear in both &quot;(a,c)&quot; and &quot;(b,c)&quot; parameter vectors but it is non-linear in &quot;(a,b,c)&quot;.) The program checks whether the specified subset of regression variables is a linear subset and reports a warning if not. Note that the subset of separated linear variables (defined here) and the subset of the fit/regression variables affected by linear constraints (see also section &quot;Constraints&quot;) must be disjoint.</dd> 
<dt><b>--perturbations</b> &lt;noise level&gt;, <b>--perturbations</b> &lt;key&gt;=&lt;noise level&gt;[,...]</dt> 
<dd>Additional white noise to be added to each EMCE synthetic data sets. Each data block (referred here by the approprate data block keys, see also section &quot;Multiple data blocks&quot;) may have different white noise levels. If there is only one data block, this command line argument is followed only by a single number specifying the white noise level.</dd>
</dl> <h3>Additional parameters for Monte-Carlo analysis:</h3>
<dl> 
<dt><b>-s</b>, <b>--seed</b> &lt;random seed&gt;</dt> 
<dd>Seed for the random number generator. By default this seed is 0, thus all of the Monte-Carlo regression analyses (EMCE, MCMC, XMMC and the optional generator for the FIMA method) generate reproducible parameter distributions. A positive value after this option yields alternative random seeds while all negative values result in an automatic random seed (derived from various available sources, such as /dev/[u]random, system time, hardware MAC address and so), therefore distributions generated involving this kind of automatic random seed are not reproducible.</dd> 
<dt><b>-i</b>, <b>--[mcmc</b>,emce,xmmc,fima]-iterations &lt;iterations&gt;</dt> 
<dd>The actual number of Monte-Carlo iterations for the MCMC, EMCE, XMMC methods. Additionally, the FIMA method is capable to generate a mock Gaussian distribution of the parameter with the same covariance as derived by the Fisher analysis. The number of points in this mock distribution is also specified by this command line option.</dd>
</dl> <h3>Clipping outlier data points:</h3>
<dl> 
<dt><b>-r</b>, <b>--sigma</b>, <b>--rejection-level</b> &lt;level&gt;</dt> 
<dd>Rejection level in the units of standard deviations.</dd> 
<dt><b>-n</b>, <b>--iterations</b> &lt;number of iterations&gt;</dt> 
<dd>Maximum number of iterations in the outlier clipping cycles. The actual number of outlier points can be traced by increasing the verbosity of the program (see <b>-V</b>, <b>--verbose</b>).</dd> 
<dt><b>--[no-]weighted-sigma</b></dt> 
<dd>During the derivation of the standard deviation, the contribution of the data points data points can be weighted by the respective weights/error bars (see also <b>-w</b>, <b>--weight</b> or <b>-e</b>, <b>--error</b> in the section &quot;Fine-tuning of regression analysis methods&quot;). If no weights/error bars are associated to the data points (i.e. both <b>-w</b>, <b>--weight</b> or <b>-e</b>, <b>--error</b> options are omitted), this option will have no practical effect.</dd>
</dl>
<p>Note that in the actual version of `lfit`, only the CLLS, NLLM and LMND regression methods support the above discussed way of outlier clipping.</p> <h3>Multiple data blocks:</h3>
<dl> 
<dt><b>-i</b>&lt;key&gt; &lt;input file name&gt;</dt> 
<dd>Input file name for the data block named as &lt;key&gt;.</dd> 
<dt><b>-c</b>&lt;key&gt; &lt;independent&gt;[:&lt;column index&gt;],...</dt> 
<dd>Column definitions (see also <b>-c</b>, <b>--columns</b>) for the given data block named as &lt;key&gt;.</dd> 
<dt><b>-f</b>&lt;key&gt; &lt;model function&gt;</dt> 
<dd>Expression for the model function assigned to the data block named as &lt;key&gt;.</dd> 
<dt><b>-y</b>&lt;key&gt; &lt;dependent expression&gt;</dt> 
<dd>Expression of the dependent variable for the data block named as &lt;key&gt;.</dd> 
<dt><b>-e</b>&lt;key&gt; &lt;errors&gt;</dt> 
<dd>Expression of the uncertainties for the data block named as &lt;key&gt;.</dd> 
<dt><b>-w</b>&lt;key&gt; &lt;weights&gt;</dt> 
<dd>Expression of the weights for the data block named as &lt;key&gt;. Note that like in the case of <b>-e</b>, <b>--errors</b> and <b>-w</b>, <b>--weights</b>, only one of the <b>-e</b>&lt;key&gt;, <b>-w</b>&lt;key&gt; arguments should be specified.</dd>
</dl> <h3>Constraints:</h3>
<dl> 
<dt><b>-t</b>, <b>--constraint</b>, <b>--constraints</b> &lt;expression&gt;{=&lt;&gt;}&lt;expression&gt;[,...]</dt> 
<dd>List of fit and domain constraints between the regression variables. Each fit constraint expression must be linear in the fit/regression variables. The program checks the linearity of the fit constraints and reports an error if any of the constraints are non-linear. A domain constraint can be any expression involving arbitrary binary arithmetic relation (such as strict greater than: '&gt;', strict less than: '&lt;', greater or equal to: '&gt;=' and less or requal to: '&lt;='). Constraints can be specified either by a comma-separated list after a single command line argument of <b>-t</b>, <b>--constraints</b> or by multiple of these command line arguments.</dd> 
<dt><b>-v</b>, <b>--variable</b> &lt;name&gt;:=&lt;value&gt;</dt> 
<dd>Another form of specifying constraints. The variable specifications after <b>-v</b>, <b>--variable</b> can also be used to define constraints by writing &quot;:=&quot; instead of &quot;=&quot; between the variable name and initial value. Thus, <b>-v</b> &lt;name&gt;:=&lt;value&gt; is equivalent to <b>-v</b> &lt;name&gt;=&lt;value&gt; <b>-t</b> &lt;name&gt;=&lt;value&gt;.</dd>
</dl> <h3>User-defined functions:</h3>
<dl> 
<dt><b>-x</b>, <b>--define</b>, <b>--macro</b> &lt;name&gt;(&lt;parameters&gt;)=&lt;definition expression&gt;</dt> 
<dd>With this option, the user can define additional functions (also called macros) on the top of the built-in functions and operators, dynamically loadaded functions and previously defined macros. Note that each such user-defined function must be stand-alone, i.e. external variables (such as fit/regression variables and independent variables) cannot be part of the definition expression, only the parameters of these functions.</dd>
</dl> <h3>Dynamically loaded extensions and functions:</h3>
<dl> 
<dt><b>-d</b>, <b>--dynamic</b> &lt;library&gt;:&lt;array&gt;[,...]</dt> 
<dd>Load the dynamically linked library (shared object) named &lt;library&gt; and import the global `lfit`-compatible set of functions defined in the arrays specified after the name of the library. The arrays must have to be declared with the type of 'lfitfunction', as it is defined in the file &quot;lfit.h&quot;. Each record in this array contains information about a certain imported function, namely the actual name of this function, flags specifying whether the function is differentiable and/or linear in its regression parameters, the number of regression variables and independent variables and the actual C subroutine that implements the evaulation of the function (and the optional computation of the partial derivatives). The module 'linear.c' and 'linear.so' provides a simple example that implements the &quot;line(a,b,x)=a*x+b&quot; function. This example function has two regression variables (&quot;a&quot; and &quot;b&quot;) and one independent variable (&quot;x&quot;) and the function itself is linear in the regression variables.</dd>
</dl> <h3>More on outputs:</h3>
<dl> 
<dt><b>-z</b>, <b>--columns-output</b> &lt;column indices&gt;</dt> 
<dd>Column indices where the results are written in evaluation mode. If this option is omitted, the results of the function evaluation are written sequentally. Otherwise, the input file is written to the output and the appropriate columns (specified here) are replaced by the respective results of the function evaluation. Thus, although the default column order is sequential, there is a significant difference between omitting this option and specifying &quot;-z 1,2,...,N&quot;. In the first case, the output file contains only the results of the function evaluations, while in the latter case, the first N columns of the original file are replaced with the results.</dd> 
<dt><b>--errors</b>, <b>--error-line</b>, <b>--error-columns</b></dt> 
<dd>Print the uncertainties of the fit/regression variables.</dd> 
<dt><b>-F</b>, <b>--format</b> &lt;variable name&gt;=&lt;format&gt;[,...]</dt> 
<dd>Format of the output in printf-style for each fit/regression variable(see <a href="/docs/linux/man/3-printf/">printf</a>(3)). The default format is %12.6g (6 signifiant figures).</dd> 
<dt><b>-F</b>, <b>--format</b> &lt;format&gt;[,...]</dt> 
<dd>Format of the output in evaluation mode. The default format is %12.6g (6 signifiant figures).</dd> 
<dt><b>-C</b>, <b>--correlation-format</b> &lt;format&gt;</dt> 
<dd>Format of the correlation matrix elements. The default format is %6.3f (3 significant figures).</dd> 
<dt><b>-g</b>, <b>--derived-variable[s]</b> &lt;variable name&gt;=&lt;expression&gt;[,...]</dt> 
<dd>Some of the regression and analysis methods are capable to compute the uncertainties and correlations for derived regression variables. These additional (and therefore not independent) variables can be defined with this command line option. In the definition expression one should use only the fit/regression variables (as defined by the <b>-v</b>, <b>--variables</b> command line argument). The output format of these variables can also be specified by the <b>-F</b>, <b>--format</b> command line argument.</dd> 
<dt><b>-u</b>, <b>--output-fitted</b> &lt;filename&gt;</dt> 
<dd>Neme of an output file into which those lines of the input are written that were involved in the final regression. This option is useful in the case of outlier clipping in order to see what was the actual subset of input data that was used in the fit (see also the <b>-n</b>, <b>--iterations</b> and <b>-r</b>, <b>--sigma</b> options).</dd> 
<dt><b>-j</b>, <b>--output-rejected</b> &lt;filename&gt;</dt> 
<dd>Neme of an output file into which those lines of the input are written that were rejected from the final regression. This option is useful in the case of outlier clipping in order to see what was the actual subset of input data where the dependent variable represented outlier points (see also the <b>-n</b>, <b>--iterations</b> and <b>-r</b>, <b>--sigma</b> options).</dd> 
<dt><b>-a</b>, <b>--output-all</b> &lt;filename&gt;</dt> 
<dd>File containing the lines of the input file that were involved in the complete regression analysis. This file is simply the original file, only the commented and empty lines are omitted.</dd> 
<dt><b>-p</b>, <b>--output-expression</b> &lt;filename&gt;</dt> 
<dd>In this file the model function is written in which the fit/regression variables are replaced by their best-fit values.</dd> 
<dt><b>-l</b>, <b>--output-variables</b> &lt;filename&gt;</dt> 
<dd>List of the names and values of the fit/regression variables in the same format as used after the <b>-v</b>, <b>--variables</b> command line argument. The content of this file can therefore be passed to subsequent invocations of `lfit`.</dd> 
<dt><b>--delta</b></dt> 
<dd>Write the individual differences between the independent variables and the evaluated best fit model function values for each line in the output files specified by the <b>-u</b>, <b>--output-fitted</b>, <b>-j</b>, <b>--output-rejected</b> and <b>-a</b>, <b>--output-all</b> command line options.</dd> 
<dt><b>--delta-comment</b></dt> 
<dd>Same as <b>--delta</b>, but the differences are written as a comment (i.e. separated by a '##' from the original input lines).</dd> 
<dt><b>--residual</b></dt> 
<dd>Write the final fit residual to the output file (after the list of the best-fit values for the fit/regression variables).</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2009-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
