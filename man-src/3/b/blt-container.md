---
title: "blt::container(3)"
name: "blt-container"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-container/"
description: "container – Widget to contain a foreign window."
---

<p>container – Widget to contain a foreign window.</p>
 <h2>SYNOPSIS</h2>
<pre><code>container pathName ?options?</code></pre><h2>DESCRIPTION</h2>
<p>The <b>container</b> widget lets you swallow another X11/Win32 toplevel or embed an X11 window from a foreign application into your Tk application. The foreign window is reparented inside of the widget. You can then place and arrange the container just as you would any Tk widget.</p> <h2>INTRODUCTION</h2>
<p>Notebooks are a popular graphical paradigm. They allow you to organize many windows in a single widget. For example, you might have an application the displays several X-Y graphs at the same time. Typically, you can't pack the graphs into the same <b>frame</b> because they are too large. The other alternative is to pack the graphs into several <b>toplevel</b> widgets, allowing them to overlap on the screen. The problem is that all the different toplevel windows clutter the screen and are difficult to manage.</p>
<p>The <b>container</b> widget lets organize your application by displaying each graph as a page in a folder of a notebook. Only one page is visible at a time. When you click on a tab, the folder (graph) corresponding to the tab is displayed in the <b>container</b> widget. The container also lets you temporarily tear pages out of the notebook into a separate toplevel widget, and put them back in the container later. For example, you could compare two graphs side-by-side by tearing them out, and then replace them when you are finished.</p>
<p>A container may contain an unlimited number of folders. If there are too many tabs to view, you can arrange them as multiple tiers or scroll the tabs. The container uses the conventional Tk scrollbar syntax, so you can attach a scrollbar too.</p> <h2>EXAMPLE</h2>
<p>You create a container widget with the <b>container</b> command.</p> <pre>
# Create a new container
container .c</pre> <p>A new Tcl command <b>.c</b> is also created. This command can be used to query and modify the container. For example, to change the default borderwidth, you use the new command and the container's <b>configure</b> operation.</p> <pre>
# Change the default font.
.c configure -borderwidth 2</pre> <p>You can then add folders using the <b>insert</b> operation.</p> <pre>
# Create a new folder &quot;f1&quot;
.c coinsert 0 &quot;f1&quot;</pre> <p>This inserts the new tab named &quot;f1&quot; into the container. The index <b>0</b> indicates location to insert the new tab. You can also use the index <b>end</b> to append a tab to the end of the container. By default, the text of the tab is the name of the tab. You can change this by configuring the <b>-text</b> option.</p> <pre>
# Change the label of &quot;f1&quot;
.ts tab configure &quot;f1&quot; -label &quot;Tab #1&quot; </pre> <p>The <b>insert</b> operation lets you add one or more folders at a time.</p> <pre>
.ts insert end &quot;f2&quot; -label &quot;Tab #2&quot; &quot;f3&quot; &quot;f4&quot; </pre> <p>The tab on each folder contains a label. A label may display both an image and a text string. You can reconfigure the tab's attributes (foreground/background colors, font, rotation, etc) using the <b>tab</b> <b>configure</b> operation.</p> <pre>
# Add an image to the label of &quot;f1&quot;
set image [image create photo -file stopsign.gif]
.ts tab configure &quot;f1&quot; -image $image
.ts tab configure &quot;f2&quot; -rotate 90</pre> <p>Each folder may contain an embedded widget to represent its contents. The widget to be embedded must be a child of the container widget. Using the <b>-window</b> option, you specify the name of widget to be embedded. But don't pack the widget, the container takes care of placing and arranging the widget for you.</p> <pre>
graph .ts.graph
.ts tab configure &quot;f1&quot; -window &quot;.ts.graph&quot; \
    -fill both -padx 0.25i -pady 0.25i</pre> <p>The size of the folder is determined the sizes of the Tk widgets embedded inside each folder. The folder will be as wide as the widest widget in any folder. The tallest determines the height. You can use the tab's <b>-pagewidth</b> and <b>-pageheight</b> options override this.</p>
<p>Other options control how the widget appears in the folder. The <b>-fill</b> option says that you wish to have the widget stretch to fill the available space in the folder.</p> <pre>
.ts tab configure &quot;f1&quot; -fill both -padx 0.25i -pady 0.25i</pre> 
<p>Now when you click the left mouse button on &quot;f1&quot;, the graph will be displayed in the folder. It will be automatically hidden when another folder is selected. If you click on the right mouse button, the embedded widget will be moved into a toplevel widget of its own. Clicking again on the right mouse button puts it back into the folder.</p>
<p>If you want to share a page between two different folders, the <b>-command</b> option lets you specify a Tcl command to be invoked whenever the folder is selected. You can reset the <b>-window</b> option for the tab whenever it's clicked.</p> <pre>
.ts tab configure &quot;f2&quot; -command { 
    .ts tab configure &quot;f2&quot; -window &quot;.ts.graph&quot;
}
.ts tab configure &quot;f1&quot; -command { 
    .ts tab configure &quot;f1&quot; -window &quot;.ts.graph&quot;
}</pre> <p>If you have many folders, you may wish to stack tabs in multiple tiers. The container's <b>-tiers</b> option requests a maximum number of tiers. The default is one tier.</p> <pre>
.ts configure -tiers 2</pre> <p>If the tabs can fit in less tiers, the widget will use that many. Whenever there are more tabs than can be displayed in the maximum number of tiers, the container will automatically let you scroll the tabs. You can even attach a scrollbar to the container.</p> <pre>
.ts configure -scrollcommand { .sbar set }  -scrollincrement 20
.sbar configure -orient horizontal -command { .ts view }</pre> <p>By default tabs are along the top of the container from left to right. But tabs can be placed on any side of the container using the <b>-side</b> option.</p> <pre>
# Arrange tabs along the right side of the container. 
.ts configure -side right -rotate 270</pre>  <h2>SYNTAX</h2>
<p>The <b>container</b> command creates a new window using the <i>pathName</i> argument and makes it into a container widget.</p> <pre>
<b>container </b><i>pathName </i>?<i>option value</i>?...</pre> <p>Additional options may be specified on the command line or in the option database to configure aspects of the container such as its colors, font, text, and relief. The <b>container</b> command returns its <i>pathName</i> argument. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist.</p>
<p>When first created, a new container contains no tabs. Tabs are added or deleted using widget operations described below. It is not necessary for all the tabs to be displayed in the container window at once; commands described below may be used to change the view in the window. Containers allow scrolling of tabs using the <b>-scrollcommand</b> option. They also support scanning (see the <b>scan</b> operation). Tabs may be arranged along any side of the container window using the <b>-side</b> option.</p>
<p>The size of the container window is determined the number of tiers of tabs and the sizes of the Tk widgets embedded inside each folder. The widest widget determines the width of the folder. The tallest determines the height. If no folders contain an embedded widget, the size is determined solely by the size of the tabs.</p>
<p>You can override either dimension with the container's <b>-width</b> and <b>-height</b> options.</p> <h2>CONTAINER OPERATIONS</h2>
<p>All <b>container</b> operations are invoked by specifying the widget's pathname, the operation, and any arguments that pertain to that operation. The general form is:</p>
 <pre>
	<i>pathName operation </i>?<i>arg arg ...</i>?</pre> 
<p><i>Operation</i> and the <i>arg</i>s determine the exact behavior of the command. The following operations are available for container widgets:</p>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described below:</dd>
</dl> <dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the border color of the container.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the outside edge of the widget. The <b>-relief</b> option determines how the border is to be drawn. The default is <b>2</b>.</dd> 
<dt><b>-command </b><i>pattern</i></dt> 
<dd>Specifies to search for a window whose <b>WM_COMMAND</b> property matches the given pattern (X11 only). If no windows, or more than one window, matches the pattern, an error is generated. If <i>pattern</i> is the empty string, then no command search is performed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-cursor </b><i>cursor</i></dt> 
<dd>Specifies the widget's cursor. The default cursor is <b>&quot;&quot;</b>.</dd> 
<dt><b>-height </b><i>pixels</i></dt> 
<dd>Specifies the requested height of widget. If <i>pixels</i> is 0, then the height is height the embedded window plus the specified borderwidth. The default is <b>0</b>.</dd> 
<dt><b>-highlightbackground </b><i>color</i></dt> 
<dd>Sets the color to display in the traversal highlight region when the container does not have the input focus.</dd> 
<dt><b>-highlightcolor </b><i>color</i></dt> 
<dd>Sets the color to use for the traversal highlight rectangle that is drawn around the widget when it has the input focus. The default is <b>black</b>.</dd> 
<dt><b>-highlightthickness </b><i>pixels</i></dt> 
<dd>Sets the width of the highlight rectangle to draw around the outside of the widget when it has the input focus. <i>Pixels</i> is a non-negative value and may have any of the forms acceptable to <b>Tk_GetPixels</b>. If the value is zero, no focus highlight is drawn around the widget. The default is <b>2</b>.</dd> 
<dt><b>-name </b><i>pattern</i></dt> 
<dd>Specifies to search for a window whose <b>WM_NAME</b> property matches the given pattern (X11 only). If no windows, or more than one window, matches the pattern, an error is generated. If <i>pattern</i> is the empty string, then no name search is performed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-relief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect for the container widget. <i>Relief</i> specifies how the container should appear relative to widget that it is packed into; for example, <b>raised</b> means the container should appear to protrude. The default is <b>sunken</b>.</dd> 
<dt><b>-takefocus</b> <i>focus</i></dt> 
<dd>Provides information used when moving the focus from window to window via keyboard traversal (e.g., Tab and Shift-Tab). If <i>focus</i> is <b>0</b>, this means that this window should be skipped entirely during keyboard traversal. <b>1</b> means that the this window should always receive the input focus. An empty value means that the traversal scripts decide whether to focus on the window. The default is <b>1</b>.</dd> 
<dt><b>-width </b><i>pixels</i></dt> 
<dd>Specifies the requested width of the widget. If <i>pixels</i> is 0, then the width is the width the embedded window and the specified borderwidth. The default is <b>0</b>.</dd> 
<dt><b>-window </b><i>id</i></dt> 
<dd>Specifies the foreign embedded using its path or X window id.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>find </b><b>-command</b>|<b>-name</b> <i>pattern</i></dt> 
<dd>Searches for all windows that match the given pattern. If the <b>-command</b> switch is given, all windows whose WWM_COMMAND property match <i>pattern</i> are returned in a list (X11 only). If the <b>-name</b> switch is given, all windows whose WWM_NAME property match <i>pattern</i> are returned in a list. The list returned will contains pairs of the window id and the matching property.</dd>
</dl> <h2>KEYWORDS</h2>
<p>container, widget</p>
