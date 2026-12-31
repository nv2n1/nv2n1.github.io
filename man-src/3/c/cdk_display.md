---

title: "cdk_display(3)"
name: "cdk_display"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdk_display/"
description: "cdk_display – Cdk display capabilities"
---

<p>cdk_display – <i>Cdk</i> display capabilities</p> <h2>SYNOPSIS</h2>
<p>Cdk has a number of pre-defined display types. The following are outlined in this manual page:</p><dl> 
<dt>• How To Use Colors</dt> 
<dd></dd> 
<dt>• How To Use Different Character Attributes</dt> 
<dd></dd> 
<dt>• How To Justify Strings</dt> 
<dd></dd> 
<dt>• How To Use Special Drawing Characters</dt> 
<dd></dd> 
<dt>• Edit/Display Type Codes (EDisplayType)</dt> 

</dl><h2>DESCRIPTION</h2>
<p>Cdk has special formatting commands which can be included in any string which add highlights, justification, or even colors to a basic string. These attributes, once set, remain in effect until changed explicitly, or until the end of the string.</p>
<p>This manual page outlines and demonstrates how they work.</p> <h3>How To Use Colors</h3>
<p>Cdk has the capability to display colors in almost every string type displayed in a Cdk widget.</p>
<p>Normally the color pairs are accessed via the COLOR_PAIR macro. You can still do this, but creating a string with multiple colors is tedious. That is why the color commands were created. Use <b>initCDKColor</b> to create up to 64 color pairs which you can refer to by number in strings.</p>
<p>The color settings are stored directly in the string. When the widget is created or activated, the string is converted to take advantage of any color commands in the string.</p>
<dl> 
<dt>•</dt> 
<dd>To turn on a color pair insert <i>&lt;/XX&gt;</i> into the string; where <i>XX</i> is a numeric value from 0 to the maximum color pair.</dd>
<dd>Color pair 0 is the standard default color pair for the screen.</dd> 
 
<dd>If you used <b>initCDKColor</b>, the maximum value for <i>XX</i> is 63 for terminals supporting 8 ANSI colors.</dd> 
 
<dd>If you created color pairs directly using <b>init_pair</b>, the maximum value for <i>XX</i> is implementation-dependent, e.g., 63 (for Unix systems) and 255 for ncurses.</dd> 
 
<dd>If the terminal does not support color, Cdk uses the <b>bold</b> attribute.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>To turn off a color pair use the format command &lt;!XX&gt; where <i>XX</i> is a numeric value from 0 to the maximum color pair.</dd>
</dl>
<p>The following example demonstrates the use of the color commands.</p>

<pre><i>----------------------------------------</i>
#include &lt;cdk/cdk.h&gt;
void main()
{
   CDKSCREEN	*cdkscreen;
   CDKLABEL	*demo;
   char		*mesg[4];
   cdkscreen = initCDKScreen (NULL);
   /* Start CDK Colors */
   initCDKColor();
   /* Set the labels up.		*/
   mesg[0] = &quot;&lt;/31&gt;This line should have a yellow foreground and a cyan background.&lt;!31&gt;&quot;;
   mesg[1] = &quot;&lt;/05&gt;This line should have a white  foreground and a blue background.&lt;!05&gt;&quot;;
   mesg[2] = &quot;&lt;/26&gt;This line should have a yellow foreground and a red  background.&lt;!26&gt;&quot;;
   mesg[3] = &quot;&lt;C&gt;This line should be set to whatever the screen default is.&quot;;
   /* Declare the labels.	*/
   demo	= newCDKLabel (cdkscreen, CENTER, CENTER, mesg, 4, TRUE, TRUE);
   /* Draw the label		*/
   drawCDKLabel (demo, TRUE);
   waitCDKLabel (demo, ' ');
   /* Clean up			*/
   destroyCDKLabel (demo);
   destroyCDKScreen (cdkscreen);
   endCDK();
   exit (0);
}</pre><p><br/>
<i>----------------------------------------</i>
</p><h3>How To Use Different Character Attributes</h3>
<p>Cdk also provides attribute commands which allow different character attributes to be displayed in a Cdk widget. To use a character attribute the format command is <i>&lt;/X&gt;</i> where <i>X</i> is one of several command characters. To turn a attribute off use the command <i>&lt;!X&gt;</i>. The following table outlines the command characters:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Command Character</b></td> <td>Character Attribute</td> </tr> <tr> <td>B</td> <td>Bold</td> </tr> <tr> <td>U</td> <td>Underline</td> </tr> <tr> <td>K</td> <td>Blink</td> </tr> <tr> <td>R</td> <td>Reverse</td> </tr> <tr> <td>S</td> <td>Standout</td> </tr> <tr> <td>D</td> <td>Dim</td> </tr> <tr> <td>N</td> <td>Normal</td> </tr>
</table>
<p>The following example demonstrates the use of character display attributes.</p>

<pre><i>----------------------------------------</i>
#include &lt;cdk/cdk.h&gt;
void main()
{
   CDKSCREEN    *cdkscreen;
   CDKLABEL     *demo;
   char         *mesg[4];
   cdkscreen = initCDKScreen (NULL);
   /* Start CDK Colors */
   initCDKColor();
   /* Set the labels up.  */
   mesg[0] = &quot;&lt;/B/31&gt;Bold text            yellow foreground / blue background.&lt;!31&gt;&quot;;
   mesg[1] = &quot;&lt;/U/05&gt;Underlined text      white  foreground / blue background.&lt;!05&gt;&quot;;
   mesg[2] = &quot;&lt;/K/26&gt;Blinking text        yellow foreground / red  background.&lt;!26&gt;&quot;;
   mesg[3] = &quot;&lt;C&gt;This line uses the screen default colors.&quot;;
   /* Declare the labels.  */
   demo = newCDKLabel (cdkscreen, CENTER, CENTER, mesg, 4, TRUE, TRUE);
   /* Draw the label */
   drawCDKLabel (demo, TRUE);
   waitCDKLabel (demo, ' ');
   /* Clean up */
   destroyCDKLabel (demo);
   destroyCDKScreen (cdkscreen);
   endCDK();
   exit (0);
}
<i>----------------------------------------</i>
</pre>
<p>Note that color commands and format commands can be mixed inside the same format marker. The above example underlines the label marker, which also sets color pair number 2.</p> <h3>How To Justify Strings</h3>
<p>Justification commands can left justify, right justify, or center a string of text. To use a justification format in a string the command &lt;X&gt; is used. The following table lists the format commands:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Command</b></td> <td>Action.</td> </tr> <tr> <td>&lt;L&gt;</td> <td>Left Justified. Default if not stated.</td> </tr> <tr> <td>&lt;C&gt;</td> <td>Centered text.</td> </tr> <tr> <td>&lt;R&gt;</td> <td>Right justified.</td> </tr> <tr> <td>&lt;I=X&gt;</td> <td>Indent the line X characters.</td> </tr> <tr> <td>&lt;B=X&gt;</td> <td>Bullet. X is the bullet string to use.</td> </tr> <tr> <td>&lt;F=X&gt;</td> <td>Links in a file where X is the filename. This works only with the viewer widget.</td> </tr>
</table>
<p>The following example demonstrates how to use the justification commands in a Cdk widget. <br/> <i>----------------------------------------</i> <br/>
</p>
<pre>#include &lt;cdk/cdk.h&gt;
void main()
{
   CDKSCREEN    *cdkscreen;
   CDKLABEL     *demo;
   char         *mesg[5];
   cdkscreen = initCDKScreen (NULL);
   /* Start CDK Colors */
   initCDKColor();
   /* Set the labels up.  */
   mesg[0] = &quot;&lt;R&gt;&lt;/B/31&gt;This line should have a yellow foreground and a blue background.&lt;!31&gt;&quot;;
   mesg[1] = &quot;&lt;/U/05&gt;This line should have a white  foreground and a blue background.&lt;!05&gt;&quot;;
   mesg[2] = &quot;&lt;B=+&gt;This is a bullet.&quot;;
   mesg[3] = &quot;&lt;I=10&gt;This is indented 10 characters.&quot;;
   mesg[4] = &quot;&lt;C&gt;This line should be set to whatever the screen default is.&quot;;
   /* Declare the labels.  */
   demo = newCDKLabel (cdkscreen, CENTER, CENTER, mesg, 5, TRUE, TRUE);
   /* Draw the label */
   drawCDKLabel (demo, TRUE);
   waitCDKLabel (demo, ' ');
   /* Clean up */
   destroyCDKLabel (demo);
   destroyCDKScreen (cdkscreen);
   endCDK();
   exit (0);
}</pre><p><br/>
<i>----------------------------------------</i>
</p><p>The bullet format command can take either a single character or a string. The bullet in the above example would look like</p>
<p><i>+</i> This is a bullet.</p><p>but if we were to use the following command instead</p><p>&lt;B=***&gt;This is a bullet.</p><p>it would look like</p><p><i>***</i> This is a bullet.</p>
<p>A format command must be at the beginning of the string.</p> <h3>How To Use Special Drawing Characters</h3>
<p>Cdk has a set of special drawing characters which can be inserted into any ASCII file. These characters are encoded using the format command “&lt;#<i>XX</i>&gt;” where <i>XX</i> is a two-character name. The <b>char2Chtype</b> and <b>chtype2String</b> functions provide conversion to/from curses <b>chtype</b> data (see <b><a href="/docs/linux/man/3-cdk_util/">cdk_util</a></b>(3)).</p>
<p>The following table lists the supported special character commands.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Special_Character</b></td> <td>Character</td> </tr> <tr> <td>&lt;#UL&gt;</td> <td>Upper Left Corner</td> </tr> <tr> <td>&lt;#UR&gt;</td> <td>Upper Right Corner</td> </tr> <tr> <td>&lt;#LL&gt;</td> <td>Lower Left Corner</td> </tr> <tr style="border-bottom-style: double;"> <td>&lt;#LR&gt;</td> <td>Lower Right Corner</td> </tr> <tr> <td>&lt;#LT&gt;</td> <td>Left Tee</td> </tr> <tr> <td>&lt;#RT&gt;</td> <td>Right Tee</td> </tr> <tr> <td>&lt;#TT&gt;</td> <td>Top Tee</td> </tr> <tr style="border-bottom-style: double;"> <td>&lt;#BT&gt;</td> <td>Bottom Tee</td> </tr> <tr> <td>&lt;#HL&gt;</td> <td>Horizontal Line</td> </tr> <tr style="border-bottom-style: double;"> <td>&lt;#VL&gt;</td> <td>Vertical Line</td> </tr> <tr> <td>&lt;#PL&gt;</td> <td>Plus Sign</td> </tr> <tr> <td>&lt;#PM&gt;</td> <td>Plus or Minus Sign</td> </tr> <tr> <td>&lt;#DG&gt;</td> <td>Degree Sign</td> </tr> <tr> <td>&lt;#CB&gt;</td> <td>Checker Board</td> </tr> <tr> <td>&lt;#DI&gt;</td> <td>Diamond</td> </tr> <tr> <td>&lt;#BU&gt;</td> <td>Bullet</td> </tr> <tr> <td>&lt;#S1&gt;</td> <td>Scan line 1</td> </tr> <tr style="border-bottom-style: double;"> <td>&lt;#S9&gt;</td> <td>Scan line 9</td> </tr> <tr> <td>&lt;#LA&gt;</td> <td>Left Arrow</td> </tr> <tr> <td>&lt;#RA&gt;</td> <td>Right Arrow</td> </tr> <tr> <td>&lt;#UA&gt;</td> <td>Up Arrow</td> </tr> <tr> <td>&lt;#DA&gt;</td> <td>Down Arrow</td> </tr>
</table>
<p>The character formats can be repeated using an optional numeric repeat value. To repeat a character add the repeat count within parentheses to the end of the character format. The following example draws 10 horizontal-line characters:</p>
<p>&lt;#HL(10)&gt;</p>
<p>The following example draws a box within a label window: <br/> <i>----------------------------------------</i> <br/>
</p>
<pre>#include &lt;cdk/cdk.h&gt;
void main()
{
   /* Declare variables.  */
   CDKSCREEN    *cdkscreen;
   CDKLABEL     *demo;
   char         *mesg[4];
   cdkscreen = initCDKScreen (NULL);
   /* Start CDK Colors */
   initCDKColor();
   /* Set the labels up.  */
   mesg[0] = &quot;&lt;C&gt;&lt;#UL&gt;&lt;#HL(26)&gt;&lt;#UR&gt;&quot;;
   mesg[1] = &quot;&lt;C&gt;&lt;#VL&gt;&lt;/R&gt;This text should be boxed.&lt;!R&gt;&lt;#VL&gt;&quot;;
   mesg[2] = &quot;&lt;C&gt;&lt;#LL&gt;&lt;#HL(26)&gt;&lt;#LR&gt;&quot;;
   mesg[3] = &quot;&lt;C&gt;While this is not.&quot;;
   /* Declare the labels.  */
   demo = newCDKLabel (cdkscreen, CENTER, CENTER, mesg, 4, TRUE, TRUE);
   /* Is the label NULL???  */
   if (demo == (CDKLABEL *)NULL)
   {
      /* Clean up the memory.  */
      destroyCDKScreen (cdkscreen);
      /* End curses...  */
      endCDK();
      /* Spit out a message.  */
      printf (&quot;Oops. Can't seem to create the label. Is the window too small?\n&quot;);
      exit (1);
   }
   /* Draw the CDK screen.  */
   refreshCDKScreen (cdkscreen);
   waitCDKLabel (demo, ' ');
   /* Clean up */
   destroyCDKLabel (demo);
   destroyCDKScreen (cdkscreen);
   endCDK();
   exit (0);
}</pre><p><br/>
<i>----------------------------------------</i>
</p><p>Notice that drawn text can also be justified.</p> <h3>Edit/Display Type Codes (EDisplayType)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Display_Type</b></td> <td>Result</td> </tr> <tr> <td>vCHAR</td> <td>Only accepts alphabetic characters.</td> </tr> <tr> <td>vLCHAR</td> <td>Only accepts alphabetic characters. Maps the character to lower case when a character has been accepted.</td> </tr> <tr> <td>vUCHAR</td> <td>Only accepts alphabetic characters. Maps the character to upper case when a character has been accepted.</td> </tr> <tr> <td>vHCHAR</td> <td>Only accepts alphabetic characters. Displays a period (<i>.</i>) when a character has been accepted.</td> </tr> <tr> <td>vUHCHAR</td> <td>Only accepts alphabetic characters. Displays a period (<i>.</i>) and maps the character to upper case when a character has been accepted.</td> </tr> <tr> <td>vLHCHAR</td> <td>Only accepts alphabetic characters. Displays a period (<i>.</i>) and maps the character to lower case when a character has been accepted.</td> </tr> <tr> <td>vINT</td> <td>Only accepts numeric characters.</td> </tr> <tr> <td>vHINT</td> <td>Only accepts numeric characters. Displays a period (<i>.</i>) when a character has been accepted.</td> </tr> <tr> <td>vMIXED</td> <td>Accepts any character types.</td> </tr> <tr> <td>vLMIXED</td> <td>Accepts any character types. Maps the character to lower case when an alphabetic character has been accepted.</td> </tr> <tr> <td>vUMIXED</td> <td>Accepts any character types. Maps the character to upper case when an alphabetic character has been accepted.</td> </tr> <tr> <td>vHMIXED</td> <td>Accepts any character types. Displays a period (<i>.</i>) when a character has been accepted.</td> </tr> <tr> <td>vLHMIXED</td> <td>Accepts any character types. Displays a period (<i>.</i>) and maps the character to lower case when a character has been accepted.</td> </tr> <tr> <td>vUHMIXED</td> <td>Accepts any character types. Displays a period (<i>.</i>) and maps the character to upper case when a character has been accepted.</td> </tr> <tr> <td>vVIEWONLY</td> <td>Uneditable field.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3), <b><a href="/docs/linux/man/3-cdk_util/">cdk_util</a></b>(3)</p>
