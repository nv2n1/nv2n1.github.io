---
title: "pca(3)"
name: "pca"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pca/"
description: "math::PCA – Package for Principal Component Analysis"
---

<p>math::PCA – Package for Principal Component Analysis</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.6 9?</p><p>package require math::linearalgebra 1.1</p><p>::math::PCA::createPCA data ?args?</p><p>$pca using ?number?|?-minproportion value?</p><p>$pca eigenvectors ?option?</p><p>$pca eigenvalues ?option?</p><p>$pca proportions ?option?</p><p>$pca approximate observation</p><p>$pca approximatOriginal</p><p>$pca scores observation</p><p>$pca distance observation</p><p>$pca qstatistic observation ?option?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The PCA package provides a means to perform principal components analysis in Tcl, using an object-oriented technique as facilitated by TclOO. It actually defines a single public method, <i>::math::PCA::createPCA</i>, which constructs an object based on the data that are passed to perform the actual analysis.</p>
<p>The methods of the PCA objects that are created with this command allow one to examine the principal components, to approximate (new) observations using all or a selected number of components only and to examine the properties of the components and the statistics of the approximations.</p>
<p>The package has been modelled after the PCA example provided by the original linear algebra package by Ed Hume.</p> <h2>COMMANDS</h2>
<p>The <i>math::PCA</i> package provides one public command:</p>
<dl> 
<dt><b>::math::PCA::createPCA</b> <i>data</i> ?args?</dt> 
<dd>Create a new object, based on the data that are passed via the <i>data</i> argument. The principal components may be based on either correlations or covariances. All observations will be normalised according to the mean and standard deviation of the original data.</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>- A list of observations (see the example below).</dd> 
<dt>list <i>args</i></dt> 
<dd>- A list of key-value pairs defining the options. Currently there is only one key: <i>-covariances</i>. This indicates if covariances are to be used (if the value is 1) or instead correlations (value is 0). The default is to use correlations.</dd>
</dl> <p>The PCA object that is created has the following methods:</p>
<dl> 
<dt><b>$pca using</b> ?number?|?-minproportion value?</dt> 
<dd>Set the number of components to be used in the analysis (the number of retained components). Returns the number of components, also if no argument is given.</dd>
</dl> <dl> 
<dt>int <i>number</i></dt> 
<dd>- The number of components to be retained</dd> 
<dt>double <i>value</i></dt> 
<dd>- Select the number of components based on the minimum proportion of variation that is retained by them. Should be a value between 0 and 1.</dd>
</dl> <dl> 
<dt><b>$pca eigenvectors</b> ?option?</dt> 
<dd>Return the eigenvectors as a list of lists.</dd>
</dl> <dl> 
<dt>string <i>option</i></dt> 
<dd>- By default only the <i>retained</i> components are returned. If all eigenvectors are required, use the option <i>-all</i>.</dd>
</dl> <dl> 
<dt><b>$pca eigenvalues</b> ?option?</dt> 
<dd>Return the eigenvalues as a list of lists.</dd>
</dl> <dl> 
<dt>string <i>option</i></dt> 
<dd>- By default only the eigenvalues of the <i>retained</i> components are returned. If all eigenvalues are required, use the option <i>-all</i>.</dd>
</dl> <dl> 
<dt><b>$pca proportions</b> ?option?</dt> 
<dd>Return the proportions for all components, that is, the amount of variations that each components can explain.</dd> 
<dt><b>$pca approximate</b> <i>observation</i></dt> 
<dd>Return an approximation of the observation based on the retained components</dd>
</dl> <dl> 
<dt>list <i>observation</i></dt> 
<dd>- The values for the observation.</dd>
</dl> <dl> 
<dt><b>$pca approximatOriginal</b></dt> 
<dd>Return an approximation of the original data, using the retained components. It is a convenience method that works on the complete set of original data.</dd> 
<dt><b>$pca scores</b> <i>observation</i></dt> 
<dd>Return the scores per retained component for the given observation.</dd>
</dl> <dl> 
<dt>list <i>observation</i></dt> 
<dd>- The values for the observation.</dd>
</dl> <dl> 
<dt><b>$pca distance</b> <i>observation</i></dt> 
<dd>Return the distance between the given observation and its approximation. (Note: this distance is based on the normalised vectors.)</dd>
</dl> <dl> 
<dt>list <i>observation</i></dt> 
<dd>- The values for the observation.</dd>
</dl> <dl> 
<dt><b>$pca qstatistic</b> <i>observation</i> ?option?</dt> 
<dd>Return the Q statistic, basically the square of the distance, for the given observation.</dd>
</dl> <dl> 
<dt>list <i>observation</i></dt> 
<dd>- The values for the observation.</dd> 
<dt>string <i>option</i></dt> 
<dd>- If the observation is part of the original data, you may want to use the corrected Q statistic. This is achieved with the option &quot;-original&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<p>TODO: NIST example</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>PCA</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>PCA, math, statistics, tcl</p> <h2>CATEGORY</h2>
<p>Mathematics</p>
