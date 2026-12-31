---

title: "papi_cost(1)"
name: "papi_cost"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papi_cost/"
description: "papi_cost – computes execution time costs for basic PAPI operations."
---

<p>papi_cost – papi_cost utility.</p>
<p>file papi_cost.c</p> <h2>NAME</h2>
<p>papi_cost - computes execution time costs for basic PAPI operations.</p> <h2>Synopsis</h2>
<pre><code>papi_cost [-dhps] [-b bins] [-t threshold]</code></pre><h2>Description</h2>
<p>papi_cost is a PAPI utility program that computes the min / max / mean / std. deviation of execution times for PAPI start/stop pairs and for PAPI reads. This information provides the basic operating cost to a user's program for collecting hardware counter data. Command line options control display capabilities.</p> <h2>Options</h2>
<ul> <li>-b &lt; bins &gt; Define the number of bins into which the results are partitioned for display. The default is 100.</li> <li>-d Display a graphical distribution of costs in a vertical histogram.</li> <li>-h Display help information about this utility.</li> <li>-p Display 25/50/75 perecentile results for making boxplots.</li> <li>-s Show the number of iterations in each of the first 10 standard deviations above the mean.</li> <li>-t &lt; threshold &gt; Set the threshold for the number of iterations to measure costs. The default is 1,000,000.</li>
</ul> <h2>Bugs</h2>
<p>There are no known bugs in this utility. If you find a bug, it should be reported to the PAPI Mailing List at ptools-perfapi@icl.utk.edu.</p>
