---
title: "getCDKMenuSubTitleHighlight(3)"
name: "getcdkmenusubtitlehighlight"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getcdkmenusubtitlehighlight/"
description: "cdk_menu – Cdk menu widget"
---

<p>cdk_menu – <i>Cdk</i> menu widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKMenu (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKMenu (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKMenu (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKMenuSubwin (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKMenu (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKMenuSubwin (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>);</b></pre> </dd> 
<dt><b>void getCDKMenuCurrentItem (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>int *</b><i>menuItem</i><b>,</b>
<b>int *</b><i>submenuItem</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKMenuSubTitleHighlight (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKMenuTitleHighlight (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKMenu (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>CDKMENU *newCDKMenu (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>const char *</b><i>menulist</i><b>[MAX_MENU_ITEMS][MAX_SUB_ITEMS],</b>
<b>int </b><i>menuListLength</i><b>,</b>
<b>int *</b><i>submenuListLength</i><b>,</b>
<b>int *</b><i>menuLocation</i><b>,</b>
<b>int </b><i>menuPos</i><b>,</b>
<b>chtype </b><i>titleAttribute</i><b>,</b>
<b>chtype </b><i>subtitleAttribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenu (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>int </b><i>menuItem</i><b>,</b>
<b>int </b><i>submenuItem</i><b>,</b>
<b>chtype </b><i>titleAttribute</i><b>,</b>
<b>chtype </b><i>subtitleAttribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenuBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenuBackgroundColor (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenuCurrentItem (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>int </b><i>menuItem</i><b>,</b>
<b>int </b><i>submenuItem</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenuPostProcess (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenuPreProcess (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenuSubTitleHighlight (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMenuTitleHighlight (</b></dt> 
<dd> <pre><b>CDKMENU *</b><i>menu</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk menu widget creates a pull-down menu list. The following are functions which create or manipulate the Cdk menu widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKMenu</b></dt> 
<dd>activates the menu widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>menu</b> is a pointer to a non-NULL menu widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> then this then this function returns an integer which is a value of the current menu list * 100 + the sub-menu number. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>destroyCDKMenu</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKMenu</b></dt> 
<dd>draws the menu widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>drawCDKMenuSubwin</b></dt> 
<dd>draws the menu item subwindow.</dd> 
<dt><b>eraseCDKMenu</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>eraseCDKMenuSubwin</b></dt> 
<dd>erases the menu item subwindow.</dd> 
<dt><b>getCDKMenuCurrentItem</b></dt> 
<dd>returns the values <b>menuItem</b> and <b>submenuItem</b> to the current menu selection.</dd> 
<dt><b>getCDKMenuSubTitleHighlight</b></dt> 
<dd>returns the highlight attribute of the sub-menu selection bar.</dd> 
<dt><b>getCDKMenuTitleHighlight</b></dt> 
<dd>returns the highlight attributes of the menu title.</dd> 
<dt><b>injectCDKMenu</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>menu</b> is a pointer to a non-NULL menu widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns the current menu list * 100 + the sub-menu number. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. to <i>vESCAPE_HIT</i>. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>newCDKMenu</b></dt> 
<dd>creates a menu widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>menuList</b></dt> 
<dd>is a list of the menu list titles.</dd> 
<dt><b>menuListLength</b></dt> 
<dd>is the number of pull down menus.</dd> 
<dt><b>submenuListLength</b></dt> 
<dd>is the number of menu items under each menu list.</dd> 
<dt><b>menuLocation</b></dt> 
<dd>tells where each menu is to be located. Valid values are <i>LEFT</i> and <i>RIGHT</i>.</dd> 
<dt><b>menuPos</b></dt> 
<dd>tells whether the menu is to be on the top of the screen or the bottom. Valid values are <i>TOP</i> and <i>BOTTOM</i>.</dd> 
<dt><b>titleAttribute</b> and</dt> 
 
<dt><b>subtitleAttribute</b></dt> 
<dd>are the character attributes of the title and sub-titles respectively.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>setCDKMenu</b></dt> 
<dd>lets the programmer modify certain elements of an existing menu widget.</dd>
</dl> <ul> <li>The parameters <b>menuItem</b> and <b>submenuItem</b> set which menu list and sub-menu item are going to be highlighted when the widget is activated.</li> <li>The other parameter names correspond to the same parameter names listed in the <b>newCDKMenu</b> function.</li>
</ul> <dl> 
<dt><b>setCDKMenuBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKMenuBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDKMenuCurrentItem</b></dt> 
<dd>sets the current item in the menu widget.</dd> 
<dt><b>setCDKMenuPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKMenuPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKMenuSubTitleHighlight</b></dt> 
<dd>sets the highlight attribute of the sub-menu selection bar.</dd> 
<dt><b>setCDKMenuTitleHighlight</b></dt> 
<dd>sets the highlight attributes of the menu title.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Highlights the menu list to the left of the current menu.</td> </tr> <tr> <td>Right Arrow</td> <td>Highlights the menu list to the right of the current menu.</td> </tr> <tr> <td>Up Arrow</td> <td>Moves the current menu selection up one.</td> </tr> <tr> <td>Down Arrow</td> <td>Moves the current menu selection down one.</td> </tr> <tr> <td>Space</td> <td>Moves the current menu selection down one.</td> </tr> <tr> <td>Tab</td> <td>Highlights the menu list to the right of the current menu.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns the index of the selected item. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns -1. This also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>
