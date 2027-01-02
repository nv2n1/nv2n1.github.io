---
title: "tickit_debug(7)"
name: "tickit_debug"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_debug/"
description: "Tickit_Debug – debug logging support for libtickit"
---

<p>Tickit_Debug – debug logging support for <i>libtickit</i></p> <h2>SYNOPSIS</h2>
<pre><code>$ TICKIT_DEBUG_FLAGS=W TICKIT_DEBUG_FILE=tickit.log a-tickit-program</code></pre><h2>DESCRIPTION</h2>
<p>The <i>libtickit</i> library contains a debug logging system that other parts of the library use to report on interesting events and behaviours, that may help developers to observe internal details and assist in the development and debugging of applications that use the library.</p>
<p>Debug messages themselves each have a flag name, which is a short string identifying the library component or event that caused that message. A given set of these flags can be enabled during a debugging session, causing only those messages to be printed. Messages pertaining to flags that are not enabled will not be printed.</p> <h2>FLAGS</h2>
<p>Each flag name starts with an upper-case letter indicating the library component it relates to, then lower-case letters to indicate the particular kind of event or message within that component.</p> <h3>B</h3>
<p>These messages relate to <b>TickitRenderBuffer</b> (tickit_renderbuffer(7)).</p>
<dl> 
<dt>Bd<b></b></dt> 
<dd>Drawing operations such as <b>tickit_renderbuffer_text</b>(3).</dd> 
<dt>Bf<b></b></dt> 
<dd>Flushing</dd> 
<dt>Bs<b></b></dt> 
<dd>Stack state save and restore.</dd> 
<dt>Bt<b></b></dt> 

</dl> <h3>I</h3>
<p>These messages relate to input-system events.</p>
<dl> 
<dt>Ik<b></b></dt> 
<dd>Keyboard keypresses.</dd> 
<dt>Im<b></b></dt> 
<dd>Mouse movement and button or wheel events.</dd> 
<dt>Ir<b></b></dt> 
<dd>Terminal resize. Transformations (translation, clipping and masking).</dd>
</dl> <h3>W</h3>
<p>These messages relate to windows.</p>
<dl> 
<dt>W*<b></b></dt> 
<dd>Window destroyed.</dd> 
<dt>Wd<b></b></dt> 
<dd>Damage to root window.</dd> 
<dt>Wx<b></b></dt> 
<dd>Window is exposed.</dd> 
<dt>Wh<b></b></dt> 
<dd>Window hierarchy changed.</dd> 
<dt>Ws<b></b></dt> 
<dd>Window scrolls.</dd> 
<dt>Wsr<b></b></dt> 
<dd>Window propagates a scrollrect to its underlying terminal.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The debugging support is controlled by the following environment variables, which should be set before the application starts, or early during its initialisation before it has invoked any <i>libtickit</i> functions.</p>
<dl> 
<dt>TICKIT_DEBUG_FLAGS<i></i></dt> 
<dd>A comma-separated list of the flags or flag categories to enable for printing. Entire categories of flags can be enabled by list just the initial capital letter of its name. All the flags can be enabled at once by setting the name *<i>.</i></dd> 
<dt>TICKIT_DEBUG_FILE<i></i></dt> 
<dd>Gives the name of a file to open in append mode to write logging lines to.</dd> 
<dt>TICKIT_DEBUG_FD<i></i></dt> 
<dd>Gives a file descriptor number to write logging lines to.</dd>
</dl>
<p>One technique that may be useful to observe logging in real-time while the application runs is to arrange for the application to run in a new terminal but have it log debugging output to an existing one. This may be achieved using</p>

<pre>$ TICKIT_DEBUG_FD=3 TICKIT_DEBUG_FLAGS=... $TERM my-tickit-app 3&gt;&amp;2
</pre>
<p>This requests that <i>libtickit</i> log to file descriptor 3, which has been created by <a href="/docs/linux/man/2-dup/">dup</a>(2)ing the original shell's standard output. Debug logging will therefore be printed to the existing terminal where this command was executed, while the application itself draws its output to the newly-created one.</p> <h2>FUNCTIONS</h2>
<p>The debug system is initialised by calling <b>tickit_debug_init</b>(3). Messages can be logged using <b>tickit_debug_logf</b>(3) and <b>tickit_debug_vlogf</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7), <b>tickit_term</b>(7), <b>tickit_renderbuffer</b>(7), <b>tickit_window</b>(7)</p>
