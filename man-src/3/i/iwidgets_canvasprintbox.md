---
title: "iwidgets_canvasprintbox(3)"
name: "iwidgets_canvasprintbox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_canvasprintbox/"
description: "iwidgets::canvasprintbox – Create and manipulate a canvas print box widget"
---

<p>iwidgets::canvasprintbox – Create and manipulate a canvas print box widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::canvasprintbox pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Canvasprintbox</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  background           borderWidth      cursor</b>
<b>foreground        highlightBackground  highlightColor   highlightThickness</b>
<b>insertBackground  insertBorderWidth    insertOffTime    insertOnTime</b>
<b>insertWidth       relief               repeatDelay      repeatInterval</b>
<b>selectBackground  selectBorderWidth    selectForeground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p>  <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>filename</b>
Class:	<b>FileName</b>
Command-Line Switch:	<b>-filename</b></pre>
<dl> 
 
<dd>The file to write the postscript output to (Only when output is set to &quot;file&quot;). If posterizing is turned on and <b>hpagecnt</b> and/or <b>vpagecnt</b> is more than 1, x.y is appended to the filename where x is the horizontal page number and y the vertical page number.</dd>
</dl>

<pre>Name:	<b>hpagecnt</b>
Class:	<b>PageCnt</b>
Command-Line Switch:	<b>-hpagecnt</b></pre>
<dl> 
 
<dd>Is used in combination with <b>posterize</b> to determine over how many pages the output should be distributed. This attribute specifies how many pages should be used horizontaly. Any change to this attribute will automatically update the &quot;stamp&quot;. Defaults to 1.</dd>
</dl>

<pre>Name:	<b>orient</b>
Class:	<b>Orient</b>
Command-Line Switch:	<b>-orient</b></pre>
<dl> 
 
<dd>Determines the orientation of the output to the printer (or file). It can take the value &quot;portrait&quot; or &quot;landscape&quot; (default). Changes to this attribute will be reflected immediately in the &quot;stamp&quot;. Defaults to &quot;landscape&quot; but will be changed automaticaly to the value deemed appropiate for the current canvas. Setting this attribute when the canvasprintbox is first constructed (instead of using the &quot;configure&quot; method) will turn off the auto adjustment of this attribute.</dd>
</dl>

<pre>Name:	<b>output</b>
Class:	<b>Output</b>
Command-Line Switch:	<b>-output</b></pre>
<dl> 
 
<dd>Specifies where the postscript output should go: to the printer or to a file. Can take on the values &quot;printer&quot; or &quot;file&quot;. The corresponding entry-widget will reflect the contents of either the <b>printcmd</b> attribute or the <b>filename</b> attribute. Defaults to &quot;printer&quot;.</dd>
</dl>

<pre>Name:	<b>pageSize</b>
Class:	<b>PageSize</b>
Command-Line Switch:	<b>-pagesize</b></pre>
<dl> 
 
<dd>The pagesize the printer supports. Changes to this attribute will be reflected immediately in the &quot;stamp&quot;. Defaults to &quot;a4&quot;.</dd>
</dl>

<pre>Name:	<b>posterize</b>
Class:	<b>Posterize</b>
Command-Line Switch:	<b>-posterize</b></pre>
<dl> 
 
<dd>Indicates if posterizing is turned on or not. Posterizing the output means that it is possible to distribute the output over more than one page. This way it is possible to print a canvas/region which is larger than the specified pagesize without stretching. If used in combination with stretching it can be used to &quot;blow up&quot; the contents of a canvas to as large as size as you want (See attributes: hpagecnt and vpagecnt). Any change to this attribute will automatically update the &quot;stamp&quot;. Defaults to 0.</dd>
</dl>

<pre>Name:	<b>printCmd</b>
Class:	<b>PrintCmd</b>
Command-Line Switch:	<b>-printcmd</b></pre>
<dl> 
 
<dd>The command to execute when printing the postscript output. The command will get the postscript directed to its standard input (Only when output is set to &quot;printer&quot;). Defaults to &quot;lpr&quot;.</dd>
</dl>

<pre>Name:	<b>printRegion</b>
Class:	<b>PrintRegion</b>
Command-Line Switch:	<b>-printregion</b></pre>
<dl> 
 
<dd>A list of four coordinates specifying which part of the canvas to print. An empty list means that the canvas' entire <b>scrollregion</b> should be printed. Any change to this attribute will automatically update the &quot;stamp&quot;. Defaults to an empty list.</dd>
</dl>

<pre>Name:	<b>stretch</b>
Class:	<b>Stretch</b>
Command-Line Switch:	<b>-stretch</b></pre>
<dl> 
 
<dd>Determines if the output should be stretched to fill the page (as defined by the attribute pagesize) as large as possible. The aspect-ratio of the output will be retained and the output will never fall outside of the boundaries of the page. Defaults to 0 but will be changed automaticaly to the value deemed appropiate for the current canvas. Setting this attribute when the canvasprintbox is first constructed (instead of using the &quot;configure&quot; method) will turn off the auto adjustment of this attribute.</dd>
</dl>

<pre>Name:	<b>vPageCnt</b>
Class:	<b>PageCnt</b>
Command-Line Switch:	<b>-vpagecnt</b></pre>
<dl> 
 
<dd>Is used in combination with &quot;posterize&quot; to determine over how many pages the output should be distributed. This attribute specifies how many pages should be used verticaly. Any change to this attribute will automatically update the &quot;stamp&quot;. Defaults to 1.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>Implements a print box for printing the contents of a canvas widget to a printer or a file. It is possible to specify page orientation, the number of pages to print the image on and if the output should be stretched to fit the page. Options exist to control the appearance and actions of the widget.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::canvasprintbox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for canvasprintbox widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::canvasprintbox</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::canvasprintbox</b> command.</dd> 
<dt><i>pathName</i> <b>getoutput</b></dt> 
<dd>Returns the value of the <b>printercmd</b> or <b>filename</b> option depending on the current setting of <b>output</b>.</dd> 
<dt><i>pathName</i> <b>print</b></dt> 
<dd>Perfrom the actual printing of the canvas using the current settings of all the attributes. Returns a boolean indicating wether the printing was successful or not.</dd> 
<dt><i>pathName</i> <b>refresh</b></dt> 
<dd>Retrieves the current value for all edit fields and updates the stamp accordingly. Is useful for Apply-buttons.</dd> 
<dt><i>pathName</i> <b>setcanvas</b> <i>canvas</i></dt> 
<dd>This is used to set the <i>canvas</i> that has to be printed. A stamp-sized copy will automatically be drawn to show how the output would look with the current settings.</dd> 
<dt><i>pathName </i><b>stop</b></dt> 
<dd>Stops the drawing of the &quot;stamp&quot;. I'm currently unable to detect when a Canvasprintbox gets destroyed or withdrawn. It's therefore advised that you perform a stop before you do something like that.</dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>prtflentry</b>
Class:	<b>Entry</b></pre>
<dl> 
 
<dd>The prtflentry component is the entry field for user input of the <b>filename</b> or <b>printer</b> command (depending on the value of <b>output</b>).</dd>
</dl>

<pre>Name:	<b>hpcnt</b>
Class:	<b>Entry</b></pre>
<dl> 
 
<dd>The hpcnt component is the entry field for user input of the number of pages to use horizontaly when <b>posterize</b> is turned on. <br/> <pre>Name:	<b>vpcnt</b>
Class:	<b>Entry</b></pre> </dd> 
 
<dd>The vpcnt component is the entry field for user input of the number of pages to use verticaly when <b>posterize</b> is turned on.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::canvasprintbox .fsb -orient landscape -stretch 1
pack .fsb -padx 10 -pady 10 -fill both -expand yes </pre>  <h2>AUTHOR</h2>
<p>Tako Schotanus</p>
<p>Tako.Schotanus@bouw.tno.nl</p> <h2>KEYWORDS</h2>
<p>canvasprintbox, widget</p>
