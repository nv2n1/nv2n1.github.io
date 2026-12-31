---

title: "compton-trans(1)"
name: "compton-trans"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compton-trans/"
description: "compton-trans – an opacity setter tool"
---

<p>compton-trans – an opacity setter tool</p> <h2>SYNOPSIS</h2>
<pre><code>compton-trans [-w WINDOW_ID] [-n WINDOW_NAME] [-c] [-s] OPACITY</code></pre><h2>DESCRIPTION</h2>
<p><b>compton-trans</b> is a bash script that sets <i>_NET_WM_WINDOW_OPACITY</i> attribute of a window using standard X11 command-line utilities, including <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1) and <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1). It is similar to <b><a href="/docs/linux/man/1-transset/">transset</a></b>(1) or <b>transset-df</b>(1).</p> <h2>OPTIONS</h2>
<p><b>-w</b> <i>WINDOW_ID</i></p>
<p>Specify the window id of the target window.</p>
<p><b>-n</b> <i>WINDOW_NAME</i></p>
<p>Specify and try to match a window name.</p>
<p><b>-c</b></p>
<p>Specify the currently active window as target. Only works if EWMH <i>_NET_ACTIVE_WINDOW</i> property exists on root window.</p>
<p><b>-s</b></p>
<p>Select target window with mouse cursor. This is the default if no window has been specified.</p>
<p><b>-o</b> <i>OPACITY</i></p>
<p>Specify the new opacity value for the window. This value can be anywhere from 1-100. If it is prefixed with a plus or minus (+/-), this will increment or decrement from the target window’s current opacity instead.</p> <h2>EXAMPLES</h2>
<p>•Set the opacity of the window with specific window ID to 75%:</p> <pre>compton-trans -w &quot;$WINDOWID&quot; 75</pre> 
<p>•Set the opacity of the window with the name &quot;urxvt&quot; to 75%:</p> <pre>compton-trans -n &quot;urxvt&quot; 75</pre> 
<p>•Set current window to opacity of 75%:</p> <pre>compton-trans -c 75</pre> 
<p>•Select target window and set opacity to 75%:</p> <pre>compton-trans -s 75</pre> 
<p>•Increment opacity of current active window by 5%:</p> <pre>compton-trans -c +5</pre> 
<p>•Decrement opacity of current active window by 5%:</p> <pre>compton-trans -c -- -5</pre> <h2>BUGS</h2>
<p>Please report any bugs you find to https://github.com/chjj/compton .</p> <h2>AUTHORS</h2>
<p>Christopher Jeffrey (https://github.com/chjj).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-compton/">compton</a></b>(1), <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1), <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1)</p>
