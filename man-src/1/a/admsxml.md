---
title: "admsXml(1)"
name: "admsxml"
section: "1"
letter: "a"
url: "/docs/linux/man/1-admsxml/"
description: "admsXml – An automatic device model synthesizer."
---

<p>admsXml – An automatic device model synthesizer.</p> <h2>SYNOPSIS</h2>
<pre><code>admsXml source [OPTIONS] -e script1 [-e script2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>admsXml is a code generator that converts electrical compact device models specified in high-level description language into ready-to-compile c code for the API of spice simulators.</p> <h2>FILES</h2>
<dl> 
<dt> source</dt> 
<dd>verilog-ams source code</dd> 
<dt> script1, ...</dt> 
<dd>admst scripts (xml format)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b> NAME</dt> 
<dd>predefine NAME as a macro, with definition `1'</dd> 
<dt><b>-D</b> NAME=DEFINITION</dt> 
<dd>predefine NAME as a macro, with definition DEFINITION</dd> 
<dt><b>-I</b> DIR</dt> 
<dd>Add directory DIR to search path for header files</dd> 
<dt><b>-x</b></dt> 
<dd>ignore file .adms.implicit.xml</dd> 
<dt><b>-xv</b></dt> 
<dd>do not check version number of scripts</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>miscellaneous info (release, web site, mailing list)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>version number</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>short help</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>- adms_info=&quot;yes&quot;|&quot;no&quot;</dt> 
<dd>print info [default=yes]</dd> 
<dt>- adms_usage=&quot;yes&quot;|&quot;no&quot;</dt> 
<dd>print usage [default=yes]</dd> 
<dt>- adms_verbose=&quot;yes&quot;|&quot;no&quot;</dt> 
<dd>print messages [default=no]</dd> 
<dt>- adms_debug=&quot;yes&quot;|&quot;no&quot;</dt> 
<dd>print more messages [default=no]</dd> 
<dt>- adms_dbg_vla=&quot;yes&quot;|&quot;no&quot;</dt> 
<dd>debug messages during vla parsing [default=no]</dd> 
<dt>- adms_dbg_xml=&quot;yes&quot;|&quot;no&quot;</dt> 
<dd>debug messages during xml parsing [default=no]</dd> 
<dt>- adms_dbg_pre=&quot;yes&quot;|&quot;no&quot;</dt> 
<dd>debug messages during vla preprocessing [default=no]</dd>
</dl> <h2>AVAILABILITY</h2>
<p>The latest version of admsXml can always be obtained from <b>mot-adms.sourceforge.net</b></p> <h2>REPORTING BUGS</h2>
<p>Known bugs are documented within the BUGS file. Report bugs to &lt;r29173@users.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>AUTHORS</h2>
<p>Written by Laurent Lemaitre &lt;r29173@users.sourceforge.net&gt;.</p>
