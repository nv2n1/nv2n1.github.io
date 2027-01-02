---
title: "tixMeter(3)"
name: "tixmeter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixmeter/"
description: "tixMeter – Create and manipulate Tix Meter widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixMeter - Create and manipulate Tix Meter widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixMeter pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>None.</p> <h2>STANDARD OPTIONS</h2>
<p>The Meter widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-fillcolor</b> <i>fillColor</i>] The color of the progress bar. [<b>-text</b> <i>text</i>] The text string to place inside the progress bar. If not specified, then the text string will be the percentage value specified by the <b>-value</b> option. [<b>-value</b> <i>value</i>] A real value that specifies the progress. Must be between 0.0 to 1.0.</p> <h2>DESCRIPTION</h2>
<p>The <b>tixMeter</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a Meter widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Meter widget such as its cursor and relief.</p>
<p>The Meter widget can be used to show the pregress of a background job which may take a long time to execute.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixMeter</b> command creates a new Tcl command whose name is the same as the path name of the Meter widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the Meter widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for Meter widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixMeter</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixMeter</b> command.</dd>
</dl> <h2>BINDINGS</h2>
<p>There is no bindings for the Meter widget.</p> <h2>KEYWORDS</h2>
<p>Tix(n), Meter Widget</p>
