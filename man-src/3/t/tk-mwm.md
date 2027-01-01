---
title: "Tk::Mwm(3)"
name: "tk-mwm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-mwm/"
description: "Tk::Mwm – Communicate with the Motif(tm) window manager."
---

<p>Tk::Mwm – Communicate with the Motif(tm) window manager.</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::Mwm;</code></pre><p>$toplevel-&gt;mwmOption?(args)?</p><pre><code>$toplevel-&gt;mwm(option ?,args?)</code></pre><h2>DESCRIPTION</h2>
<p>Interface to special extentions supported by mwm.</p> <h2>METHODS</h2>
<dl> 
<dt><i>$toplevel</i><i></i>-&gt;<b>mwmDecoration</b>?(?option??=&gt;value? ?,...?)?</dt> 
<dd>When no options are given, this method returns the values of all the decorations options for the toplevel window with the <i>$toplevel</i><i></i>. When only one option is given without specifying the value, the current value of that option is returned. When more than one &quot;option-value&quot; pairs are passed to this method, the specified values will be assigned to the corresponding options. As a result, the appearance of the Motif decorations around the toplevel window will be changed. Possible options are: <b>-border</b>, <b>-menu</b>, <b>-maximize</b>, <b>-minimize</b>, <b>-resizeh</b> and <b>-title</b>. The value must be a Boolean value. The values returned by this command are undefined when the window is not managed by mwm.</dd> 
<dt><i>$toplevel</i><i></i>-&gt;<b>mwmIsmwmrunning</b></dt> 
<dd>This returns value is true if mwm is running on the screen where the specified window is located, false otherwise.</dd> 
<dt><i>$toplevel</i><i></i>-&gt;<b>mwmProtocol</b></dt> 
<dd>When no additional options are given, this method returns all protocols associated with this toplevel window.</dd> 
<dt><i>$toplevel</i><i></i>-&gt;<b>mwmProtocol</b>(<b>activate</b> =&gt; <i>protocol_name</i>)</dt> 
<dd>Activate the mwm protocol message in mwm's menu.</dd> 
<dt><i>$toplevel</i><i></i>-&gt;<b>MwmProtocol</b>(<b>add</b> =&gt; <i>protocol_name</i>, <i>menu_message</i>)</dt> 
<dd>Add a new mwm protocol message for this toplevel window. The message is identified by the string name specified in <i>protocol_name</i>. A menu item will be added into mwm's menu as specified by <i>menu_message</i>. Once a new mwm protocol message is added to a toplevel, it can be caught by the TK <b>protocol</b> method. Here is an example: <p>    <i>$toplevel</i><i></i>-&gt;<b>mwmProtocol</b>(<b>'add'</b> =&gt; 'MY_PRINT_HELLO', '&quot;Print Hello&quot; _H Ctrl&lt;Key&gt;H');</p> <p>    <i>$toplevel</i><i></i>-&gt;<b>protocol</b>(<b>'MY_PRINT_HELLO'</b> =&gt; sub {print &quot;Hello&quot;});</p> </dd> 
<dt><i>$toplevel</i><i></i>-&gt;<b>mwmProtocol</b>(<b>'deactivate'</b> =&gt; <i>protocol_name</i>)</dt> 
<dd>Deactivate the mwm protocol message in mwm's menu.</dd> 
<dt><i>$toplevel</i><i></i>-&gt;<b>mwmProtocol</b>(<b>'delete'</b> =&gt; <i>protocol_name</i>)</dt> 
<dd>Delete the mwm protocol message from mwm's menu. Please note that the window manager protocol handler associated with this protocol (by the <b>protocol</b> method) is not deleted automatically. You have to delete the protocol handle explicitly. E.g.: <p>    <i>$mw</i><i></i>-&gt;<b>mwmProtocol</b>(<b>'delete'</b> =&gt; 'MY_PRINT_HELLO');</p> <p>    <i>$mw</i><i></i>-&gt;<b>protocol</b>(<b>'MY_PRINT_HELLO'</b> =&gt; '');</p> </dd>
</dl> <h2>BUGS</h2>
<p>This is a Tix extension which perl/Tk has adopted. It has not been tested as perl/Tk's author has not got round to installing a Motif Window Manager.</p>
<p>On some versions of mwm, the <b>-border</b> will not disappear unless <b>-resizeh</b> is turned off. Also, the <b>-title</b> will not disappear unless all of <b>-title</b>, <b>-menu</b>, <b>-maximize</b> and <b>-minimize</b> are turned off.</p> <h2>SEE ALSO</h2>
<p>Tk::Wm Tk::tixWm Tk::Toplevel</p> <h2>KEYWORDS</h2>
<p>window manager, mwm, TIX</p> <h2>AUTHOR</h2>
<p>Ioi Kim Lam - ioi@graphics.cis.upenn.edu</p>
