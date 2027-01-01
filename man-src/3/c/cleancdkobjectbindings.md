---
title: "cleanCDKObjectBindings(3)"
name: "cleancdkobjectbindings"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cleancdkobjectbindings/"
description: "cdk_binding – Cdk character binding capabilities"
---

<p>cdk_binding – <i>Cdk</i> character binding capabilities</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void bindCDKObject (</b></dt> 
<dd> <pre><b>EObjectType </b><i>cdkType</i><b>,</b>
<b>void *</b><i>object</i><b>,</b>
<b>chtype </b><i>key</i><b>,</b>
<b>BINDFN </b><i>function</i><b>,</b>
<b>void *</b><i>data</i><b>);</b></pre> </dd> 
<dt><b>int checkCDKObjectBind (</b></dt> 
<dd> <pre><b>EObjectType </b><i>cdkType</i><b>,</b>
<b>void *</b><i>object</i><b>,</b>
<b>chtype </b><i>key</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKObjectBindings (</b></dt> 
<dd> <pre><b>EObjectType </b><i>cdkType</i><b>,</b>
<b>void *</b><i>object</i><b>);</b></pre> </dd> 
<dt><b>bool isCDKObjectBind (</b></dt> 
<dd> <pre><b>EObjectType </b><i>cdkType</i><b>,</b>
<b>void *</b><i>object</i><b>,</b>
<b>chtype </b><i>key</i><b>);</b></pre> </dd> 
<dt><b>void unbindCDKObject (</b></dt> 
<dd> <pre><b>EObjectType </b><i>cdkType</i><b>,</b>
<b>void *</b><i>object</i><b>,</b>
<b>chtype </b><i>key</i><b>);</b></pre> </dd> 
<dt><b>int getcCDKObject (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>object</i><b>);</b></pre> </dd> 
<dt><b>int getchCDKObject (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>object</i><b>,</b>
<b>boolean *</b><i>functionKey</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Cdk has the ability to create user definable key bindings. This ability makes Cdk more dynamic and usable for a wide variety of tasks. The following section outlines the binding functions, their use, and their purpose.</p>
<dl> 
<dt><b>bindCDKObject</b></dt> 
<dd>creates a key binding between a specific Cdk widget (<b>object</b>) given key (<b>key</b>). The parameter <b>cdkType</b> is of type <i>EObjectType</i> which is one of the following values.</dd>
</dl>

<table> <tr style="border-bottom-style: double;"> <td><b>EObjectType_Value</b></td> <td>Corresponding_Widget</td> <td>Widget_Manual_Page</td> </tr> <tr> <td>vALPHALIST</td> <td>Alphalist Widget</td> <td><b><a href="/docs/linux/man/3-cdk_alphalist/">cdk_alphalist</a></b>(3)</td> </tr> <tr> <td>vBUTTON</td> <td>Button Widget</td> <td><b><a href="/docs/linux/man/3-cdk_button/">cdk_button</a></b>(3)</td> </tr> <tr> <td>vBUTTONBOX</td> <td>Buttonbox Widget</td> <td><b><a href="/docs/linux/man/3-cdk_buttonbox/">cdk_buttonbox</a></b>(3)</td> </tr> <tr> <td>vCALENDAR</td> <td>Calendar Widget</td> <td><b><a href="/docs/linux/man/3-cdk_calendar/">cdk_calendar</a></b>(3)</td> </tr> <tr> <td>vDIALOG</td> <td>Dialog Widget</td> <td><b><a href="/docs/linux/man/3-cdk_dialog/">cdk_dialog</a></b>(3)</td> </tr> <tr> <td>vDSCALE</td> <td>DoubleFloat Widget</td> <td><b><a href="/docs/linux/man/3-cdk_dscale/">cdk_dscale</a></b>(3)</td> </tr> <tr> <td>vENTRY</td> <td>Entry Widget</td> <td><b><a href="/docs/linux/man/3-cdk_entry/">cdk_entry</a></b>(3)</td> </tr> <tr> <td>vFSCALE</td> <td>Floating Scale Widget</td> <td><b><a href="/docs/linux/man/3-cdk_fscale/">cdk_fscale</a></b>(3)</td> </tr> <tr> <td>vFSELECT</td> <td>File Selector Widget</td> <td><b><a href="/docs/linux/man/3-cdk_fselect/">cdk_fselect</a></b>(3)</td> </tr> <tr> <td>vFSLIDER</td> <td>Floating Slider Widget</td> <td><b><a href="/docs/linux/man/3-cdk_fslider/">cdk_fslider</a></b>(3)</td> </tr> <tr> <td>vGRAPH</td> <td>Graph Widget</td> <td><b><a href="/docs/linux/man/3-cdk_graph/">cdk_graph</a></b>(3)</td> </tr> <tr> <td>vHISTOGRAM</td> <td>Histogram Widget</td> <td><b><a href="/docs/linux/man/3-cdk_histogram/">cdk_histogram</a></b>(3)</td> </tr> <tr> <td>vITEMLIST</td> <td>Item List Widget</td> <td><b><a href="/docs/linux/man/3-cdk_itemlist/">cdk_itemlist</a></b>(3)</td> </tr> <tr> <td>vLABEL</td> <td>Label Widget</td> <td><b><a href="/docs/linux/man/3-cdk_label/">cdk_label</a></b>(3)</td> </tr> <tr> <td>vMARQUEE</td> <td>Marquee Widget</td> <td><b><a href="/docs/linux/man/3-cdk_marquee/">cdk_marquee</a></b>(3)</td> </tr> <tr> <td>vMATRIX</td> <td>Matrix Widget</td> <td><b><a href="/docs/linux/man/3-cdk_matrix/">cdk_matrix</a></b>(3)</td> </tr> <tr> <td>vMENTRY</td> <td>Multiple Line Entry Widget</td> <td><b><a href="/docs/linux/man/3-cdk_mentry/">cdk_mentry</a></b>(3)</td> </tr> <tr> <td>vMENU</td> <td>Menu Widget</td> <td><b><a href="/docs/linux/man/3-cdk_menu/">cdk_menu</a></b>(3)</td> </tr> <tr> <td>vRADIO</td> <td>Radio List Widget</td> <td><b><a href="/docs/linux/man/3-cdk_radio/">cdk_radio</a></b>(3)</td> </tr> <tr> <td>vSCALE</td> <td>Integer Scale Widget</td> <td><b><a href="/docs/linux/man/3-cdk_scale/">cdk_scale</a></b>(3)</td> </tr> <tr> <td>vSCROLL</td> <td>Scrolling List Widget</td> <td><b><a href="/docs/linux/man/3-cdk_scroll/">cdk_scroll</a></b>(3)</td> </tr> <tr> <td>vSELECTION</td> <td>Selection List Widget</td> <td><b><a href="/docs/linux/man/3-cdk_selection/">cdk_selection</a></b>(3)</td> </tr> <tr> <td>vSLIDER</td> <td>Slider Widget</td> <td><b><a href="/docs/linux/man/3-cdk_slider/">cdk_slider</a></b>(3)</td> </tr> <tr> <td>vSWINDOW</td> <td>Scrolling Window Widget</td> <td><b><a href="/docs/linux/man/3-cdk_swindow/">cdk_swindow</a></b>(3)</td> </tr> <tr> <td>vTEMPLATE</td> <td>Template Entry Widget</td> <td><b><a href="/docs/linux/man/3-cdk_template/">cdk_template</a></b>(3)</td> </tr> <tr> <td>vUSCALE</td> <td>Unsigned Scale Widget</td> <td><b><a href="/docs/linux/man/3-cdk_uscale/">cdk_uscale</a></b>(3)</td> </tr> <tr> <td>vUSLIDER</td> <td>Unsigned Slider Widget</td> <td><b><a href="/docs/linux/man/3-cdk_uslider/">cdk_uslider</a></b>(3)</td> </tr> <tr style="border-bottom-style: double;"> <td>vVIEWER</td> <td>Viewer Widget</td> <td><b><a href="/docs/linux/man/3-cdk_viewer/">cdk_viewer</a></b>(3)</td> </tr>
</table>
<p>The parameter <b>function</b> is the callback function. The parameter <b>data</b> points to data passed to the callback function. The parameter <b>key</b> is the key hit which triggered this callback.</p>
<dl> 
<dt><b>checkCDKObjectBind</b></dt> 
<dd>check to see if a binding for the given <b>key</b> exists. If it does, Cdk runs the associated command and returns its value, normally TRUE. If no binding exists, return FALSE.</dd>
<dd>The widgets which accept input, e.g., via &quot;inject&quot; methods, use this to check if the injected character is bound to a function. If that returns TRUE, the widget may update its <i>exitType</i> value: if <i>earlyExit</i> value is set (not equal to vNEVER_ACTIVATED), the widget sets <i>exitType</i> to that value.</dd></dl>
<dl> 
<dt><b>cleanCDKObjectBindings</b></dt> 
<dd>removes all user defined key bindings from the given widget.</dd> 
<dt><b>isCDKObjectBind</b></dt> 
<dd>check to see if a binding for the given <b>key</b> exists. If it does return TRUE. If no binding exists, return FALSE.</dd> 
<dt><b>unbindCDKObject</b></dt> 
<dd>removes a specific binding to an object. The parameter are the same as for <b>bindCDKObject</b>.</dd> 
<dt><b>getcCDKObject</b></dt> 
<dd>reads a keycode from the given widget. This is deprecated: use <b>getchCDKObject</b>.</dd> 
<dt><b>getchCDKObject</b></dt> 
<dd>reads a keycode from the given widget, and sets a flag via the <i>functionKey</i> parameter to indicate if the result is a function key. The <i>functionKey</i> parameter may be null; the keycode is returned whether or not the flag can be set.</dd>
<dd>If the keycode has been bound to the special function <b>getcCDKBind</b>, then it will be translated to the value which was given for the binding data. Otherwise, a few special cases are performed: <table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Result</td> </tr> <tr> <td>CTRL-A</td> <td>KEY_HOME</td> </tr> <tr> <td>CTRL-B</td> <td>KEY_LEFT</td> </tr> <tr> <td>CTRL-E</td> <td>KEY_END</td> </tr> <tr> <td>CTRL-F</td> <td>KEY_RIGHT</td> </tr> <tr> <td>CTRL-N</td> <td>tab</td> </tr> <tr> <td>CTRL-P</td> <td>KEY_BTAB</td> </tr> <tr> <td>DEL</td> <td>KEY_DC</td> </tr> <tr> <td>backspace</td> <td>KEY_BACKSPACE</td> </tr> <tr> <td>carriage return</td> <td>KEY_ENTER</td> </tr> <tr> <td>newline</td> <td>KEY_ENTER</td> </tr> </table> </dd></dl>
<p>All of the widgets use <b>getchCDKObject</b> internally for consistency.</p> <h2>EXAMPLES</h2>
<p>To help demonstrate how to use the key bindings I will demonstrate a simple dialog box widget with help for each button. The following code segment creates a dialog box and a callback function named <i>dialogHelpCB</i>.</p>

<pre><i>________________________________________</i>
</pre>
<pre>#include &lt;cdk.h&gt;
#ifdef HAVE_XCURSES
char *XCursesProgramName=&quot;bind_ex&quot;;
#endif
static int dialogHelpCB (EObjectType cdktype GCC_UNUSED, void *object, void *clientData GCC_UNUSED, chtype key GCC_UNUSED)
{
   CDKDIALOG *dialog = (CDKDIALOG *)object;
   char *mesg[5];
   /* Check which button we are on. */
   if (dialog-&gt;currentButton == 0)
   {
      mesg[0] = &quot;&lt;C&gt;&lt;/U&gt;Help for &lt;/U&gt;Who&lt;!U&gt;.&quot;;
      mesg[1] = &quot;&lt;C&gt;When this button is picked the name of the current&quot;;
      mesg[2] = &quot;&lt;C&gt;user is displayed on the screen in a popup window.&quot;;
      popupLabel (ScreenOf(dialog), mesg, 3);
   }
   else if (dialog-&gt;currentButton == 1)
   {
      mesg[0] = &quot;&lt;C&gt;&lt;/U&gt;Help for &lt;/U&gt;Time&lt;!U&gt;.&quot;;
      mesg[1] = &quot;&lt;C&gt;When this button is picked the current time is&quot;;
      mesg[2] = &quot;&lt;C&gt;displayed on the screen in a popup window.&quot;;
      popupLabel (ScreenOf(dialog), mesg, 3);
   }
   else if (dialog-&gt;currentButton == 2)
   {
      mesg[0] = &quot;&lt;C&gt;&lt;/U&gt;Help for &lt;/U&gt;Date&lt;!U&gt;.&quot;;
      mesg[1] = &quot;&lt;C&gt;When this button is picked the current date is&quot;;
      mesg[2] = &quot;&lt;C&gt;displayed on the screen in a popup window.&quot;;
      popupLabel (ScreenOf(dialog), mesg, 3);
   }
   else if (dialog-&gt;currentButton == 3)
   {
      mesg[0] = &quot;&lt;C&gt;&lt;/U&gt;Help for &lt;/U&gt;Quit&lt;!U&gt;.&quot;;
      mesg[1] = &quot;&lt;C&gt;When this button is picked the dialog box is exited.&quot;;
      popupLabel (ScreenOf(dialog), mesg, 2);
   }
   return (FALSE);
}
int main (void)
{
   /* Declare variables. */
   CDKSCREEN	*cdkscreen;
   CDKDIALOG	*question;
   char		*buttons[40];
   char		*message[40], *info[5], *loginName;
   char		temp[256];
   int		selection;
   time_t	clck;
   struct tm	*currentTime;
   cdkscreen = initCDKScreen (NULL);
   /* Start color. */
   initCDKColor();
   /* Set up the dialog box. */
   message[0] = &quot;&lt;C&gt;&lt;/U&gt;Simple Command Interface&quot;;
   message[1] = &quot;Pick the command you wish to run.&quot;;
   message[2] = &quot;&lt;C&gt;Press &lt;/R&gt;?&lt;!R&gt; for help.&quot;;
   buttons[0] = &quot;Who&quot;;
   buttons[1] = &quot;Time&quot;;
   buttons[2] = &quot;Date&quot;;
   buttons[3] = &quot;Quit&quot;;
   /* Create the dialog box. */
   question	= newCDKDialog (cdkscreen, CENTER, CENTER,
				message, 3, buttons, 4, A_REVERSE,
				TRUE, TRUE, FALSE);
   /* Check if we got a null value back. */
   if (question == (CDKDIALOG *)0)
   {
      destroyCDKScreen (cdkscreen);
      /* End curses... */
      endCDK();
      /* Spit out a message. */
      printf (&quot;Oops. Can't seem to create the dialog box. Is the window too small?\n&quot;);
      exit (1);
   }
   /* Create the key binding. */
   bindCDKObject (vDIALOG, question, '?', dialogHelpCB, 0);
   /* Activate the dialog box. */
   selection = 0;
   while (selection != 3)
   {
      /* Get the users button selection. */
      selection = activateCDKDialog (question, (chtype *)0);
      /* Check the results. */
      if (selection == 0)
      {
	 /* Get the users login name. */
	 info[0] = &quot;&lt;C&gt;     &lt;/U&gt;Login Name&lt;!U&gt;     &quot;;
	 loginName = getlogin();
	 if (loginName == (char *)0)
	 {
	    strcpy (temp, &quot;&lt;C&gt;&lt;/R&gt;Unknown&quot;);
	 }
	 else
	 {
	     sprintf (temp, &quot;&lt;C&gt;&lt;%s&gt;&quot;, loginName);
	 }
	 info[1] = copyChar (temp);
	 popupLabel (ScreenOf(question), info, 2);
	 freeChar (info[1]);
      }
      else if (selection == 1)
      {
	 /* Print out the time. */
	 time(&amp;clck);
	 currentTime = localtime(&amp;clck);
	 sprintf (temp, &quot;&lt;C&gt;%d:%d:%d&quot;, currentTime-&gt;tm_hour,
					currentTime-&gt;tm_min,
					currentTime-&gt;tm_sec);
	 info[0] = &quot;&lt;C&gt;   &lt;/U&gt;Current Time&lt;!U&gt;   &quot;;
	 info[1] = copyChar (temp);
	 popupLabel (ScreenOf(question), info, 2);
	 freeChar (info[1]);
      }
      else if (selection == 2)
      {
	 /* Print out the date. */
	 time(&amp;clck);
	 currentTime = localtime(&amp;clck);
	 sprintf (temp, &quot;&lt;C&gt;%d/%d/%02d&quot;, currentTime-&gt;tm_mday,
					currentTime-&gt;tm_mon,
					currentTime-&gt;tm_year % 100);
	 info[0] = &quot;&lt;C&gt;   &lt;/U&gt;Current Date&lt;!U&gt;   &quot;;
	 info[1] = copyChar (temp);
	 popupLabel (ScreenOf(question), info, 2);
	 freeChar (info[1]);
      }
   }
   /* Clean up. */
   destroyCDKDialog (question);
   destroyCDKScreen (cdkscreen);
   endCDK();
   exit (0);
}</pre><p><br/>
<i>________________________________________</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>
