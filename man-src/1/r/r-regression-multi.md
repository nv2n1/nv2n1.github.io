---
title: "r.regression.multi(1)"
name: "r-regression-multi"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-regression-multi/"
description: "r.regression.multi – Calculates multiple linear regression from raster maps."
---

<p><i></i><b>r.regression.multi</b> - Calculates multiple linear regression from raster maps.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, regression</p> <h2>SYNOPSIS</h2>
<p>r.regression.multi r.regression.multi --help r.regression.multi [-g] mapx=name[,name,...] mapy=name [residuals=name] [estimates=name] [output=name] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>mapx</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Map for x coefficient</dd> 
<dt><b>mapy</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Map for y coefficient</dd> 
<dt><b>residuals</b>=<i>name</i></dt> 
<dd>Map to store residuals</dd> 
<dt><b>estimates</b>=<i>name</i></dt> 
<dd>Map to store estimates</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>ASCII file for storing regression coefficients (output to screen if file not specified).</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>shell, json</i> <br/> Default: <i>shell</i> <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.regression.multi</i> calculates a multiple linear regression from raster maps, according to the formula <br/>
</p>
<pre>Y = b0 + sum(bi*Xi) + E
</pre>
<p>where <br/>
</p>
<pre>X = {X1, X2, ..., Xm}
m = number of explaining variables
Y = {y1, y2, ..., yn}
Xi = {xi1, xi2, ..., xin}
E = {e1, e2, ..., en}
n = number of observations (cases)
</pre>
<p>In R notation: <br/>
</p>
<pre>Y ~ sum(bi*Xi)
b0 is the intercept, X0 is set to 1
</pre>
<p><i>r.regression.multi</i> is designed for large datasets that can not be processed in R. A p value is therefore not provided, because even very small, meaningless effects will become significant with a large number of cells. Instead it is recommended to judge by the estimator b, the amount of variance explained (R squared for a given variable) and the gain in AIC (AIC without a given variable minus AIC global must be positive) whether the inclusion of a given explaining variable in the model is justified.</p> <h3>The global model</h3>
<p>The <i>b</i> coefficients (b0 is offset), R squared or coefficient of determination (Rsq) and F are identical to the ones obtained from R-stats’s lm() function and R-stats’s anova() function. The AIC value is identical to the one obtained from R-stats’s stepAIC() function (in case of backwards stepping, identical to the Start value). The AIC value corrected for the number of explaining variables and the BIC (Bayesian Information Criterion) value follow the logic of AIC.</p> <h3>The explaining variables</h3>
<p>R squared for each explaining variable represents the additional amount of explained variance when including this variable compared to when excluding this variable, that is, this amount of variance is explained by the current explaining variable after taking into consideration all the other explaining variables.</p>
<p>The F score for each explaining variable allows testing if the inclusion of this variable significantly increases the explaining power of the model, relative to the global model excluding this explaining variable. That means that the F value for a given explaining variable is only identical to the F value of the R-function <i>summary.aov</i> if the given explaining variable is the last variable in the R-formula. While R successively includes one variable after another in the order specified by the formula and at each step calculates the F value expressing the gain by including the current variable in addition to the previous variables, <i>r.regression.multi</i> calculates the F-value expressing the gain by including the current variable in addition to all other variables, not only the previous variables.</p>
<p>The AIC value is identical to the one obtained from the R-function stepAIC() when excluding this variable from the full model. The AIC value corrected for the number of explaining variables and the BIC value (Bayesian Information Criterion) value follow the logic of AIC. BIC is identical to the R-function stepAIC with k = log(n). AICc is not available through the R-function stepAIC.</p> <h2>EXAMPLE</h2>
<p>Multiple regression with soil K-factor and elevation, aspect, and slope (North Carolina dataset). Output maps are the residuals and estimates: <br/>
</p>
<pre>g.region raster=soils_Kfactor -p
r.regression.multi mapx=elevation,aspect,slope mapy=soils_Kfactor \
  residuals=soils_Kfactor.resid estimates=soils_Kfactor.estim
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.correlate,</i> <i>r.regression.line,</i> <i>r.stats</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.regression.multi source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
