---
title: "CDKparsePosition(3)"
name: "cdkparseposition"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdkparseposition/"
description: "cdk_params – Cdk command-line parsing"
---

<p>cdk_params – <i>Cdk</i> command-line parsing</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int CDKparamNumber (</b></dt> 
<dd> <pre><b>CDK_PARAMS *</b><i>params</i><b>,</b>
<b>int </b><i>option</i><b>);</b></pre> </dd> 
<dt><b>int CDKparamNumber2 (</b></dt> 
<dd> <pre><b>CDK_PARAMS *</b><i>params</i><b>,</b>
<b>int </b><i>option</i><b>,</b>
<b>int </b><i>missing</i><b>);</b></pre> </dd> 
<dt><b>char * CDKparamString (</b></dt> 
<dd> <pre><b>CDK_PARAMS *</b><i>params</i><b>,</b>
<b>int </b><i>option</i><b>);</b></pre> </dd> 
<dt><b>char * CDKparamString2 (</b></dt> 
<dd> <pre><b>CDK_PARAMS *</b><i>params</i><b>,</b>
<b>int </b><i>option</i><b>,</b>
<b>const char *</b><i>missing</i><b>);</b></pre> </dd> 
<dt><b>void CDKparseParams (</b></dt> 
<dd> <pre><b>int </b><i>argc</i><b>,</b>
<b>char **</b><i>argv</i><b>,</b>
<b>CDK_PARAMS *</b><i>params</i><b>,</b>
<b>const char *</b><i>options</i><b>);</b></pre> </dd> 
<dt><b>int CDKparsePosition (</b></dt> 
<dd> <pre><b>char *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>int CDKparamValue (</b></dt> 
<dd> <pre><b>CDK_PARAMS * </b><i>params</i><b>,</b>
<b>int </b><i>option</i><b>,</b>
<b>int </b><i>missing</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These are a set of functions used to implement the command-line utilities and demonstration programs for Cdk. Rather than set the programs' options at initialization, they construct a simple database which holds the common parameters using <b>CDKparseParams()</b>.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>CDKparamNumber</b></dt> 
<dd>Retrieves an integer (or boolean) option value from the parsed command-line.</dd> 
<dt><b>CDKparamNumber2</b></dt> 
<dd>Retrieves an optional integer (or boolean) value from the parsed command-line. If the command line option is not present, the <i>missing</i> value is used.</dd> 
<dt><b>CDKparamString</b></dt> 
<dd>Retrieves a string option value from the parsed command-line.</dd> 
<dt><b>CDKparamString2</b></dt> 
<dd>Retrieve an optional string option value from the parsed command-line.</dd> 
<dt><b>CDKparamValue</b></dt> 
<dd>Retrieve an integer (or boolean) option value from the parsed command-line.</dd> 
<dt><b>CDKparseParams</b></dt> 
<dd>Parse the given argc/argv command-line, with the options passed to getopt()'s 3rd parameter.</dd> 
<dt><b>CDKparsePosition</b></dt> 
<dd>Parse the string as one of CDK's positioning keywords, or an actual position.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3)</p>
