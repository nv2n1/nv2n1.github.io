---

title: "irsim-analyzer(3)"
name: "irsim-analyzer"
section: "3"
letter: "i"
url: "/docs/linux/man/3-irsim-analyzer/"
description: "irsim-analyzer – A graphical interface to irsim"
---

<p>irsim-analyzer – A graphical interface to irsim</p> <h2>SYNOPSIS</h2>
<pre><code>analyzer node...</code></pre><h2>DESCRIPTION</h2>
<p>The analyzer provides a graphical interface to irsim; displaying the state of the nodes (or vectors) <i>node...</i></p>
<p>Every invocation of the <b>analyzer</b> command adds a new set of signals to the display list.</p>
<p>The view is split into 3 regions: a trace window, a text window, and a banner. The banner displays the name of the simulation (from the sim file), and the <i>pull-down</i> menu headers. The text window is a 1-line window used to request and display certain information.</p>
<p>The trace window displays the following information:</p>
<dl> 
<dt><b>left side: </b></dt> 
<dd>names of the signals (nodes/vectors) displayed.</dd> 
<dt><b>top side: </b></dt> 
<dd>On the left and right sides, the time corresponding to the left and right edges of the trace window. In the center, the time of the current <i>cursor</i> position.</dd> 
<dt><b>right side: </b></dt> 
<dd>Values of the signals under the cursor.  </dd>
</dl> <h2>MENU FUNCTIONS</h2>
<dl> 
<dt><b>zoom:</b></dt> 
<dd> <p><b>in </b> Zooms in by a factor of 2 (magnify).</p> <p><b>out </b> Zooms out by a factor of 2 (reduce).</p> </dd> 
<dt><b>base:</b></dt> 
<dd>Changes the numerical base used to display the value of the selected vector (see below how to select a trace) to one of the following: <p><b>bin </b> (base 2)</p> <p><b>oct </b> (base 8)</p> <p><b>hex </b> (base 16)</p> </dd>
</dl>
<p><b>window:1</b></p> 
<dl> 
<dt><b>delta T</b></dt> 
<dd>Allows one to determine the difference (in time) between any two edges. First click the mouse (any button) to the right of the first edge, then to the left of the second edge. The time of the two edges as well as their difference will be shown in the text window. As long as the button remains depressed, a line is shown between the two edges. Times are all shown in ns.</dd> 
<dt><b>move to </b></dt> 
<dd>Moves the left edge of the trace window to the specified time. The time is requested in the text window.</dd> 
<dt><b>set width </b></dt> 
<dd>Sets the number of ns. that will be displayed. The time is requested in the text window.</dd> 
<dt><b>name length </b></dt> 
<dd>Since the most important differentiating information in a long signal name is usually at the end, the analyzer will display the last 15 characters of a signal name. This option allows changing the maximum number of characters that will be displayed, which must be in the range [8-256].</dd> 
<dt><b>scroll </b></dt> 
<dd>Usually the analyzer displays simulation activity by scrolling the traces to the left, so the last changes are shown. The <i>scroll</i> feature enables/disables this scrolling, effectively freezing the traces. When scrolling is enabled, a check mark is shown on this menu entry.</dd>
</dl> <dl> 
<dt><b>print:</b></dt> 
<dd>These options control the generation of a PostScript file suitable for obtaining a hardcopy of the trace window.</dd>
</dl> <dl> 
<dt><b>file</b></dt> 
<dd>Requests the filename to hold the PostScript output. Hitting <i>&lt;return&gt;</i> will use the default name (shown in parens). Hitting <i>&lt;ctrl-C&gt;</i> will abort generation of the file. The following menu entries control the aspect of the PostScript file; a check mark in the corresponding menu entry implies that the feature will be included in the output.</dd> 
<dt><b>banner</b></dt> 
<dd>Generate a banner, showing the simulation name and current date.</dd> 
<dt><b>legend</b></dt> 
<dd>Generate (in a separate page) a description of the signals displayed: the <i>complete</i> names of nodes (since the first characters may be stripped), and for vectors the names of the nodes of which it is composed.</dd> 
<dt><b>times</b></dt> 
<dd>Generate a time ruler at the bottom of the traces.</dd> 
<dt><b>outline</b></dt> 
<dd>Draw an outline around the trace window.</dd>
</dl> <h2>MOUSE FUNCTIONS</h2>
<p>The analyzer provides various functions depending on where in the window a mouse button is depressed. All buttons have the same meaning, except inside the scrollbar. Pressing a mouse button in the following regions will provide:</p>
<dl> 
<dt><b>Signal names:</b></dt> 
<dd>The signal name where the button was depressed will be highlighted and will be moved to the position where the button is released, scrolling the other traces if necessary. If the button is released under the same signal on which it was pressed, that signal will become <i>selected.</i> The selected signal is always underlined, and some information regarding that signal is printed in the text window. <p>If the button is released outside the traces area (above or below) the signal will be removed from the display. It can only be added again by invoking the <b>analyzer</b> command.</p> </dd> 
<dt><b>Left Arrow:</b></dt> 
<dd>The traces are scrolled left by half a <i>page</i> (move back in time).</dd> 
<dt><b>Right Arrow:</b></dt> 
<dd>The traces are scrolled right by half a <i>page</i> (move forward in time).</dd> 
<dt><b>Double Left Arrow:</b></dt> 
<dd>Scrolls traces left by a full <i>page.</i></dd> 
<dt><b>Double Right Arrow:</b></dt> 
<dd>Scrolls traces right by a full <i>page.</i></dd> 
<dt><b>Scrollbar:</b></dt> 
<dd>The <b>left button</b> allows one to <i>stretch</i> the left side of the window, thereby zooming in/out by an arbitrary amount. The right side of the window remains the same. <p>The <b>right button</b> allows one to <i>stretch</i> the right side of the window, thereby zooming in/out by an arbitrary amount. The left side of the window remains the same.</p> <p>The <b>middle button</b> moves the whole view back and forth in time. The magnification factor remains the same.</p> </dd> 
<dt><b>Traces</b></dt> 
<dd> <p>The <i>cursor</i> is moved to the time-step where the mouse is clicked. Some lack of accuracy in selecting the time may become apparent due to screen resolution round off.</p> <p>Holding down the <i>shift</i> key simultaneously with the mouse button will <b>not</b> move the <i>cursor,</i> but rather show the value of the signal at the time-step where the mouse is clicked. The value is printed in the text window using the following format:</p> </dd>
</dl>
<p>		<i>name </i><b>@ </b><i> time:</i><b>value=</b><i>value</i><b>,input=</b><i>status</i><b></b></p>
<dl> 
 
<dd>The <i>value</i> is always shown in binary, regardless of the base selected for that signal. The <i>status</i> is a string showing which nodes where inputs at that time. Nodes that were inputs have an <b>i</b> in their respective position, otherwise an <b>-.</b></dd>
</dl>
<dl> 
<dt><b>Cursor Values:</b></dt> 
<dd>The selected signal value is highlighted and, when the button is released, the value of the signal is <i>expanded</i> in the text window. This is useful for displaying each of the bits that make up a vector. The information printed has the following format: <p><i>name</i><b>:value=</b><i>value</i><b> input=</b><i>status</i><b></b></p> <p>where <i>value</i> and <i>status</i> have the same meaning as above.</p> </dd> 
<dt><b>Banner:</b></dt> 
<dd>Clicking on the banner brings the window to the foreground.</dd> 
<dt><b>Box on Banner:</b></dt> 
<dd>Clicking in the <i>little</i> box on the left side of the banner iconizes the analyzer window. To de-iconize the window, simply click any button within the icon.</dd> 
<dt><b>Banner Menus:</b></dt> 
<dd>Pressing a mouse button in one of the banner menus (on the right side) will pull down the corresponding menu.   </dd>
</dl> <h2>X DEFAULTS</h2>
<p>The analyzer application uses the appropriate resource specification at startup time to customize the appearance of its window. The format for a resource specification in the .Xdefaults file is:</p>
<dl> 
 
<dd>[name.]resource: value</dd>
</dl>
<p>For the analyzer, the available names are <b>irsim</b> and <b>analyzer.</b> The available resources are:</p>

<dl> 
<dt><b>background</b></dt> 
<dd>Specifies the traces window background color. The default is black.</dd> 
<dt><b>foreground</b></dt> 
<dd>Specifies the text color, or the background of everything else besides the traces window. The default is white.</dd> 
<dt><b>geometry</b></dt> 
<dd>Specifies the default geometry (window size and screen location) of the graphic window. The default Xgeometry is &quot;=1000x300+0+0&quot;.</dd> 
<dt><b>reverseVideo</b></dt> 
<dd>Specifies whether the foreground and background colors are to be reversed (on monochrome displays only). The default is off.</dd> 
<dt><b>font</b></dt> 
<dd>Specifies the fixed-width font displayed. The default is 6x13.</dd> 
<dt><b>borderWidth</b></dt> 
<dd>Specifies the width of the border (in pixels). The default is 2.</dd> 
<dt><b>borderColor</b></dt> 
<dd>Specifies the border color when the window is selected. The default is black.</dd> 
<dt><b>highlight</b></dt> 
<dd>Specifies the color used for highlighting. The default is red (color displays only).</dd> 
<dt><b>traceColor</b></dt> 
<dd>Specifies the color in which the traces are drawn. The default is white.</dd> 
<dt><b>bannerBg</b></dt> 
<dd>Specifies the background color for the banner. The default is white.</dd> 
<dt><b>bannerFg</b></dt> 
<dd>Specifies the foreground (text) color for the banner. The default is black.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-irsim/">irsim</a>(1)</p>
