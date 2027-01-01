---
title: "common(3)"
name: "common"
section: "3"
letter: "c"
url: "/docs/linux/man/3-common/"
description: "common – common functions used in other examples libAfterImage/tutorials/common.h"
---

<p><b>common</b> - common functions used in other examples libAfterImage/tutorials/common.h</p> <h2>SYNOPSIS</h2>
<pre><code>Generic Xlib related functionality, common for all the tutorials.</code></pre><h2>SEE ALSO</h2><p>libAfterImage, ASView, ASScale, ASTile, ASMerge, ASGrad, ASFlip, ASText <br/> libAfterImage/tutorials/_XA_WM_DELETE_WINDOW</p>  <h2>SYNOPSIS</h2><p>_XA_WM_DELETE_WINDOW - stores value of X Atom &quot;WM_DELETE_WINDOW&quot;. <br/>
</p>
 <h2>DESCRIPTION</h2><p>In X all client's top level windows are managed by window manager. That includes moving, resizing, decorating, focusing and closing of windows. Interactions between window manager and client window are governed by ICCCM specification. All the parts of this specification are completely optional, but it is recommended that the following minimum set of hints be supplied for any client window: Window's title(WM_NAME), iconified window title(WM_ICON_NAME), class hint (WM_CLASS) and supported protocols (WM_PROTOCOLS). It is recommended also that WM_DELETE_WINDOW protocol be supported, as otherwise there are no way to safely close client window, but to kill it. All of the above mentioned hints are identified by atoms that have standard preset values, except for WM_DELETE_WINDOW. As the result we need to obtain WM_DELETE_WINDOW atoms ID explicitly. We use _XA_WM_DELETE_WINDOW to store the ID of that atom, so it is accessible anywhere from our application. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> Atom _XA_WM_DELETE_WINDOW = None; <br/>
</p>
<p> <br/> libAfterImage/tutorials/create_top_level_window()</p>  <h2>SYNOPSIS</h2><p>Window create_top_level_window( ASVisual *asv, Window root, <br/> int x, int y, <br/> unsigned int width, <br/> unsigned int height, <br/> unsigned int border_width, <br/> unsigned long attr_mask, <br/> XSetWindowAttributes *attr, <br/> char *app_class ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid preinitialized ASVisual structure.</dd> 
<dt>root</dt> 
<dd>- root window of the screen on which to create window.</dd> 
<dt>x,</dt> 
<dd>y - desired position of the window</dd> 
<dt>width,</dt> 
<dd>height - desired window size.</dd> 
<dt>border_width</dt> 
<dd>- desired initial border width of the window (may not have any effect due to Window Manager intervention.</dd> 
<dt>attr_mask</dt> 
<dd>- mask of the attributes that has to be set on the window</dd> 
<dt>attr</dt> 
<dd>- values of the attributes to be set.</dd> 
<dt>app_class</dt> 
<dd>- title of the application to be used as its window Title and resources class.  </dd>
</dl> <h2>RETURN VALUE</h2><p>ID of the created window. <br/>
</p>
 <h2>DESCRIPTION</h2><p>create_top_level_window() is autyomating process of creating top level application window. It creates window for specified ASVisual, and then sets up basic ICCCM hints for that window, such as WM_NAME, WM_ICON_NAME, WM_CLASS and WM_PROTOCOLS. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> Window create_top_level_window( ASVisual *asv, Window root, int x, int y, <br/> unsigned int width, unsigned int height, <br/> unsigned int border_width, <br/> unsigned long attr_mask, <br/> XSetWindowAttributes *attr, <br/> const char *app_class, const char *app_name ) { <br/> Window w = None; #ifndef X_DISPLAY_MISSING <br/> char *tmp ; <br/> XTextProperty name; <br/> XClassHint class1;</p>
<p> <br/> w = create_visual_window(asv, root, x, y, width, height, border_width, <br/> InputOutput, attr_mask, attr );</p>
<p> <br/> tmp = (app_name==NULL)?(char*)get_application_name():(char*)app_name; <br/> XStringListToTextProperty (&amp;tmp, 1, &amp;name);</p>
<p> <br/> class1.res_name = tmp; /* for future use */ <br/> class1.res_class = (char*)app_class; <br/> XSetWMProtocols (asv-&gt;dpy, w, &amp;_XA_WM_DELETE_WINDOW, 1); <br/> XSetWMProperties (asv-&gt;dpy, w, &amp;name, &amp;name, NULL, 0, NULL, NULL, &amp;class1); <br/> /* final cleanup */ <br/> XFree ((char *) name.value);</p>
<p>#endif /* X_DISPLAY_MISSING */ <br/> return w; } <br/>
</p>
<p> <br/> libAfterImage/tutorials/set_window_background_and_free()</p>  <h2>SYNOPSIS</h2><p>Pixmap set_window_background_and_free( Window w, Pixmap p ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>w</dt> 
<dd>- ID of the window background of which we need to set.</dd> 
<dt>p</dt> 
<dd>- Pixmap to set background to.  </dd>
</dl> <h2>RETURN VALUE</h2><p>None on success. Pixmap ID of original Pixmap on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>set_window_background_and_free() will set window's background to specified Pixmap, Then refresh window contents so that background is drawn by the server, flush all the requests to force it to be sent to server to be processed as fast as possible. <br/>
</p>
 <h2>NOTES</h2><p>After Window's background has been set to Pixmap - X server makes hidden copy of this Pixmap for later window refreshing. As the result original Pixmap is no longer needed and can be freed to conserve resources. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> Pixmap set_window_background_and_free( Window w, Pixmap p ) { #ifndef X_DISPLAY_MISSING <br/> if( p != None &amp;&amp; w != None ) <br/> { <br/> Display *dpy = get_default_asvisual()-&gt;dpy;</p>
<p> <br/> if (dpy) <br/> { <br/> XSetWindowBackgroundPixmap( dpy, w, p ); <br/> XClearWindow( dpy, w ); <br/> XFlush( dpy ); <br/> XFreePixmap( dpy, p ); <br/> p = None ; <br/> } <br/> } #endif /* X_DISPLAY_MISSING */ <br/> return p ; } <br/>
</p>
<p> <br/> libAfterImage/tutorials/wait_closedown()</p>  <h2>SYNOPSIS</h2><p>void wait_closedown( Window w ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>w</dt> 
<dd>- ID of the window from which to wait for events.  </dd>
</dl> <h2>DESCRIPTION</h2><p>User action requesting window to be closed is generally received first by Window Manager. Window Manager is then handles it down to the window by sending it ClientMessage event with first 32 bit word of data set to the value of WM_DELETE_WINDOW Atom. Accordingly, all client has to do is wait for such event from X server and, when received, it should destroy its window and generally exit. <br/>
</p>
 <h2>NOTES</h2><p>It is recommended that XFlush() is issued right after XDestroyWindow() as Window Manager itself may attempt to do something with the window until it receives DestroyNotify event. <br/>
</p>
 <h2>SEE ALSO</h2><p>ICCCM, Window <br/>
</p>
 <h2>SOURCE</h2><p> <br/> void wait_closedown( Window w ) { #ifndef X_DISPLAY_MISSING <br/> Display *dpy = get_default_asvisual()-&gt;dpy;</p>
<p> <br/> if(dpy) <br/> { <br/> if (w) <br/> { <br/> XSelectInput (dpy, w, ( StructureNotifyMask | <br/> ButtonPressMask| <br/> ButtonReleaseMask));</p>
<p> <br/> while(w != None) <br/> { <br/> XEvent event ;</p>
<p> <br/> XNextEvent (dpy, &amp;event); <br/> switch(event.type) <br/> { <br/> case ClientMessage: <br/> if ((event.xclient.format != 32) || <br/> (event.xclient.data.l[0] != _XA_WM_DELETE_WINDOW)) <br/> break ; <br/> case ButtonPress: <br/> XDestroyWindow( dpy, w ); <br/> XFlush( dpy ); <br/> w = None ; <br/> break ; <br/> } <br/> } <br/> } <br/> XCloseDisplay (dpy); <br/> } #endif } <br/>
</p>
