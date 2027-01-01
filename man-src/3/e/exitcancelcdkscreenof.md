---
title: "exitCancelCDKScreenOf(3)"
name: "exitcancelcdkscreenof"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exitcancelcdkscreenof/"
description: "cdk_traverse – Cdk functions for keyboard traversal"
---

<p>cdk_traverse – <i>Cdk</i> functions for keyboard traversal</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;
CDKOBJS *getCDKFocusCurrent (CDKSCREEN *screen);
CDKOBJS *setCDKFocusCurrent (CDKSCREEN *screen, CDKOBJS *obj);
CDKOBJS *setCDKFocusFirst (CDKSCREEN *screen);
CDKOBJS *setCDKFocusLast (CDKSCREEN *screen);
CDKOBJS *setCDKFocusNext (CDKSCREEN *screen);
CDKOBJS *setCDKFocusPrevious (CDKSCREEN *screen);
int traverseCDKScreen (CDKSCREEN *screen);
void exitOKCDKScreen (CDKSCREEN *screen);
void exitCancelCDKScreen (CDKSCREEN *screen);
void resetCDKScreen (CDKSCREEN *screen);
void exitOKCDKScreenOf(CDKOBJS *obj);
void exitCancelCDKScreenOf (CDKOBJS *obj);
void resetCDKScreenOf (CDKOBJS *obj);</code></pre><dl> 
<dt><b>void traverseCDKOnce (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>screen,</i>
<b>CDKOBJS *</b><i>curobj,</i>
<b>int </b><i>keyCode,</i>
<b>boolean </b><i>functionKey,</i>
<b>CHECK_KEYCODE </b><i>funcMenuKey);</i></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The functions above handle the traversal of a screen populated with various widgets. Once the screen has been created and populated with widgets, a single call to <b>traverseCDKScreen()</b> will allow the user to move between widgets and enter data (or otherwise manipulate widgets). Other functions are provided for use as callbacks by the widgets on the screen. Finally, there are several functions which allow the caller to manipulate the state of the traversal, i.e., the object which has focus.</p>
<p>In order for widgets to be used on a screen which is to be handled by <b>traverseCDKScreen()</b>, it must have the following methods available:</p>
<pre>   injectCharObj
   inputWindowObj
   focusObj
   unfocusObj
   saveDataObj
   refreshDataObj
</pre>
<p>In addition, the following object properties must be properly handled:</p>
<pre>   acceptsFocus
   hasFocus
   inputWindow
   dataPtr
   dataType
</pre>
<p>At the time of this writing, not all widgets have been modified to work with the screen-traversal facility.</p> <h2>AVAILABLE FUNCTIONS</h2>
<p><b>int traverseCDKScreen (CDKSCREEN *<i>screen</i>);</b></p>
<p>This function contains the main screen traversal engine. It does the following:</p><dl> 
<dt> <br/> 1.</dt> 
<dd>Calls the refreshData method on each of the widgets to tell them to update their appearance to match the data which are referenced by their respective data pointers.</dd> 
<dt> <br/> 2.</dt> 
<dd>Calls the focusObject method on the first widget.</dd> 
<dt> <br/> 3.</dt> 
<dd>Repeats the following until one of the exit functions listed above has been called:</dd>
</dl> <ul> <li>Read a keystroke from the keyboard.</li> <li>If the keystroke is ESCAPE and a menu widget is present, activate the menu and traverse it until the user selects an entry or hits TAB.</li> <li>If the keystroke is TAB/BACKTAB then call the unfocusObject method on the current widget, and move focus to the next/previous widget (not counting menu widgets). Call the focusObject method on the newly current widget.</li> <li>If the keystroke is the EXIT-SAVE keystroke, then call the saveData method on each widget and return 1.</li> <li>If the keystroke is the EXIT-CANCEL keystroke, return 0 without saving changes made by the user.</li> <li>If the keystroke is the RESET-DATA keystroke, then call the refreshData method on each of the widgets to reset their appearance to match the data values that were present upon entry.</li> <li>Otherwise, pass the keystroke to the current widget.</li>
</ul> <dl> 
<dt><b>CDKOBJS *getCDKFocusCurrent (CDKSCREEN *<i>screen</i>);</b></dt> 
<dd>Return a pointer to the object which currently has focus in the given screen.</dd> 
<dt><b>CDKOBJS *setCDKFocusCurrent (CDKSCREEN *<i>screen</i>, CDKOBJS *<i>obj</i>);</b></dt> 
<dd>Set the focus to the given object, if the screen contains that object. If the screen does not contain the object, return null. Otherwise, return the object.</dd> 
<dt><b>CDKOBJS *setCDKFocusFirst (CDKSCREEN *<i>screen</i>);</b></dt> 
<dd>Set focus on the first object in the given screen.</dd> 
<dt><b>CDKOBJS *setCDKFocusLast (CDKSCREEN *<i>screen</i>);</b></dt> 
<dd>Set focus on the last object in the given screen.</dd> 
<dt><b>CDKOBJS *setCDKFocusNext (CDKSCREEN *<i>screen</i>);</b></dt> 
<dd>Set focus on the next object in the given screen.</dd> 
<dt><b>CDKOBJS *setCDKFocusPrevious (CDKSCREEN *<i>screen</i>);</b></dt> 
<dd>Set focus on the previous object in the given screen.</dd> 
<dt><b>exitOKCDKScreen</b></dt> 

</dl>
<p>Causes the traversal engine to exit after calling the saveData method for each of the widgets.</p>
<dl> 
<dt><b>exitOKCDKScreenOf</b></dt> 

</dl>
<p>Calls <b>exitOKCDKScreen()</b> on the screen associated with widget <i>obj</i>. This function was designed to be used as a callback routine for a button widget used as an OK button on a data-entry screen.</p>
<dl> 
<dt><b>exitCancelCDKScreen</b></dt> 

</dl>
<p>Causes the traversal engine to exit without saving user modified data.</p>
<dl> 
<dt><b>exitCancelCDKScreenOf</b></dt> 

</dl>
<p>Calls <b>exitCancelCDKScreen()</b> on the screen associated with widget <i>obj</i>. This function was designed to be used as a callback routine for a button widget used as a Cancel button on a data-entry screen.</p>
<dl> 
<dt><b>resetCDKScreen</b></dt> 

</dl>
<p>Causes the traversal engine to call the refreshData method for each widget. This will cause any unsaved changes to be discarded and the widget states will be restored to their initial values.</p>
<dl> 
<dt><b>resetCDKScreenOf</b></dt> 

</dl>
<p>Calls <b>resetCDKScreen()</b> on the screen associated with widget <i>obj</i>. This function was designed to be used as a callback routine for a button widget used as a Reset button on a data-entry screen.</p>
<dl> 
<dt><b>traverseCDKOnce</b></dt> 

</dl>
<p>This is a utility function, one of the pieces from which you can construct a customized version of <b>traverseCDKScreen</b>.</p> <h2>BUGS</h2>
<p>Not all widgets have had the extra methods added so that they work with the screen traversal engine.</p> <h2>AUTHORS</h2>
<p>Grant Edwards, Aspen Research Corporation <br/> Thomas E. Dickey and contributors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>
