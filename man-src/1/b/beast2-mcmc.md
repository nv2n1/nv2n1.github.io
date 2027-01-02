---
title: "beast2-mcmc(1)"
name: "beast2-mcmc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-beast2-mcmc/"
description: "beast2-mcmc – Bayesian MCMC phylogenetic inference"
---

<p>beast2-mcmc – Bayesian MCMC phylogenetic inference</p> <h2>SYNOPSIS</h2>
<pre><code>beast2-mcmc [-window] [-options] [-working] [-seed] [-prefix &lt;PREFIX&gt;] [-statefile &lt;STATEFILE&gt;] [-overwrite] [-resume] [-validate] [-errors &lt;i&gt;] [-threads &lt;i&gt;] [-java] [-noerr] [-loglevel &lt;LEVEL&gt;] [-instances &lt;i&gt;] [-beagle] [-beagle_info] [-beagle_order &lt;order&gt;] [-beagle_CPU] [-beagle_GPU] [-beagle_SSE] [-beagle_single] [-beagle_double] [-beagle_scaling &lt;default|none|dynamic|always&gt;] [-help] [-version] [&lt;input-file-name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>BEAST is a cross-platform program for Bayesian MCMC analysis of molecular sequences. It is entirely orientated towards rooted, time-measured phylogenies inferred using strict or relaxed molecular clock models. It can be used as a method of reconstructing phylogenies but is also a framework for testing evolutionary hypotheses without conditioning on a single tree topology. BEAST uses MCMC to average over tree space, so that each tree is weighted proportional to its posterior probability. Included is a simple to use user-interface program for setting up standard analyses and a suit of programs for analysing the results.</p>
<p>This is no new upstream version of beast-mcmc (1.x) but rather a rewritten version.</p> <h2>OPTIONS</h2>
<p><b>-window</b> Provide a console window</p>
<p><b>-options</b> Display an options dialog</p>
<p><b>-working</b> Change working directory to input file's directory</p>
<p><b>-seed</b> Specify a random number generator seed</p>
<p><b>-prefix</b> Specify a prefix for all output log filenames</p>
<p><b>-statefile</b> Specify the filename for storing/restoring the state</p>
<p><b>-overwrite</b> Allow overwriting of log files</p>
<p><b>-resume</b> Allow appending of log files</p>
<p><b>-validate</b> Parse the XML, but do not run <b>--</b> useful for debugging XML</p>
<p><b>-errors</b> Specify maximum number of numerical errors before stopping</p>
<p><b>-threads</b> The number of computational threads to use (default 1), <b>-1</b> for number of cores</p>
<p><b>-java</b> Use Java only, no native implementations</p>
<p><b>-noerr</b> Suppress all output to standard error</p>
<p><b>-loglevel</b> error,warning,info,debug,trace</p>
<p><b>-instances</b> divide site patterns amongst number of threads (use with <b>-threads</b> option)</p>
<p><b>-beagle</b> Use beagle library if available</p>
<p><b>-beagle_info</b> BEAGLE: show information on available resources</p>
<p><b>-beagle_order</b> BEAGLE: set order of resource use</p>
<p><b>-beagle_CPU</b> BEAGLE: use CPU instance</p>
<p><b>-beagle_GPU</b> BEAGLE: use GPU instance if available</p>
<p><b>-beagle_SSE</b> BEAGLE: use SSE extensions if available</p>
<p><b>-beagle_single</b> BEAGLE: use single precision if available</p>
<p><b>-beagle_double</b> BEAGLE: use double precision if available</p>
<p><b>-beagle_scaling</b> BEAGLE: specify scaling scheme to use</p>
<p><b>-help</b> Print this information and stop</p>
<p><b>-version</b> Print version and stop</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>beast2-mcmc test.xml</dd> 
 
<dd>beast2-mcmc <b>-window</b> test.xml</dd> 
 
<dd>beast2-mcmc <b>-help</b></dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
