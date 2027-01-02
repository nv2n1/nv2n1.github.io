---
title: "kdk_Parmscontroller(3)"
name: "kdk_parmscontroller"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_parmscontroller/"
description: "kdk::Parmscontroller – The Parmscontroller class."
---

<p>kdk::Parmscontroller – The <b>Parmscontroller</b> class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;parmscontroller.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Types</h3><p>enum Parm { PM_TabBarHeight, PM_PushButtonHeight, PM_ToolButtonHeight, PM_SearchLineEditHeight, PM_PasswordEditHeight, PM_NavigationBatHeight, PM_TagHeight, PM_SearchLineEditItemHeight, PM_SliderHandleRadius, PM_SliderNodeRadius, PM_BadgeHeight, PM_IconbarHeight, PM_IconBarIconSize, PM_WindowButtonBarSize, PM_NavigationBatInterval, PM_Widget_SideWidget_Width, PM_InputDialog_Height, PM_InputDialog_Width, PM_InputDialog_Label_Spacing, PM_InputDialog_Widget_Spacing, PM_InputDialog_Button_Spacing, PM_InputDialog_Bottom_Spacing, PM_InputDialog_Right_Spacing }</p><h3>Signals</h3><pre><code>void modeChanged (bool)</code></pre><h3>Static Public Member Functions</h3><pre><code>static Parmscontroller * self ()
static bool isTabletMode ()
static int parm (Parm p)</code></pre><h2>Detailed Description</h2>
<p>The <b>Parmscontroller</b> class.</p>

<p><b>Since</b></p>
<p>2.0.2.1</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
