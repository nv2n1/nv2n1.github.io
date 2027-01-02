---
title: "picom-trans(1)"
name: "picom-trans"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picom-trans/"
description: "picom-trans – an opacity setter tool"
---

<p>picom-trans – an opacity setter tool</p> <h2>SYNOPSIS</h2>
<pre><code>picom-trans [-w WINDOW_ID] [-n WINDOW_NAME] [-c] [-s] OPACITY</code></pre><h2>DESCRIPTION</h2>
<p><b>picom-trans</b> is a bash script that sets <i>_NET_WM_WINDOW_OPACITY</i> attribute of a window using standard X11 command-line utilities, including <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1) and <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1). It is similar to <b><a href="/docs/linux/man/1-transset/">transset</a></b>(1) or <b>transset-df</b>(1).</p> <h2>OPTIONS</h2>
<p><b>-w</b>, <b>--window</b>=<i>WINDOW_ID</i></p>
<p>Specify the window id of the target window.</p>
<p><b>-n</b>, <b>--name</b>=<i>WINDOW_NAME</i></p>
<p>Specify and try to match a window name.</p>
<p><b>-c</b>, <b>--current</b></p>
<p>Specify the currently active window as target. Only works if EWMH '_NET_ACTIVE_WINDOW' property exists on root window.</p>
<p><b>-s</b>, <b>--select</b></p>
<p>Select target window with mouse cursor. This is the default if no window has been specified.</p>
<p><b>-o</b>, <b>--opacity</b>=<i>OPACITY</i></p>
<p>Specify the new opacity value for the window. This value can be anywhere from 1-100. If it is prefixed with a plus or minus (+/-), this will increment or decrement from the target window’s current opacity instead.</p>
<p><b>-g</b>, <b>--get</b></p>
<p>Print the target window’s opacity instead of setting it.</p>
<p><b>-d</b>, <b>--delete</b></p>
<p>Delete opacity of the target window instead of setting it.</p>
<p><b>-t</b>, <b>--toggle</b></p>
<p>Toggle the target window’s opacity: Set opacity if not already set, and delete if already set.</p>
<p><b>-r</b>, <b>--reset</b></p>
<p>Reset opacity for all windows instead of setting it.</p> <h2>EXAMPLES</h2>
<p>•Set the opacity of the window with specific window ID to 75%:</p> <pre>picom-trans -w &quot;$WINDOWID&quot; 75</pre> 
<p>•Set the opacity of the window with the name &quot;urxvt&quot; to 75%:</p> <pre>picom-trans -n &quot;urxvt&quot; 75</pre> 
<p>•Set current window to opacity of 75%:</p> <pre>picom-trans -c 75</pre> 
<p>•Select target window and set opacity to 75%:</p> <pre>picom-trans -s 75</pre> 
<p>•Increment opacity of current active window by 5%:</p> <pre>picom-trans -c +5</pre> 
<p>•Decrement opacity of current active window by 5%:</p> <pre>picom-trans -c -- -5</pre> 
<p>•Delete current window’s opacity:</p> <pre>picom-trans -c --delete</pre> 
<p>•Toggle current window’s opacity between 90 and unset</p> <pre>picom-trans -c --toggle 90</pre> 
<p>•Reset all windows:</p> <pre>picom-trans --reset</pre> <h2>BUGS</h2>
<p>Please submit bug reports to <i></i> &lt;https://github.com/yshui/picom&gt;.</p> <h2>SEE ALSO</h2>
<p><b>picom</b>(1), <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1), <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Yuxuan Shui</p>
