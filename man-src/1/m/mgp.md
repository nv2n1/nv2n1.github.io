---
title: "mgp(1)"
name: "mgp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgp/"
description: "mgp – MagicPoint -- an X11 based presentation tool"
---

<p><code>mgp</code> – MagicPoint -- an X11 based presentation tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mgp</code></td> <td>[<code>-dhlnoqvBCGORSV</code>] [<code>-b</code> <var>bgcolor</var>] [<code>-c</code> <var>vfcap</var>] [<code>-f</code> <var>vfont</var>] [<code>-g</code> <var>geometry</var>] [<code>-p</code> <var>page</var>] [<code>-t</code> <var>timeslot</var>] [<code>-w</code> <var>wdir</var>] [<code>-x</code> <var>engine</var>] [<code>-D</code> <var>htmldir</var>] [<code>-E</code> <var>htmlimage</var>] [<code>-F</code> <var>mode,effect,value</var>] [<code>-Q</code> <var>quality</var>] [<code>-T</code> <var>timestampfile</var>] [<code>-X</code> <var>gsdevice</var>] <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mgp</code> is an X11 based presentation tool. It is designed to make simple presentations easy while to make complicated presentations possible. Its presentation file (whose suffix is typically <code>.mgp</code>) is just text so that you can create presentation files quickly with your favorite editor (such as Emacs).</p>
<p>The <code>.mgp</code> file consists of text and control commands (such as pagebreak, centering, and/or inline image). Control commands are specified on the beginning of lines started with one <code>%</code> sign. You can include numerous kinds of image format files onto the presentation file.</p>
<p><code>mgp</code> uses Japanese/English fonts in various sizes. <code>mgp</code> uses X11 scalable fonts provided by X11 servers. <code>mgp</code> can also utilize the Japanese outline font library, &quot;VFlib&quot;, if configured to do so at compilation time.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-b</code> <var>bgcolor</var></dt> 
<dd>Set background color to <var>bgcolor</var>. (The default value is black)</dd> 
<dt><code>-c</code> <var>vfcap</var></dt> 
<dd>Specify a VFlib configuration file.</dd> 
<dt><code>-d</code> [<var>interval</var>]</dt> 
<dd>Demonstration mode. Browse all page automatically, spending <var>interval</var> secounds on each page and terminate. If <var>interval</var> is not specified, it will be set to 0.</dd> 
<dt><code>-f</code> <var>vfont</var></dt> 
<dd>Specify the font name to be used by VFlib. (The default value is minsl)</dd> 
<dt><code>-g</code> <var>geometry</var></dt> 
<dd>Set the size and location of the window. Please note that <code>-g</code> implies <code>-o.</code> <code>mgp</code> will not override the window manager if you specify the geometry.</dd> 
<dt><code>-h</code></dt> 
<dd>Display the usage and exit without performing a presentation.</dd> 
<dt><code>-l</code></dt> 
<dd>There are two kind of fonts available by VFlib; They are outline font and bitmap font. By specifying <code>-l</code>, you can disable the use of outline fonts.</dd> 
<dt><code>-n</code></dt> 
<dd><code>mgp</code> accepts any key inputs from invoked terminal as KEY OPERATION described below. <code>-n</code> disables this feature. (This option may be removed in the future release)</dd> 
<dt><code>-o</code></dt> 
<dd>Do not override window manager. (By default, <code>mgp</code> overrides window manager and occupies the whole display)</dd> 
<dt><code>-p</code> <var>page</var></dt> 
<dd>Start presentation from <var>page</var>, rather than the first page.</dd> 
<dt><code>-q</code></dt> 
<dd>Do not beep on errors.</dd> 
<dt><code>-t</code> <var>timeslot</var></dt> 
<dd>Specify the timeslot assigned to the presentation in minute. The timer is invoked when the second page is displayed and the remaining presentation time is indicated by the length of bar shown at the bottom of the display. The timebar is updated when some X11 event is raised, for instance some keypress. Timebar will be green if you have more than 50% of the timeslot, yellow while you have more than 30% of the timeslot, and red for the other cases. When the assigned timeslot is expired, exceeding time is also shown as a timebar growing from left to right. Current page is indicated by the position of a small vertical bar; the vertical bar is drawn at the leftend when the first page is displayed while the bar is drawn at the rightend when the last page is displayed.</dd> 
<dt><code>--title</code> <var>name</var></dt> 
<dd>Set the title of the window to <var>name</var>.</dd> 
<dt><code>-v</code></dt> 
<dd>Display the MagicPoint version and exit without performing a presentation.</dd> 
<dt><code>-w</code> <var>wdir</var></dt> 
<dd>specifies the working directory used for store embedded images if any. To generate an embedded MGP file, use mgpembed(1).</dd> 
<dt><code>-x</code> <var>engine</var></dt> 
<dd>Do not use rendering engine, specified by <var>engine</var>. <var>engine</var> can be <code>VFlib</code> or <code>FreeType</code>.</dd> 
<dt><code>-B</code></dt> 
<dd>Omit background image.</dd> 
<dt><code>-C</code></dt> 
<dd>Use private colormap.</dd> 
<dt><code>-D</code> <var>htmldir</var></dt> 
<dd>Generate html pages of the presentation into <var>htmldir</var>. You will need xwintoppm(1) (included in mgp kit), and <a href="/docs/linux/man/1-pnmscale/">pnmscale</a>(1), <a href="/docs/linux/man/1-cjpeg/">cjpeg</a>(1), and <a href="/docs/linux/man/1-djpeg/">djpeg</a>(1) (included in <code>netpbm</code> and Independent Jpeg Group <code>jpeg</code> package).</dd> 
<dt><code>-E</code> <var>htmlimage</var></dt> 
<dd>Specifies html image type. Now &quot;jpg&quot; and &quot;png&quot; are supported. default value is &quot;jpg&quot;. It works when -D option is set.</dd> 
<dt><code>-F</code> <var>mode,effect,value</var></dt> 
<dd>Specifies forward page cache options. <var>Mode</var>, <var>effect</var> and <var>value</var> are numbers. <var>Mode</var> specifies caching mode. <var>Mode</var> 0 means caching is executed after 2 seconds idle. <var>Mode</var> 1 means caching is executed immediately. <var>Effect</var> specifies 'special effect' for the forward page cache. Currently, two special effects are supported. <var>Effect</var> 1 means that the next page will come in from the left side. <var>Effect</var> 2 means that the current page will go out to the left side. <var>Effect</var> 0 means no special effect. <var>Value</var> specifies speed of special effect. <var>Value</var> 1 means the highest speed. A higher value for <var>value</var> decreases effect speed.</dd> 
<dt><code>-G</code></dt> 
<dd>Specifies to turn on page guide function. At the bottom of the screen, the titles of next page and previous page are displayed to assist the presentation. Page guide can be turned on and off by keyboard too.</dd> 
<dt><code>-O</code></dt> 
<dd>Obey to the window manager, but with less decoration around the window. The behavior of this option is affected by how the window manager is implemented; this option may have no effect on some of the window managers.</dd> 
<dt><code>-Q</code> <var>quality</var></dt> 
<dd>Set background image quality(0-100).</dd> 
<dt><code>-R</code></dt> 
<dd><code>mgp</code> will usually reload the presentation file if it gets updated, based on the file modification time taken by <a href="/docs/linux/man/2-stat/">stat</a>(2). <code>-R</code> disables this auto-reloading feature.</dd> 
<dt><code>-S</code></dt> 
<dd>Be secure. Skip directives that fork/exec the child process. It is suggested to use this option if you got some presentation file from others. This is enabled by default.</dd> 
<dt><code>-U</code></dt> 
<dd>Be unsecure. Enable directives that fork/exec the child process. Allow one to use non-ASCII filename.</dd> 
<dt><code>-T</code> <var>timestampfile</var></dt> 
<dd>If the option is specified, <code>mgp</code> will modify the content of <var>timestampfile</var> every time it updates the presentation window. This option is useful for external process to understand when <code>mgp</code> modifies the window.</dd> 
<dt><code>-V</code></dt> 
<dd>Be verbose. Generate debugging output to standard output.</dd> 
<dt><code>-X</code> <var>gsdevice</var></dt> 
<dd><code>mgp</code> sometimes invokes <a href="/docs/linux/man/1-ghostscript/">ghostscript</a>(1) to render postscript images. <code>-X</code> enables you to specify the device to be used by <a href="/docs/linux/man/1-ghostscript/">ghostscript</a>(1). If you specify <var>gsdevice</var> with a trailing '+', <a href="/docs/linux/man/1-pnmscale/">pnmscale</a>(1) and <a href="/docs/linux/man/1-pnmdepth/">pnmdepth</a>(1) will be invoked for anti-aliasing. The default <var>gsdevice</var> is &quot;pnmraw+&quot;.</dd>
</dl> <h2>KEY OPERATION</h2>
<p>The keyboard/mouse commands are:</p>
<dl> 
<dt>mouse button 1 (leftmost button)</dt> 
<dd>Go forward a page. Space key, downward cursor key, scroll down key, &quot;f&quot; key, &quot;j&quot; key, and &quot;n&quot; key have the same effect. If &lt;number&gt; is specified, go forward &lt;number&gt; pages.</dd> 
<dt>mouse button 3 (rightmost button)</dt> 
<dd>Go to the previous page. &quot;b&quot; key, &quot;k&quot; key, &quot;p&quot; key, backspace key, scroll up key and upward cursor key have the same effect. If &lt;number&gt; is specified, go back &lt;number&gt; pages.</dd> 
<dt>0 - 9 (number buttons)</dt> 
<dd>Set prefix number in decimal. i.e. &lt;number&gt; = &lt;number&gt; * 10 + &lt;keyN&gt; - &lt;key0&gt;. For example, by typing in &quot;10g&quot; you can jump to page 10.</dd> 
<dt>g</dt> 
<dd>Go to the &lt;number&gt; page. If number of 0 is specified, go to the last page.</dd> 
<dt>control key</dt> 
<dd>Display the page listing menu. See below for details.</dd> 
<dt>G</dt> 
<dd>Enable/disable page guide. See description for option <code>-G</code> for details.</dd> 
<dt>x</dt> 
<dd>Enable/disable rakugaki (jotting) mode. You can make an annotation (by mouse) on the presentation. Mouse button 2 (middle) has the same effect.</dd> 
<dt>X</dt> 
<dd>Change the pen color for rakugaki (jotting) mode.</dd> 
<dt>t</dt> 
<dd>Enable/disable the timebar if -t timeslot option is specified.</dd> 
<dt>c</dt> 
<dd>Enable/disable forward page cache.</dd> 
<dt>w</dt> 
<dd>Toggle full screen mode with EWMH. (You need a EWMH-aware window manager and need to run mgp with -o or -g option)</dd> 
<dt>control-L</dt> 
<dd>Repaint the current page. Use this if you messed up the page by jotting too much.</dd> 
<dt>control-R</dt> 
<dd>Reload the current presentation file. If the current page becomes unavailable, page pointer will be moved back to 1.</dd> 
<dt>escape key</dt> 
<dd>Quit the currently running <code>mgp</code>. &quot;q&quot; key also has the same effect.</dd>
</dl>
<p>During the presentation, you can see the page list at the bottom of the window when you press a Control Key. Choosing a page with the mouse and clicking it with the leftmost mouse button, you can go to corresponding page directly. Releasing the Control Key, the page list disappears and you can continue with the current page. This function is useful during the Q-and-A period after your presentation completes.</p> <h2>CONFIGURATION FILES</h2>
<p><code>mgp</code> will look at a file named ~/.mgprc in your home directory. The path to this file can be overridden with the environment variable MGPRC. The content of the file must be a limited set of magicpoint directives, one directive per line, without <code>%</code> sign. Lines start with <code>#</code>, or empty lines, will be silently ignored. See SYNTAX for eligible directives.</p>
<p><code>mgp</code> imports various image draw functions from xloadimage(1). This means that the location of image files can be specified by ~/.xloadimagerc file. If you specify the presentation file with its directory, that directory is searched first and then the path specified in the ~/.xloadimagerc is searched.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>MGPRC</dt> 
<dd>Full path of the configuration file. When unset, ~/.mgprc is used.</dd>
</dl> <h2>SECURITY ISSUES</h2>
<p>The presentation file can include directives to call the external process, just like shell process. Therefore, the presentation file should be treated just like shell script or perl script. This is STRONGLY recommended to review the content of the presentation file before invoking <code>mgp</code>, if you got the file from others. By adding the <code>-S</code> option to the command line argument, directives that call external processes will be skipped.</p> <h2>SEE ALSO</h2>
<p>mgp2ps(1), xloadimage(1), mgpembed(1)</p> <h2>AUTHOR CONTACT</h2>
<p>Yoshifumi Nishida &lt;nishida@csl.sony.co.jp&gt;</p> <h2>CONTRIBUTION</h2>
<p>Jun-ichiro Hagino &lt;itojun@itojun.org&gt;, Akira Kato &lt;kato@wide.ad.jp&gt;, Atsushi Onoe &lt;onoe@sm.sony.co.jp&gt;, Kazu Yamamoto &lt;Kazu@Mew.org&gt;, Youjiro Uo &lt;yuo@nui.org&gt;, and Masaki Minami &lt;Masaki@Minami.org&gt; extensively contributed improvements, bug fixes, and documents. Special thanks to Chaki Kusakari &lt;chaki@sfc.wide.ad.jp&gt;.</p> <h2>HISTORY</h2>
<p><code>mgp</code> was created shortly after the autumn camp of WIDE Project in 1997, which was originally called <code>tp</code> (TinyPoint).</p>
