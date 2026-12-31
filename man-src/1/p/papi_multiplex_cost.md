---

title: "papi_multiplex_cost(1)"
name: "papi_multiplex_cost"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papi_multiplex_cost/"
description: "papi_multiplex_cost – computes execution time costs for basic PAPI operations on multiplexed EventSets."
---

<p>papi_multiplex_cost – papi_multiplex_cost utility.</p>
<p>file papi_multiplex_cost.c</p> <h2>NAME</h2>
<p>papi_multiplex_cost - computes execution time costs for basic PAPI operations on multiplexed EventSets.</p> <h2>Synopsis</h2>
<pre><code>papi_cost [-m, --min &lt; min &gt;] [-x, --max &lt; max &gt;] [-k,-s]</code></pre><h2>Description</h2>
<p>papi_multiplex_cost is a PAPI utility program that computes the min / max / mean / std. deviation of execution times for PAPI start/stop pairs and for PAPI reads on multiplexed eventsets. This information provides the basic operating cost to a user's program for collecting hardware counter data. Command line options control display capabilities.</p> <h2>Options</h2>
<ul> <li>-m &lt; Min number of events to test &gt;</li> <li>-x &lt; Max number of events to test &gt;</li> <li>-k, Do not time kernel multiplexing</li> <li>-s, Do not ime software multiplexed EventSets</li> <li>-t THRESHOLD, Test with THRESHOLD iterations of counting loop.</li>
</ul> <h2>Bugs</h2>
<p>There are no known bugs in this utility. If you find a bug, it should be reported to the PAPI Mailing List at ptools-perfapi@icl.utk.edu.</p>
