---
title: "tixInputOnly(3)"
name: "tixinputonly"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixinputonly/"
description: "tixInputOnly – Create and manipulate TIX InputOnly widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixInputOnly - Create and manipulate TIX <b>InputOnly</b> widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixInputOnly pathName ?options? -cursor -width -height</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<p><b>TixInputOnly</b> does not have any widget specific options.</p> <h2>DESCRIPTION</h2>
<p>The <b>tixInputOnly</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a <b>tixInputOnly</b> widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the <b>tixInputOnly</b> such as its cursor or width.</p>
<p><b>TixInputOnly</b> widgets are not visible to the user. The only purpose of <b>TixInputOnly</b> widgets are to accept inputs from the user, which can be done with the <b>bind</b> command.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>tixInputOnly</b> command creates a new Tcl command whose name is the same as the path name of the <b>tixInputOnly</b>'s window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the InputOnly widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for <b>tixInputOnly</b> widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixInputOnly</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixInputOnly</b> command.</dd>
</dl> <h2>BINDINGS</h2>
<p><b>tixInputOnly</b> widgets have no default bindings.</p> <h2>BUGS</h2>
<p><b>tixInputOnly</b> is currently implemented for the Unix version of Tix only.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
