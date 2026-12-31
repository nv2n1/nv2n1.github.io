---

title: "urxvt-eval(1)"
name: "urxvt-eval"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-eval/"
description: "eval – evaluate arbitrary perl code using actions"
---

<p>eval – evaluate arbitrary perl code using actions</p> <h2>EXAMPLES</h2>
<pre>  URxvt.keysym.M-c: eval:selection_to_clipboard
  URxvt.keysym.M-v: eval:paste_clipboard
  URxvt.keysym.M-V: eval:paste_primary
  URxvt.keysym.M-Up: eval:scroll_up 1
  URxvt.keysym.M-Down: eval:scroll_down 1
  URxvt.keysym.M-Home: eval:scroll_to_top
  URxvt.keysym.M-End:  eval:scroll_to_bottom
</pre> <h2>DESCRIPTION</h2>
<p>Add support for evaluating arbitrary perl code using actions in keysym resources. If a keysym <i>action</i> takes the form &quot;eval:STRING&quot;, the specified <b>STRING</b> is evaluated as a Perl expression. While the full urxvt API is available, the following methods are also provided for users' convenience, as they implement basic actions:</p>
<dl> 
<dt>scroll_up $count</dt> 
 
<dt>scroll_up_pages $count</dt> 
 
<dt>scroll_down $count</dt> 
 
<dt>scroll_down_pages $count</dt> 
<dd>Scroll up or down by $count lines or pages.</dd> 
<dt>scroll_to_top</dt> 
 
<dt>scroll_to_bottom</dt> 
<dd>Scroll to the top or bottom of the scrollback.</dd> 
<dt>selection_to_clipboard</dt> 
<dd>Copy the selection to the CLIPBOARD.</dd> 
<dt>paste_primary</dt> 
 
<dt>paste_clipboard</dt> 
<dd>Paste the value of the PRIMARY or CLIPBOARD selection.</dd>
</dl>
