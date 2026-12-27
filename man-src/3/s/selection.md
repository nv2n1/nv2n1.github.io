---
title: "selection(3)"
name: "selection"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selection/"
description: "selection – Manipulate the X selection"
---

<p>selection – Manipulate the X selection</p> <h2>SYNOPSIS</h2>
<p>selection option ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command provides a Tcl interface to the X selection mechanism and implements the full selection functionality described in the X Inter-Client Communication Conventions Manual (ICCCM).</p>
<p>Note that for management of the <b>CLIPBOARD</b> selection (see below), the <b>clipboard</b> command may also be used.</p>
<p>The first argument to <b>selection</b> determines the format of the rest of the arguments and the behavior of the command. The following forms are currently supported:</p>
<dl> 
<dt><b>selection clear</b> ?<b>-displayof</b> <i>window</i>? ?<b>-selection</b> <i>selection</i>?</dt> 
<dd>If <i>selection</i> exists anywhere on <i>window</i>'s display, clear it so that no window owns the selection anymore. <i>Selection</i> specifies the X selection that should be cleared, and should be an atom name such as <b>PRIMARY</b> or <b>CLIPBOARD</b>; see the Inter-Client Communication Conventions Manual for complete details. <i>Selection</i> defaults to <b>PRIMARY</b> and <i>window</i> defaults to “.”. Returns an empty string.</dd> 
<dt><b>selection get</b> ?<b>-displayof</b> <i>window</i>? ?<b>-selection</b> <i>selection</i>? ?<b>-type</b> <i>type</i>?</dt> 
<dd>Retrieves the value of <i>selection</i> from <i>window</i>'s display and returns it as a result. <i>Selection</i> defaults to <b>PRIMARY</b> and <i>window</i> defaults to “.”. <i>Type</i> specifies the form in which the selection is to be returned (the desired “target” for conversion, in ICCCM terminology), and should be an atom name such as <b>STRING</b> or <b>FILE_NAME</b>; see the Inter-Client Communication Conventions Manual for complete details. <i>Type</i> defaults to <b>STRING</b>. The selection owner may choose to return the selection in any of several different representation formats, such as <b>STRING</b>, <b>UTF8_STRING</b>, <b>ATOM</b>, <b>INTEGER</b>, etc. (this format is different than the selection type; see the ICCCM for all the confusing details). If the selection is returned in a non-string format, such as <b>INTEGER</b> or <b>ATOM</b>, the <b>selection</b> command converts it to string format as a collection of fields separated by spaces: atoms are converted to their textual names, and anything else is converted to hexadecimal integers. Note that <b>selection get</b> does not retrieve the selection in the <b>UTF8_STRING</b> format unless told to.</dd> 
<dt><b>selection handle</b> ?<b>-selection</b> <i>s</i>? ?<b>-type</b> <i>t</i>? ?<b>-format</b> <i>f</i>? <i>window command</i></dt> 
<dd>Creates a handler for selection requests, such that <i>command</i> will be executed whenever selection <i>s</i> is owned by <i>window</i> and someone attempts to retrieve it in the form given by type <i>t</i> (e.g. <i>t</i> is specified in the <b>selection get</b> command). <i>S</i> defaults to <b>PRIMARY</b>, <i>t</i> defaults to <b>STRING</b>, and <i>f</i> defaults to <b>STRING</b>. If <i>command</i> is an empty string then any existing handler for <i>window</i>, <i>t</i>, and <i>s</i> is removed. Note that when the selection is handled as type <b>STRING</b> it is also automatically handled as type <b>UTF8_STRING</b> as well.</dd>
</dl> <p>When <i>selection</i> is requested, <i>window</i> is the selection owner, and <i>type</i> is the requested type, <i>command</i> will be executed as a Tcl command with two additional numbers appended to it (with space separators). The two additional numbers are <i>offset</i> and <i>maxChars</i>: <i>offset</i> specifies a starting character position in the selection and <i>maxChars</i> gives the maximum number of characters to retrieve. The command should return a value consisting of at most <i>maxChars</i> of the selection, starting at position <i>offset</i>. For very large selections (larger than <i>maxChars</i>) the selection will be retrieved using several invocations of <i>command</i> with increasing <i>offset</i> values. If <i>command</i> returns a string whose length is less than <i>maxChars</i>, the return value is assumed to include all of the remainder of the selection; if the length of <i>command</i>'s result is equal to <i>maxChars</i> then <i>command</i> will be invoked again, until it eventually returns a result shorter than <i>maxChars</i>. The value of <i>maxChars</i> will always be relatively large (thousands of characters).</p>
<p>If <i>command</i> returns an error then the selection retrieval is rejected just as if the selection did not exist at all.</p>
<p>The <i>format</i> argument specifies the representation that should be used to transmit the selection to the requester (the second column of Table 2 of the ICCCM), and defaults to <b>STRING</b>. If <i>format</i> is <b>STRING</b>, the selection is transmitted as 8-bit ASCII characters (i.e. just in the form returned by <i>command</i>, in the system <b>encoding</b>; the <b>UTF8_STRING</b> format always uses UTF-8 as its encoding). If <i>format</i> is <b>ATOM</b>, then the return value from <i>command</i> is divided into fields separated by white space; each field is converted to its atom value, and the 32-bit atom value is transmitted instead of the atom name. For any other <i>format</i>, the return value from <i>command</i> is divided into fields separated by white space and each field is converted to a 32-bit integer; an array of integers is transmitted to the selection requester.</p>
<p>The <i>format</i> argument is needed only for compatibility with selection requesters that do not use Tk. If Tk is being used to retrieve the selection then the value is converted back to a string at the requesting end, so <i>format</i> is irrelevant.</p> <dl> 
<dt><b>selection own</b> ?<b>-displayof</b> <i>window</i>? ?<b>-selection</b> <i>selection</i>?</dt> 
 
<dt><b>selection own</b> ?<b>-command</b> <i>command</i>? ?<b>-selection</b> <i>selection</i>? <i>window</i></dt> 
<dd>The first form of <b>selection own</b> returns the path name of the window in this application that owns <i>selection</i> on the display containing <i>window</i>, or an empty string if no window in this application owns the selection. <i>Selection</i> defaults to <b>PRIMARY</b> and <i>window</i> defaults to “.”.</dd>
</dl> <p>The second form of <b>selection own</b> causes <i>window</i> to become the new owner of <i>selection</i> on <i>window</i>'s display, returning an empty string as result. The existing owner, if any, is notified that it has lost the selection. If <i>command</i> is specified, it is a Tcl script to execute when some other window claims ownership of the selection away from <i>window</i>. <i>Selection</i> defaults to PRIMARY.</p> <h2>WIDGET FACILITIES</h2>
<p>The <b>text</b>, <b>entry</b>, <b>ttk::entry</b>, <b>listbox</b>, <b>spinbox</b> and <b>ttk::spinbox</b> widgets have the option <b>-exportselection</b>. If a widget has this option set to boolean <b>true</b>, then (in an unsafe interpreter) a selection made in the widget is automatically written to the <b>PRIMARY</b> selection.</p>
<p>A GUI event, for example <b>&lt;&lt;PasteSelection&gt;&gt;</b>, can copy the <b>PRIMARY</b> selection to certain widgets. This copy is implemented by a widget binding to the event. The binding script makes appropriate calls to the <b>selection</b> command.</p> <h2>PORTABILITY ISSUES</h2>
<p>On X11, the <b>PRIMARY</b> selection is a system-wide feature of the X server, allowing communication between different processes that are X11 clients.</p>
<p>On Windows, the <b>PRIMARY</b> selection is not provided by the system, but only by Tk, and so it is shared only between windows of a parent interpreter and its child interpreters. It is not shared between interpreters in different processes or different threads. Each parent interpreter has a separate <b>PRIMARY</b> selection that is shared only with its child interpreters which are not safe interpreters.</p> <h2>SECURITY</h2>
<p>A safe interpreter cannot read from the <b>PRIMARY</b> selection because its <b>selection</b> command is hidden. For this reason the <b>PRIMARY</b> selection cannot be written to the Tk widgets of a safe interpreter.</p>
<p>A Tk widget can have its option <b>-exportselection</b> set to boolean <b>true</b>, but in a safe interpreter this option has no effect: writing from the widget to the <b>PRIMARY</b> selection is disabled.</p>
<p>These are security features. A safe interpreter may run untrusted code, and it is a security risk if this untrusted code can read or write the <b>PRIMARY</b> selection used by other interpreters.</p> <h2>EXAMPLES</h2>
<p>On X11 platforms, one of the standard selections available is the <b>SECONDARY</b> selection. Hardly anything uses it, but here is how to read it using Tk:</p>
 <pre>set selContents [<b>selection get</b> -selection SECONDARY]</pre> <p>Many different types of data may be available for a selection; the special type <b>TARGETS</b> allows you to get a list of available types:</p>
 <pre>foreach type [<b>selection get</b> -type TARGETS] {
   puts &quot;Selection PRIMARY supports type $type&quot;
}</pre> <p>To claim the selection, you must first set up a handler to supply the data for the selection. Then you have to claim the selection...</p> <pre># Set up the data handler ready for incoming requests
set foo &quot;This is a string with some data in it... blah blah&quot;
<b>selection handle</b> -selection SECONDARY . getData
proc getData {offset maxChars} {
   puts &quot;Retrieving selection starting at $offset&quot;
   return [string range $::foo $offset [expr {$offset+$maxChars-1}]]
}
# Now we grab the selection itself
puts &quot;Claiming selection&quot;
<b>selection own</b> -command lost -selection SECONDARY .
proc lost {} {
   puts &quot;Lost selection&quot;
}</pre> <h2>SEE ALSO</h2>
<p>clipboard(3tk)</p> <h2>KEYWORDS</h2>
<p>clear, format, handler, ICCCM, own, selection, target, type</p>
