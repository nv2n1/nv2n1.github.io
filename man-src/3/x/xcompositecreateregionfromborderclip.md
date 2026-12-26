---
title: "xcompositecreateregionfromborderclip(3)"
name: "xcompositecreateregionfromborderclip"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcompositecreateregionfromborderclip/"
description: "Xcomposite – X Composite Extension library"
---

<p>Xcomposite – X Composite Extension library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xcomposite.h&gt;
Bool XCompositeQueryExtension(Display *dpy, int *event_base_return, int *error_base_return);
Status XCompositeQueryVersion(Display *dpy, int *major_version_return, int *minor_version_return);
int XCompositeVersion(void);
void XCompositeRedirectWindow(Display *dpy, Window window, int update);
void XCompositeRedirectSubwindows(Display *dpy, Window window, int update);
void XCompositeUnredirectWindow(Display *dpy, Window window, int update);
void XCompositeUnredirectSubwindows(Display *dpy, Window window, int update);
XserverRegion XCompositeCreateRegionFromBorderClip(Display *dpy, Window window);
Pixmap XCompositeNameWindowPixmap(Display *dpy, Window window);
Window XCompositeGetOverlayWindow(Display *dpy, Window window);
void XCompositeReleaseOverlayWindow(Display *dpy, Window window);</code></pre><h2>DESCRIPTION</h2>
<p>The composite extension provides several related mechanisms:</p>
<p>Per-hierarchy storage</p>
<p>The rendering of an entire hierarchy of windows is redirected to off-screen storage. The pixels of that hierarchy are available whenever it is viewable. Storage is automatically reallocated when the top level window changes size. Contents beyond the geometry of the top window are not preserved.</p>
<p>Automatic shadow update</p>
<p>When a hierarchy is rendered off-screen, the X server provides an automatic mechanism for presenting those contents within the parent window. The implementation is free to make this update lag behind actual rendering operations by an unspecified amount of time. This automatic update mechanism may be disabled so that the parent window contents can be completely determined by an external application.</p>
<p>Composite Overlay Window</p>
<p>Version 0.3 of the protocol adds the Composite Overlay Window, which provides compositing managers with a surface on which to draw without interference. This window is always above normal windows and is always below the screen saver window. It is an InputOutput window whose width and height are the screen dimensions. Its visual is the root visual and its border width is zero. Attempts to redirect it using the composite extension are ignored. This window does not appear in the reply of the QueryTree request. It is also an override redirect window. These last two features make it invisible to window managers and other X11 clients. The only way to access the XID of this window is via the CompositeGetOverlayWindow request. Initially, the Composite Overlay Window is unmapped.</p>
<p>Parent window clipping</p>
<p>Version 0.4 of the protocol modifies the semantics of parent window clipping in the presence of manual redirected children. With this version, the area in the parent covered by manual redirected children is left in the parent clip list instead of being removed as in older versions.</p>
<p>Per-hierarchy storage may be created for individual windows or for all children of a window. Manual shadow update may be selected by only a single application for each window; manual update may also be selected on a per-window basis or for each child of a window. Detecting when to update may be done with the Damage extension.</p>
<p>The off-screen storage includes the window contents, its borders and the contents of all descendants.</p> <h2>ARGUMENTS</h2>
<p><i>display</i></p>
<p>Pointer to the <b>Display</b> structure returned from <b>XOpenDisplay</b> for the connection to the X server.</p>
<p><i>event_base_return</i></p>
<p>Pointer to integer where the base value for Composite Extension events will be stored.</p>
<p><i>error_base_return</i></p>
<p>Pointer to integer where the base value for Composite Extension errors will be stored.</p>
<p><i>major_version_return</i></p>
<p>Pointer to integer where the major version of the Composite Extension supported by the X server will be stored.</p>
<p><i>minor_version_return</i></p>
<p>Pointer to integer where the minor version of the Composite Extension supported by the X server will be stored.</p>
<p><i>window</i></p>
<p>Specifies the window ID to operate on.</p>
<p><i>update</i></p>
<p>Specifies the mode for updating the window contents. Must be either <b>CompositeRedirectAutomatic</b> or <b>CompositeRedirectManual</b>.</p> <h2>FUNCTIONS</h2>
<p><b>XCompositeQueryExtension</b></p> <p><b>XCompositeQueryExtension</b> determines if the Composite Extension is available on the given display. It returns <b>True</b> if the extension is supported, otherwise <b>False</b>. If the extension is present, the base values for events and errors are returned, and can be used to decode incoming event and error values.</p> <p><b>XCompositeQueryVersion</b></p> <p><b>XCompositeQueryVersion</b> determines if the X Server supports a version of the X Composite Extension which is compatible with the client library. A non-zero Status is returned if a compatible version of the extension is supported, otherwise a zero Status is returned. If the extension is supported, the major and minor version numbers are returned to indicate the level of Composite Extension support. No other XComposite functions (except XCompositeQueryExtension) may be called before this function. If a client violates this rule, the effects of all subsequent XComposite calls that it makes are undefined.</p> <p><b>XCompositeVersion</b></p> <p><b>XCompositeVersion</b> returns the version of the X Composite library. The version number is encoded as: (major * 10000) + (minor * 100) + revision</p>
<p>For example, version 1.4.6 would be encoded as the integer 10406.</p> <p><b>XCompositeRedirectWindow</b></p> <p><b>XCompositeRedirectWindow</b> requests the X server to direct the hierarchy starting at <i>window</i> to off-screen storage. The <i>update</i> argument specifies whether the contents are mirrored to the parent window automatically or not. Only one client at a time may specify an update type of <b>CompositeRedirectManual</b>, another attempt will result in a BadAccess error. When all clients enabling redirection terminate, the redirection will automatically be disabled.</p>
<p>The root window may not be redirected. Doing so results in a BadMatch error. Specifying an invalid window id will result in a BadWindow error.</p> <p><b>XCompositeRedirectSubwindows</b></p> <p><b>XCompositeRedirectSubwindows</b> requests the X server to redirect hierarchies starting at all current and future children of <i>window</i> as in <b>XCompositeRedirectWindow</b>. If <i>update</i> is <b>CompositeRedirectManual</b>, then painting of the window background during window manipulation and ClearArea requests is inhibited.</p> <p><b>XCompositeUnredirectWindow</b></p> <p><b>XCompositeUnredirectWindow</b> requests the X server to terminate redirection of <i>window</i>. If the specified window was not selected for redirection by the current client, a BadValue error results.</p> <p><b>XCompositeUnredirectSubwindows</b></p> <p><b>XCompositeUnredirectWindow</b> requests the X server to terminate redirection of all children of <i>window</i>. If the specified window was not selected for sub-redirection by the current client, a BadValue error results.</p> <p><b>XCompositeCreateRegionFromBorderClip</b></p> <p><b>XCompositeCreateRegionFromBorderClip</b> creates a region containing the &quot;usual&quot; border clip value; that is the area of the window clipped against siblings and the parent. This region can be used to restrict rendering to suitable areas while updating only a single window. The region is copied at the moment the request is executed; future changes to the window hierarchy will not be reflected in this region.</p> <p><b>XCompositeNameWindowPixmap</b></p> <p><b>XCompositeNameWindowPixmap</b> creates and returns a pixmap id that serves as a reference to the off-screen storage for <i>window</i>. This pixmap will remain allocated until freed, even if the window is unmapped, reconfigured or destroyed. However, the window will get a new pixmap allocated each time it is mapped or resized, so this function will need to be reinvoked for the client to continue to refer to the storage holding the current window contents. Generates a BadMatch error if <i>window</i> is not redirected or is not visible.</p>
<p>The X server must support at least version 0.2 of the Composite Extension for <b>XCompositeNameWindowPixmap</b>.</p> <p><b>XCompositeGetOverlayWindow</b></p> <p><b>XCompositeGetOverlayWindow</b> returns the window ID of the Composite Overlay Window for the screen specified by the argument <i>window</i>. This function notifies the X server that the client wishes to use the Composite Overlay Window of this screen. If this Composite Overlay Window has not yet been mapped, it is mapped by this request.</p>
<p>The Composite Overlay Window for a particular screen will be unmapped when all clients who have called this function have either called <b>XCompositeReleaseOverlayWindow</b> for that screen, or terminated their connection to the X server.</p>
<p>The X server must support at least version 0.3 of the Composite Extension for <b>XCompositeGetOverlayWindow</b>.</p> <p><b>XCompositeReleaseOverlayWindow</b></p>
<p>This request specifies that the client is no longer using the Composite Overlay Window on the screen specified by the argument <i>window</i>. A screen's Composite Overlay Window is unmapped when there are no longer any clients using it.</p><p>The X server must support at least version 0.3 of the Composite Extension for <b>XCompositeReleaseOverlayWindow</b>.</p> <h2>AUTHORS</h2>
<p><b>Keith Packard</b> &lt;keithp@keithp.com&gt;</p>
<p>Extension specification and implementation</p>
<p><b>Deron Johnson</b> &lt;deron.johnson@sun.com&gt;</p>
<p>Overlay Window specification and implementation</p>
