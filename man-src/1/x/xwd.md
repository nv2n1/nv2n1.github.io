---

title: "xwd(1)"
name: "xwd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xwd/"
description: "xwd – dump an image of an X window"
---

<p>xwd – dump an image of an X window</p> <h2>SYNOPSIS</h2>
<pre><code>xwd [-debug] [-help] [-nobdrs] [-out file] [-xy] [-frame] [-add value] [-root | -id wdid | -name wdname ] [-icmap] [-screen] [-silent] [-display host:dpy] [-version]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xwd</i> is an X Window System window dumping utility. <i>Xwd</i> allows X users to store window images in a specially formatted dump file. This file can then be read by various other X utilities for redisplay, printing, editing, formatting, archiving, image processing, etc. The target window is selected by clicking the pointer in the desired window. The keyboard bell is rung once at the beginning of the dump and twice when the dump is completed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-debug</b></dt> 
<dd>Enable debug mode.</dd> 
<dt><b>-d, -display <i>host:dpy</i></b></dt> 
<dd>This argument allows you to specify the server to connect to; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-help</b></dt> 
<dd>Print out the `Usage:' command syntax summary.</dd> 
<dt><b>-nobdrs</b></dt> 
<dd>This argument specifies that the window dump should not include the pixels that compose the X window border. This is useful in situations where you may wish to include the window contents in a document as an illustration.</dd> 
<dt><b>-out <i>file</i></b></dt> 
<dd>This argument allows the user to explicitly specify the output file on the command line. The default is to output to standard out.</dd> 
<dt><b>-xy</b></dt> 
<dd>This option applies to color displays only. It selects `XY' format dumping instead of the default `Z' format.</dd> 
<dt><b>-add <i>value</i></b></dt> 
<dd>This option specifies a signed value to be added to every pixel.</dd> 
<dt><b>-frame</b></dt> 
<dd>This option indicates that the window manager frame should be included when manually selecting a window.</dd> 
<dt><b>-root</b></dt> 
<dd>This option indicates that the root window should be selected for the window dump, without requiring the user to select a window with the pointer.</dd> 
<dt><b>-id <i>wdid</i></b></dt> 
<dd>This option indicates that the window with the specified resource id should be selected for the window dump, without requiring the user to select a window with the pointer.</dd> 
<dt><b>-name <i>wdname</i></b></dt> 
<dd>This option indicates that the window with the specified WM_NAME property should be selected for the window dump, without requiring the user to select a window with the pointer.</dd> 
<dt><b>-icmap</b></dt> 
<dd>Normally the colormap of the chosen window is used to obtain RGB values. This option forces the first installed colormap of the screen to be used instead.</dd> 
<dt><b>-screen</b></dt> 
<dd>This option indicates that the GetImage request used to obtain the image should be done on the root window, rather than directly on the specified window. In this way, you can obtain pieces of other windows that overlap the specified window, and more importantly, you can capture menus or other popups that are independent windows but appear over the specified window.</dd> 
<dt><b>-silent</b></dt> 
<dd>Operate silently, i.e. don't ring any bells before and after dumping the window.</dd> 
<dt><b>-version</b></dt> 
<dd>This option indicates that <i>xwd</i> should print its version information and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>To get default host and display number.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>XWDFile.h</b></dt> 
<dd>X Window Dump File format definition file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xwud/">xwud</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7)</p> <h2>AUTHORS</h2>
<p>Tony Della Fera, Digital Equipment Corp., MIT Project Athena <br/> William F. Wyatt, Smithsonian Astrophysical Observatory</p>
