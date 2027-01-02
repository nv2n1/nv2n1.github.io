---
title: "Fvwm3MFL(1)"
name: "fvwm3mfl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm3mfl/"
description: "FvwmMFL – the Fvwm3 front-loader module"
---

<p>FvwmMFL – the Fvwm3 front-loader module</p> <h2>SYNOPSIS</h2>
<p>FvwmMFL can only be invoked by Fvwm3. Command line invocation of the FvwmMFL will not work.</p><p>This module has no command-line options.</p><h2>DESCRIPTION</h2>
<p>The <i>FvwmMFL</i> module provides access to Fvwm events over a unix-domain socket. This module is intended to provide externally-written programs (clients) the ability to receive information from Fvwm and to perform an action on that event.</p>
<p>The information from Fvwm3 is in the form of JSON packets. Each JSON packet has different fields, depending on the type requested.</p> <h2>COMMUNICATION</h2>
<p>The default unix-domain socket for <i>FvwmMFL</i> is <b>$TMPDIR/fvwmmfl/fvwm_mfl_$DISPLAY.sock</b>.</p>
<p>The path for where <b>fvwm_mfl_$DISPLAY.sock</b> is created can be changed by setting the <b>FVWMMFL_SOCKET_PATH</b> environment variable. <i>FvwmMFL</i> will create this if it does not exist, and set relevant permissions.</p> <h2>REGISTERING INTEREST</h2>
<p>Commands can be sent to <i>FvwmMFL</i> to control which information is sent the client. The <i>set</i> command is used for this. The table below shows which events can be subscribed to.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><i>Event</i></td> <td style="vertical-align: top;"><i>Description</i></td> </tr> <tr> <td style="vertical-align: top;">new_window</td> <td style="vertical-align: top;">Fired when a new window is mapped and visible.</td> </tr> <tr> <td style="vertical-align: top;">map</td> <td style="vertical-align: top;">Fired when a window is mapped.</td> </tr> <tr> <td style="vertical-align: top;">configure_window</td> <td style="vertical-align: top;">Fired when a window is moved or resized.</td> </tr> <tr> <td style="vertical-align: top;">destroy_window</td> <td style="vertical-align: top;">Fired when a window is closed.</td> </tr> <tr> <td style="vertical-align: top;">new_page</td> <td style="vertical-align: top;">Fired when a new page is switched to.</td> </tr> <tr> <td style="vertical-align: top;">new_desk</td> <td style="vertical-align: top;">Fired when a new desk is switched to.</td> </tr> <tr> <td style="vertical-align: top;">raise_window</td> <td style="vertical-align: top;">Fired when a window is raised (or changes layer).</td> </tr> <tr> <td style="vertical-align: top;">lower_window</td> <td style="vertical-align: top;">Fired when a window is lowered (or changed layer).</td> </tr> <tr> <td style="vertical-align: top;">focus_change</td> <td style="vertical-align: top;">Fired when a window loses/gains focus.</td> </tr> <tr> <td style="vertical-align: top;">enter_window</td> <td style="vertical-align: top;">Fired when a window has the pointer moved into it.</td> </tr> <tr> <td style="vertical-align: top;">leave_Window</td> <td style="vertical-align: top;">Fired when a window has pointer moved out of it.</td> </tr> <tr> <td style="vertical-align: top;">window_shade</td> <td style="vertical-align: top;">Fired when a window is shaded.</td> </tr> <tr> <td style="vertical-align: top;">window_unshade</td> <td style="vertical-align: top;">Fired when a window is unshaded.</td> </tr> <tr> <td style="vertical-align: top;">window_name</td> <td style="vertical-align: top;">Fired when the window name changes.</td> </tr> <tr> <td style="vertical-align: top;">visible_name</td> <td style="vertical-align: top;">Fired when the visible window name changes.</td> </tr> <tr> <td style="vertical-align: top;">res_class</td> <td style="vertical-align: top;">Fired when the class of the window is set.</td> </tr> <tr> <td style="vertical-align: top;">res_name</td> <td style="vertical-align: top;">Fired when the resource of the window is set.</td> </tr> <tr> <td style="vertical-align: top;">iconify</td> <td style="vertical-align: top;">Fired when a window is iconified.</td> </tr> <tr> <td style="vertical-align: top;">deiconify</td> <td style="vertical-align: top;">Fired when a window is deiconified.</td> </tr> <tr> <td style="vertical-align: top;">icon_name</td> <td style="vertical-align: top;">Fired when the icon name changes.</td> </tr> <tr> <td style="vertical-align: top;">visible_icon_name</td> <td style="vertical-align: top;">Fired when the icon’s visible name changes.</td> </tr> <tr> <td style="vertical-align: top;">icon_file</td> <td style="vertical-align: top;">Fired when the path to the icon changes.</td> </tr> <tr> <td style="vertical-align: top;">icon_location</td> <td style="vertical-align: top;">Fired when the icon location changes.</td> </tr> <tr> <td style="vertical-align: top;">restack</td> <td style="vertical-align: top;">Fired when the window stacking order changes.</td> </tr> <tr> <td style="vertical-align: top;">echo</td> <td style="vertical-align: top;">Fired when Fvwm receives an Echo command.</td> </tr>
</table>

<p>For example, to register an interest in <i>new_window</i> and <i>focus_change</i>, the following commands would be set via the socket:</p>
 <pre>set new_window
set focus_change</pre> <p>To remove interest in an event, use the <i>unset</i> command:</p>
 <pre>unset focus_change</pre> <h2>JSON FORMAT</h2>
<p>Each packet sent to a client is in plain JSON. The information contained in each packet varies depending on the event.</p>
<p>TODO: document each JSON structure.</p> <h2>EXAMPLE</h2>
<p>The following example shows how to monitor for <i>focus_change</i> events at the shell, printing the JSON returned:</p>
 <pre>  echo set focus_change | nc -U /tmp/fvwm_mfl.sock 2&gt;&amp;1 | jq --unbuffered</pre> <p>Outputs:</p>
 <pre>{ &quot;focus_change&quot;: { &quot;window&quot;: &quot;0x5400022&quot;, &quot;type&quot;: 0, &quot;hilight&quot;: {
&quot;text_colour&quot;: 16777215, &quot;bg_colour&quot;: 32767 } } }</pre> <h2>AUTHORS</h2>
<p>This module first appeared in 2020.</p>
