---

title: "genpmda(1)"
name: "genpmda"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genpmda/"
description: "genpmda – Performance Co-Pilot PMDA Generator"
---

<p><b>genpmda</b> - Performance Co-Pilot PMDA Generator</p> <h2>SYNOPSIS</h2>
<pre><code>genpmda [-dv] [-D domain] [-n pmns] [-o dir] [-s stdpmid] [-t topdir] -c config -i IAM</code></pre><h2>DESCRIPTION</h2>
<p><b>genpmda</b> is a rapid application development tool for creating new Performance Metrics Domain Agents, see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3). It provides a very easy and efficient way to extend the Performance Co-pilot (PCP) with new performance metrics without needing to understand the low level details of how PMDAs are constructed.</p>
<p><b>genpmda</b> reads a config file containing an augmented Performance Metrics Name Space, see <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5), and automatically generates virtually all of the source code to implement a fully functional PMDA, including the Makefile, name space, support scripts for configuring the new PMDA, and the metrics help text. Fairly simple PMDAs can be automatically generated from the config file without writing any additional code. More complicated PMDAs, e.g. containing multiple instance domains, require only the refresh methods for the instance domains to be written manually.</p>
<p>An example of the config file format accepted by <b>genpmda</b> is given below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>Required options:</b></dt> 
 
<dt><b>-c</b><i> config</i></dt> 
<dd>input <i>config</i> file, see example below</dd> 
<dt><b>-i</b><i> IAM</i></dt> 
<dd>PMDA name <i>IAM</i>, should appear in <i>stdpmid</i> or the <b>-D</b> option must be used to specify a <i>domain</i>.</dd> 
<dt><b>Other options:</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>generate an Install script for a daemon PMDA (default is DSO)</dd> 
<dt><b>-D</b><i> domain</i></dt> 
<dd>use <i>domain</i> number in the generated <b>pmns</b> and <b>domain.h</b> (if <b>-s</b> is not given)</dd> 
<dt><b>-n</b><i> pmns</i></dt> 
<dd>use <i>pmns</i> as root of the namespace (default matches <b>-i</b> flag)</dd> 
<dt><b>-o</b><i> dir</i></dt> 
<dd>use <i>dir</i> for generated source code, default <b>./generated</b></dd> 
<dt><b>-s</b><i> stdpmid</i></dt> 
<dd>path to <i>stdpmid</i> (default <b>../../pmns/stdpmid</b>)</dd> 
<dt><b>-t</b><i> topdir</i></dt> 
<dd>use <i>topdir</i> in generated GNUmakefile, default <b>../../..</b></dd> 
<dt><b>-v</b></dt> 
<dd>print verbose messages about what <b>genpmda</b> is doing.</dd>
</dl>
<p>Example: <br/> Generate an &quot;example&quot; PMDA using domain 99:</p>
<p> <br/> <b>genpmda -D 99 -v -i EXAMPLE -c example.conf</b></p>
<p>Here is <i>example.conf</i> config file (for the required <b>-c</b> option): <br/> <br/>
</p>

<pre>example {
    metric
}
example.metric {
    ##  metric            string
    ##  pmid              EXAMPLE:CLUSTER:0
    ##  indom             PM_INDOM_NULL
    ##  type              PM_TYPE_STRING
    ##  units             PMDA_PMUNITS(0,0,0,0,0,0)
    ##  semantics         PM_SEM_DISCRETE
    ##  briefhelptext     one line help text for example.metric.string
    ##  helptext          long help text for example.metric.string
    ##  helptext          This is the second line of the long help text
    ##  helptext          and this is the third line.
    ##  fetch             function example_string_fetch_callback
    ##  code              atom-&gt;cp = &quot;hello world&quot;;
    ##  code              return 1;
    ##  endmetric
}
</pre>
 <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
