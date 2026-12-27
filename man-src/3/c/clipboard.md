---
title: "clipboard(3)"
name: "clipboard"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clipboard/"
description: "clipboard – Manipulate Tk clipboard"
---

<p>clipboard – Manipulate Tk clipboard</p> <h2>SYNOPSIS</h2>
<p>clipboard option ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command provides a Tcl interface to the Tk clipboard, which stores data for later retrieval using the selection mechanism (via the <b>-selection CLIPBOARD</b> option). In order to copy data into the clipboard, <b>clipboard clear</b> must be called, followed by a sequence of one or more calls to <b>clipboard</b> <b>append</b>. To ensure that the clipboard is updated atomically, all appends should be completed before returning to the event loop.</p>
<p>The first argument to <b>clipboard</b> determines the format of the rest of the arguments and the behavior of the command. The following forms are currently supported:</p>
<dl> 
<dt><b>clipboard append</b> ?<b>-displayof</b> <i>window</i>? ?<b>-format</b> <i>format</i>? ?<b>-type</b> <i>type</i>? ?<b>--</b>? <i>data</i></dt> 
<dd>Appends <i>data</i> to the clipboard on <i>window</i>'s display in the form given by <i>type</i> with the representation given by <i>format</i> and claims ownership of the clipboard on <i>window</i>'s display.</dd>
</dl> <p><i>Type</i> specifies the form in which the selection is to be returned (the desired “target” for conversion, in ICCCM terminology), and should be an atom name such as <b>STRING</b> or <b>FILE_NAME</b>; see the Inter-Client Communication Conventions Manual for complete details. <i>Type</i> defaults to <b>STRING</b>.</p>
<p>The <i>format</i> argument specifies the representation that should be used to transmit the selection to the requester (the second column of Table 2 of the ICCCM), and defaults to <b>STRING</b>. If <i>format</i> is <b>STRING</b>, the selection is transmitted as 8-bit ASCII characters. If <i>format</i> is <b>ATOM</b>, then the <i>data</i> is divided into fields separated by white space; each field is converted to its atom value, and the 32-bit atom value is transmitted instead of the atom name. For any other <i>format</i>, <i>data</i> is divided into fields separated by white space and each field is converted to a 32-bit integer; an array of integers is transmitted to the selection requester. Note that strings passed to <b>clipboard append</b> are concatenated before conversion, so the caller must take care to ensure appropriate spacing across string boundaries. All items appended to the clipboard with the same <i>type</i> must have the same <i>format</i>.</p>
<p>The <i>format</i> argument is needed only for compatibility with clipboard requesters that do not use Tk. If the Tk toolkit is being used to retrieve the <b>CLIPBOARD</b> selection then the value is converted back to a string at the requesting end, so <i>format</i> is irrelevant.</p>
<p>A <b>--</b> argument may be specified to mark the end of options: the next argument will always be used as <i>data</i>. This feature may be convenient if, for example, <i>data</i> starts with a <b>-</b>.</p> <dl> 
<dt><b>clipboard clear</b> ?<b>-displayof</b> <i>window</i>?</dt> 
<dd>Claims ownership of the clipboard on <i>window</i>'s display and removes any previous contents. <i>Window</i> defaults to “.”. Returns an empty string.</dd> 
<dt><b>clipboard get</b> ?<b>-displayof</b> <i>window</i>? ?<b>-type</b> <i>type</i>?</dt> 
<dd>Retrieve data from the clipboard on <i>window</i>'s display. <i>Window</i> defaults to “.”. <i>Type</i> specifies the form in which the data is to be returned and should be an atom name such as <b>STRING</b> or <b>FILE_NAME</b>. <i>Type</i> defaults to <b>STRING</b>. This command is equivalent to “<b>selection get</b> <b>-selection CLIPBOARD</b>”.</dd>
</dl> <p>Note that on modern X11 systems, the most useful type to retrieve for transferred strings is not <b>STRING</b>, but rather <b>UTF8_STRING</b>.</p> <h2>EXAMPLES</h2>
<p>Get the current contents of the clipboard.</p> <pre>if {[catch {<b>clipboard get</b>} contents]} {
    # There were no clipboard contents at all
}</pre> <p>Set the clipboard to contain a fixed string.</p> <pre><b>clipboard clear</b>
<b>clipboard append</b> &quot;some fixed string&quot;</pre> <p>You can put custom data into the clipboard by using a custom <b>-type</b> option. This is not necessarily portable, but can be very useful. The method of passing Tcl scripts this way is effective, but should be mixed with safe interpreters in production code.</p> <pre># This is a very simple canvas serializer;
# it produces a script that recreates the item(s) when executed
proc getItemConfig {canvas tag} {
   set script {}
   foreach item [$canvas find withtag $tag] {
      append script {$canvas create } [$canvas type $item]
      append script { } [$canvas coords $item] { }
      foreach config [$canvas itemconf $item] {
         lassign $config name - - - value
         append script [list $name $value] { }
      }
      append script \n
   }
   return [string trim $script]
}
# Set up a binding on a canvas to cut and paste an item
set c [canvas .c]
pack $c
$c create text 150 30 -text &quot;cut and paste me&quot;
bind $c &lt;&lt;Cut&gt;&gt; {
   <b>clipboard clear</b>
   <b>clipboard append -type</b> TkCanvasItem \
         [getItemConfig %W current]
   # Delete because this is cut, not copy.
   %W delete current
}
bind $c &lt;&lt;Paste&gt;&gt; {
   catch {
      set canvas %W
      eval [<b>clipboard get -type</b> TkCanvasItem]
   }
}</pre> <h2>SEE ALSO</h2>
<p>interp(3tcl), selection(3tk)</p> <h2>KEYWORDS</h2>
<p>clear, format, clipboard, append, selection, type</p>
