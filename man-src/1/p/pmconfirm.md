---

title: "pmconfirm(1)"
name: "pmconfirm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmconfirm/"
description: "pmconfirm, pmmessage, pmquery – general purpose dialog box"
---

<p><b>pmconfirm</b>, <b>pmmessage</b>, <b>pmquery</b> - general purpose dialog box</p> <h2>SYNOPSIS</h2>
<p>pmconfirm [-c] [-b button-name] [-B default-button-name] [-t string] [-file filename] [-icon icontype] [-font font] [-header titlebar-string] [-useslider] [-noslider] [-noframe] [-exclusive]</p><p>pmmessage [-buttons label1[:value1][,label2[:value2][,...]]] [-center] [-nearmouse] [-default button] [-file filename] [-print] [-timeout sec] message...</p><p>pmquery [-input] [all above options...] [message...]</p><h2>DESCRIPTION</h2>
<p><b>pmquery</b> provides a command-line-option compatible implementation of the <b>xconfirm</b> and <b>xmessage</b> tools, using a look-and-feel that is consistent with <b>pmchart</b>. Several extensions to the functionality of the original tools have been made, in order to improve their specific utility for <b>pmchart</b>, but wherever possible the original semantics remain.</p>
<p><b>pmconfirm</b> displays a line of text for each <b>-t</b> option specified (or a file when the <b>-file</b> option is used), and a button for each <b>-b</b> option specified. When one of the buttons is pressed, the label of that button is written to <b>pmquery's</b> standard output. This provides a means of communication/feedback from within shell scripts and a means to display useful information to a user from an application.</p>
<p><b>pmmessage</b> displays a window containing a message from the command line, a file, or standard input. It additionally allows buttons to be associated with an exit status, and only optionally will write the label of the button to standard output.</p>
<p><b>pmquery</b> extends the above tools to additionally support limited user input, as free form text. In this <b>-input</b> mode, any text entered will be output when the default button is pressed. A default text can be entered using the same mechanisms as the other tools.</p>
<p>Command line options are available to specify font style, frame style, modality and one of several different icons to be presented for tailored visual feedback to the user.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c, <b>-center</b></b></dt> 
<dd>Center the window on the display.</dd> 
<dt><b>-nearmouse</b></dt> 
<dd>Pop up the window near the mouse cursor.</dd> 
<dt><b>-b <i>button-name</i></b></dt> 
<dd>Displays a button with the label <i>button-name</i>. If <i>button-name</i> is the empty string, the button in that position is not displayed. If no <b>-b</b> options are present, the default is a button with the label Continue. The exit status associated with <i>button-name</i> is zero.</dd> 
<dt><b>-B <i>button-name</i></b></dt> 
<dd>Displays a button with the label <i>button-name</i> and specifies it as the button to be activated when enter is pressed. The exit status associated with <i>button-name</i> is zero.</dd> 
<dt><b>-buttons <i>button,button,...</i></b></dt> 
<dd>This option will create one button for each comma-separated <i>button</i> option. Each <i>button</i> consists of a label optionally followed by a colon and an exit value. The exit value will be returned if that button is selected. The default exit value is 100 plus the button number. Buttons are numbered from the left starting with one.</dd> 
<dt><b>-default <i>label</i></b></dt> 
<dd>Defines the button with a matching <i>label</i> to be the default. If not specified there is no default. The corresponding resource is <b>defaultButton</b>. Pressing Return anywhere in the <i>xmessage</i> window will activate the default button. The default button has a wider border than the others.</dd> 
<dt><b>-t <i>message</i></b></dt> 
<dd>Displays message. Any number of strings can be listed on the command line (each must be preceded with the <b>-t</b> option).</dd> 
<dt><b>-file <i>filename</i></b></dt> 
<dd>Displays the file <i>filename.</i> All <b>-t</b> options will be ignored. A <i>filename</i> of `<i>-</i>' reads from standard input.</dd> 
<dt><b>-icon <i>icontype</i></b></dt> 
<dd>Displays the icon <i>icontype</i> where icontype is one of: <i>info</i>, <i>error</i>, <i>question</i>, <i>warning</i>, <i>critical</i>. <i>action</i> is also accepted as a synonym for <i>error</i> for backward compatibility. <b>pmquery</b> introduces the additional <i>archive</i> and <i>host</i> icon types as well as the original <b>xconfirm</b> types listed earlier.</dd> 
<dt><b>-font <i>fontname</i></b></dt> 
<dd>Use fontname as the font. This option is only available when using the X Window System.</dd> 
<dt><b>-header <i>string</i></b></dt> 
<dd>Use string as the window title.</dd> 
<dt><b>-print</b></dt> 
<dd>This causes the program to write the label of the button pressed to standard output. It is the default behaviour for <b>pmconfirm</b> and <b>pmquery</b>.</dd> 
<dt><b>-noprint</b></dt> 
<dd>This causes the program to not write the label of the button pressed to standard output. It is the default behaviour for <b>pmmessage</b>.</dd> 
<dt><b>-geometry <i>geometry-string</i></b></dt> 
<dd>This provides the tool with an X-compatible geometry string specification. This option is only available when using the X Window System.</dd> 
<dt><b>-useslider</b></dt> 
<dd>When displaying a file, always use a slider instead of determining automatically whether a slider is necessary.</dd> 
<dt><b>-noslider</b></dt> 
<dd>Do not create a slider, and clip text to the window size, instead of determining automatically whether a slider is necessary..</dd> 
<dt><b>-noframe</b></dt> 
<dd>Do not display a frame around the contents.</dd> 
<dt><b>-exclusive</b></dt> 
<dd>Grab the keyboard/pointer and do not allow further input until a button is pressed.</dd> 
<dt><b>-timeout <i>secs</i></b></dt> 
<dd>Exit with status 0 after <i>secs</i> seconds if the user has not clicked on a button yet. The corresponding resource is <b>timeout</b>.</dd> 
<dt><b>-?, <b>-h</b>, <b>-help</b></b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following shell script will display a window with an information icon, asking the user a yes or no question with &quot;Yes&quot; as the default.</p>

<pre> #! /bin/sh
 case `pmquery -t &quot;Really power down?&quot; -b No -B Yes -icon question
 in
   Yes) shutdown;;
   No) ;;
 esac</pre>
<p>A second example, which prompts for a hostname then starts a terminal with an ssh session connected to the requested host.</p>

<pre> #! /bin/sh
 host=`pmquery -input -icon host -b Cancel -B OK \
               -header &quot;Remote Terminal - Secure Shell&quot;
 [ &quot;$host&quot; = &quot;Cancel&quot; -o -z &quot;$host&quot; ] &amp;&amp; exit
 gnome-terminal -e &quot;ssh $host&quot;</pre> <h2>ENVIRONMENT</h2>
<p><b>pmquery</b> is an excellent choice of utility for the <b>PCP_XCONFIRM_PROG</b> Performance Co-Pilot configuration parameter (refer to <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) for details).</p>
<p>Note that <b>PCP_XCONFIRM_PROG</b> will be automatically set to <b>pmquery</b> inside tools like <b>pmchart</b>, unless <b>PCP_XCONFIRM_PROG</b> is already set in the environment.</p> <h2>EXIT STATUS</h2>
<p>If it detects an error, <b>pmquery</b> always returns 1, so this value should not be associated with a button. Unless <i>-button</i> option has not been used, the return code will be zero on success.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) and <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
