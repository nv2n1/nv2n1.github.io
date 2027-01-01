---
title: "unregisterCDKObject(3)"
name: "unregistercdkobject"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unregistercdkobject/"
description: "cdk_screen – Cdk screen and widget manipulation functions"
---

<p>cdk_screen – <i>Cdk</i> screen and widget manipulation functions</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void destroyCDKScreen(</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>);</b></pre> </dd> 
<dt><b>void endCDK(void) ;</b></dt> 
 
<dt><b>void eraseCDKScreen(</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>);</b></pre> </dd> 
<dt><b>void initCDKColor (void) ;</b></dt> 
 
<dt><b>CDKSCREEN *initCDKScreen (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>cursesWindow</i><b>);</b></pre> </dd> 
<dt><b>void lowerCDKObject(</b></dt> 
<dd> <pre><b>EObjectType </b><i>widgetType</i><b>,</b>
<b>void *</b><i>object</i><b>);</b></pre> </dd> 
<dt><b>void raiseCDKObject(</b></dt> 
<dd> <pre><b>EObjectType </b><i>widgetType</i><b>,</b>
<b>void *</b><i>object</i><b>);</b></pre> </dd> 
<dt><b>void refreshCDKScreen(</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>);</b></pre> </dd> 
<dt><b>void registerCDKObject (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen</i><b>,</b>
<b>EObjectType </b><i>widgetType</i><b>,</b>
<b>void *</b><i>object</i><b>);</b></pre> </dd> 
<dt><b>void unregisterCDKObject(</b></dt> 
<dd> <pre><b>EObjectType </b><i>widgetType</i><b>,</b>
<b>void *</b><i>object</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Cdk manages all of the widgets for you. These functions perform some of the management of the widgets in a screen.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>destroyCDKScreen</b></dt> 
<dd>frees any memory allocated by the Cdk screen pointer.</dd> 
<dt><b>endCDK</b></dt> 
<dd>cleans up any memory created by starting Cdk and shuts down curses.</dd> 
<dt><b>eraseCDKScreen</b></dt> 
<dd>erases all of the widgets which are currently associated to the given screen. This does <b>NOT</b> destroy the widgets.</dd> 
<dt><b>initCDKColor</b></dt> 
<dd>starts the Cdk color capabilities. It defines 64 color pairs each of which is accessible using the COLOR_PAIR macro. If you do not have color support, this function call makes no difference.</dd> 
<dt><b>initCDKScreen</b></dt> 
<dd>takes a <b>WINDOW*</b> parameter <i>cursesWindow</i> and returns a pointer to a <b>CDKSCREEN</b>.</dd>
<dd>Since all of the widgets take a <b>CDKSCREEN</b> pointer as a first argument, this is one of the first calls made.</dd> 
 
<dd>If the <i>cursesWindow</i> parameter is a null pointer, <b>initCDKScreen</b> initializes curses and replaces the parameter with <b>stdscr</b>. Otherwise, it assumes that your application has already initialized the locale and then called <b>initscr</b></dd> 
 
<dd>In either case, the (possibly updated) <i>cursesWindow</i> parameter is used as the window for the <b>CDKSCREEN</b> result.</dd></dl>
<dl> 
<dt><b>lowerCDKObject</b></dt> 
<dd>has the opposite effect of the <b>raiseCDKObject</b> function call.</dd> 
<dt><b>raiseCDKObject</b></dt> 
<dd>raises the widget to the top of the screen. If there are any widgets which overlap the given object when a refresh is done, calling this function has the effect of raiding the object so no other widgets obstruct it.</dd>
</dl> <ul> <li>The <i>widgetType</i> parameter states what Cdk widget type this object is.</li> <li>The <i>object</i> parameter is a void pointer to the object.</li>
</ul> <dl> 
<dt><b>refreshCDKScreen</b></dt> 
<dd>redraws all of the widgets which are currently associated to the given screen.</dd> 
<dt><b>registerCDKObject</b></dt> 
<dd>is called automatically when a widget is created. If for some reason an object does get unregistered, by calling <b>unregisterCDKObject</b>, the widget can be registered again by calling this function.</dd>
</dl> <ul> <li>The <i>widgetType</i> parameter states what Cdk widget type this object is.</li> <li>The <i>object</i> parameter is a void pointer to the object.</li>
</ul> <dl> 
<dt><b>unregisterCDKObject</b></dt> 
<dd>removes the widget from the screen. This does <b>NOT</b> destroy the object, it removes the widget from any further refreshes by the function <b>refreshCDKScreen</b>.</dd>
</dl> <ul> <li>The <i>widgetType</i> parameter states what Cdk widget type this object is.</li> <li>The <i>object</i> parameter is a void pointer to the object.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3)</p>
