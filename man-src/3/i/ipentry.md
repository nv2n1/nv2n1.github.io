---
title: "ipentry(3)"
name: "ipentry"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipentry/"
description: "ipentry – An IP address entry widget"
---

<p>ipentry – An IP address entry widget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require Tk 8.4</p><p>package require ipentry ?0.3.2?</p><p>::ipentry::ipentry pathName ?option value...?</p><p>::ipentry::ipentry6 pathName ?option value...?</p><p>pathName complete</p><p>pathName get</p><p>pathName insert iplist</p><p>pathName icursor index</p><p>pathName configure option value...</p><p>pathName cget option</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a widget for the entering of a IP address.</p>
<dl> 
<dt><b>::ipentry::ipentry</b> <i>pathName</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Creates a new IPv4 ipentry widget and configures it with the given options and their values.</dd> 
<dt><b>::ipentry::ipentry6</b> <i>pathName</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Creates a new ipentry widget for the entry of an IPv6 address. All options are the same as the IPv4 widget.</dd>
</dl>
<p>Each widget created with the command above supports the following methods:</p>
<dl> 
<dt><i>pathName</i> <b>complete</b></dt> 
<dd>Returns a boolean value. True indicates that the entry contains a complete IP address, meaning all fields have a value. In some cases IPv6 address are valid when fields are missing. You will need to do your own validation to detect this.</dd> 
<dt><i>pathName</i> <b>get</b></dt> 
<dd>Returns the contents of the entry as a list consisting of 4 or 8 elements.</dd> 
<dt><i>pathName</i> <b>insert</b> <i>iplist</i></dt> 
<dd>IPv4 Takes a list of 4 elements and inserts one into each quad of the entry, in order. All values in the list must be empty or integers. Values outside the range 0 to 255 are modified to be within the range. IPv6 Takes a list of 8 elements and inserts one into each quad of the entry, in order. All values in the list must be empty or 1 to 4 hex digits.</dd> 
<dt><i>pathName</i> <b>icursor</b> <i>index</i></dt> 
<dd>Sets the position of the widgets insertion cursor. Only integer values between 0 and 15 are valid for ipentry and 0 to 31 for ipentry6. Setting the icursor will only have an effect if the widget already has the input focus.</dd> 
<dt><i>pathName</i> <b>configure</b> <i>option</i> <i>value</i>...</dt> 
<dd>Modifies the configuration of the widget. For options and their meaning see the widget options section.</dd> 
<dt><i>pathName</i> <b>cget</b> <i>option</i></dt> 
<dd>Returns information about the current configuration of the widget, for the specified option. For options and their meaning see the widget options section.</dd>
</dl> <h2>WIDGET OPTIONS</h2>
<pre>Command-Line Switch:	<b>-textvariable</b>
Database Name:	<b>textvariable</b>
Database Class:	<b>Variable</b>
</pre>
<dl> 
 
<dd>The name of a variable which holds the value of the IP address. The value must be a string of the form NNN.NNN.NNN.NNN for IPv4 or HHHH:HHHH:HHHH:HHHH:HHHH:HHHH:HHHH:HHHH for IPv6 where H is a hex digit. The variable will be modified to represent a valid IP address if it is not already.</dd>
</dl>

<pre>Command-Line Switch:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b>
</pre>
<dl> 
 
<dd>Specifies one of three states for the entry: <b>normal</b>, <b>disabled</b>, or <b>readonly</b>.</dd>
</dl>

<pre>Command-Line Switch:	<b>-font</b>
Database Name:	<b>font</b>
Database Class:	<b>Font</b>
</pre>

<pre>Command-Line Switch:	<b>-bd</b>
Database Name:	<b>borderWidth</b>
Database Class:	<b>BorderWidth</b>
</pre>

<pre>Command-Line Switch:	<b>-fg</b>
Database Name:	<b>foreground</b>
Database Class:	<b>Foreground</b>
</pre>

<pre>Command-Line Switch:	<b>-bg</b>
Database Name:	<b>background</b>
Database Class:	<b>Background</b>
</pre>

<pre>Command-Line Switch:	<b>-relief</b>
Database Name:	<b>relief</b>
Database Class:	<b>Relief</b>
</pre>

<pre>Command-Line Switch:	<b>-highlightthickness</b>
Database Name:	<b>highlightThickness</b>
Database Class:	<b>HighlightThickness</b>
</pre>

<pre>Command-Line Switch:	<b>-highlightcolor</b>
Database Name:	<b>highlightColor</b>
Database Class:	<b>HighlightColor</b>
</pre>

<pre>Command-Line Switch:	<b>-highlightbackground</b>
Database Name:	<b>highlightBackground</b>
Database Class:	<b>HighlightBackground</b>
</pre>

<pre>Command-Line Switch:	<b>-selectbackground</b>
Database Name:	<b>selectBackground</b>
Database Class:	<b>Background</b>
</pre>

<pre>Command-Line Switch:	<b>-selectforeground</b>
Database Name:	<b>selectForeground</b>
Database Class:	<b>Foreground</b>
</pre>

<pre>Command-Line Switch:	<b>-selectborderwidth</b>
Database Name:	<b>selectBorderWidth</b>
Database Class:	<b>BorderWidth</b>
</pre>

<pre>Command-Line Switch:	<b>-disabledbackground</b>
Database Name:	<b>disabledBackground</b>
Database Class:	<b>DisabledBackground</b>
</pre>

<pre>Command-Line Switch:	<b>-disabledforeground</b>
Database Name:	<b>disabledForeground</b>
Database Class:	<b>DisabledForeground</b>
</pre>

<pre>Command-Line Switch:	<b>-readonlybackground</b>
Database Name:	<b>readonlyBackground</b>
Database Class:	<b>ReadonlyBackground</b>
</pre>

<pre>Command-Line Switch:	<b>-insertbackground</b>
Database Name:	<b>insertBackground</b>
Database Class:	<b>Background</b>
</pre>
<dl> 
 
<dd>Standard widget options. See <b>options</b> for a description of their meanings and values.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ipentry</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>entry, ip address, network</p> <h2>CATEGORY</h2>
<p>Widget</p>
