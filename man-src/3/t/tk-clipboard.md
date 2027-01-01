---
title: "Tk::Clipboard(3)"
name: "tk-clipboard"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-clipboard/"
description: "Tk::clipboard – Manipulate Tk clipboard"
---

<p>Tk::clipboard – Manipulate Tk clipboard</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;clipboardOption?(args)?</code></pre><h2>DESCRIPTION</h2>
<p>This command provides an interface to the Tk clipboard, which stores data for later retrieval using the selection mechanism. In order to copy data into the clipboard, <b>clipboardClear</b> must be called, followed by a sequence of one or more calls to <b>clipboardAppend</b>. To ensure that the clipboard is updated atomically, all appends should be completed before returning to the event loop.</p>
<p>The following methods are currently supported:</p>
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>clipboardClear</b></dt> 
<dd>Claims ownership of the clipboard on <i>$widget</i><i></i>'s display and removes any previous contents. Returns an empty string.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>clipboardAppend</b>(?<b>-format</b>=&gt;<i>format</i>?,?<b>-type</b>=&gt;<i>type</i>?,?<b>--</b>?,<i>data</i>)</dt> 
<dd>Appends <i>data</i> to the clipboard on $widget's display in the form given by <i>type</i> with the representation given by <i>format</i> and claims ownership of the clipboard on $widget's display.</dd>
</dl> 
<p><i>Type</i> specifies the form in which the selection is to be returned (the desired ``target'' for conversion, in ICCCM terminology), and should be an atom name such as STRING or FILE_NAME; see the Inter-Client Communication Conventions Manual for complete details. <i>Type</i> defaults to STRING.</p><p>The <i>format</i> argument specifies the representation that should be used to transmit the selection to the requester (the second column of Table 2 of the ICCCM), and defaults to STRING. If <i>format</i> is STRING, the selection is transmitted as 8-bit ASCII characters. See the Tk::Selection documentation for explanation of what happens if <i>format</i> is not STRING. Note that arguments passed to <b>clipboardAppend</b> are concatenated before conversion, so the caller must take care to ensure appropriate spacing across string boundaries. All items appended to the clipboard with the same <i>type</i> must have the same <i>format</i>.</p>
<p>A <b>--</b> argument may be specified to mark the end of options: the next argument will always be used as <i>data</i>. This feature may be convenient if, for example, <i>data</i> starts with a <b>-</b>.</p> 
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>clipboardGet</b>( ?-type? );</dt> 
<dd>Retrieve data from the clipboard on <i>widget</i>'s display. <i>-type</i> specifies the form in which the data is to be returned and should be an atom name such as STRING or FILE_NAME. Type defaults to STRING. This command is equivalent to &quot;SelectionGet( -selection =&gt; 'CLIPBOARD' )&quot;.</dd>
</dl> <h2>KEYWORDS</h2>
<p>clear, format, clipboard, append, selection, type</p>
