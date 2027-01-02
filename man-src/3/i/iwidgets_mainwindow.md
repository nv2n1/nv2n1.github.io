---
title: "iwidgets_mainwindow(3)"
name: "iwidgets_mainwindow"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_mainwindow/"
description: "iwidgets::mainwindow – Create and manipulate a mainwindow widget"
---

<p>iwidgets::mainwindow – Create and manipulate a mainwindow widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::mainwindow pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Mainwindow</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>background  cursor               disabledForeground  font</b>
<b>foreground  highlightBackground  highlightColor      highlightThickness</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>balloonBackground</b>	<b>balloonDelay1</b>	<b>balloonDelay2</b>	<b>ballonFont</b>
<b>balloonForeground</b></pre>
<p>See the &quot;toolbar&quot; manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>title</b> </pre>
<p>See the &quot;Toplevel&quot; manual entry for details on the above inherited options.</p>

<pre><b>height</b>	<b>master</b>	<b>modality</b>	<b>padX</b>
<b>padY</b>	<b>width</b></pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited options.</p>
 <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>helpLine</b>
Class:	<b>HelpLine</b>
Command-Line Switch:	<b>-helpline</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the help line. The value may be given in any of the forms acceptable to Tk_GetBoolean. The default is yes.</dd>
</dl>

<pre>Name:	<b>menuBarBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-menubarbackground</b></pre>
<dl> 
 
<dd>Specifies the normal background color for the menubar.</dd>
</dl>

<pre>Name:	<b>menuBarFont</b>
Class:	<b>Font</b>
Command-Line Switch:	<b>-menubarfont</b></pre>
<dl> 
 
<dd>Specifies the font to use when drawing text inside the menubar.</dd>
</dl>

<pre>Name:	<b>menuBarForeround</b>
Class:	<b>Foreground</b>
Command-Line Switch:	<b>-menubarforeground</b></pre>
<dl> 
 
<dd>Specifies the normal foreground color for the menubar.</dd>
</dl>

<pre>Name:	<b>statusLine</b>
Class:	<b>StatusLine</b>
Command-Line Switch:	<b>-statusline</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the status line. The value may be given in any of the forms acceptable to Tk_GetBoolean. The default is yes.</dd>
</dl>

<pre>Name:	<b>toolBarBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-toolbarbackground</b></pre>
<dl> 
 
<dd>Specifies the normal background color for the toolbar.</dd>
</dl>

<pre>Name:	<b>toolBarFont</b>
Class:	<b>Font</b>
Command-Line Switch:	<b>-toolbarfont</b></pre>
<dl> 
 
<dd>Specifies the font to use when drawing text inside the toolbar.</dd>
</dl>

<pre>Name:	<b>toolBarForeround</b>
Class:	<b>Foreground</b>
Command-Line Switch:	<b>-toolbarforeground</b></pre>
<dl> 
 
<dd>Specifies the normal foreground color for the toolbar.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::mainwindow</b> command creates a mainwindow shell which contains a menubar, toolbar, mousebar, childsite, status line, and help line. Each item may be filled and configured to suit individual needs.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::mainwindow</b> command create a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for mainwindow widgets:</p> <h2>INHERITED METHODS</h2>
<pre><b>activate</b>	<b>center</b>	<b>deactivate</b></pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::mainwindow</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Returns the pathname of the child site widget.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::mainwindow</b> command.</dd> 
<dt><i>pathName </i><b>menubar</b> ?<i>args</i>?</dt> 
<dd>The <b>menubar</b> method provides access to the menubar. Invoked with no arguments it returns the pathname of the menubar. With arguments, they are evaluated against the menubar which in effect provides access to the entire API of the menubar. See the &quot;menubar&quot; manual entry for details on the commands available in the menubar.</dd> 
<dt><i>pathName </i><b>mousebar</b> ?<i>args</i>?</dt> 
<dd>The <b>mousebar</b> method provides access to the mousebar which is a vertical toolbar. Invoked with no arguments it returns the pathname of the mousebar. With arguments, they are evaluated against the mousebar which in effect provides access to the entire API of the underlying toolbar. See the &quot;toolbar&quot; manual entry for details on the commands available in the mousebar.</dd> 
<dt><i>pathName </i><b>msgd</b> ?<i>args</i>?</dt> 
<dd>The <b>msgd</b> method provides access to the messagedialog contained in the mainwindow. Invoked with no arguments it returns the pathname of the messagedialog. With arguments, they are evaluated against the messagedialog which in effect provides access to the entire API of the messagedialog. See the &quot;messagedialog&quot; manual entry for details on the commands available in the messagedialog.</dd> 
<dt><i>pathName </i><b>toolbar</b> ?<i>args</i>?</dt> 
<dd>The <b>toolbar</b> method provides access to the toolbar. Invoked with no arguments it returns the pathname of the toolbar. With arguments, they are evaluated against the toolbar which in effect provides access to the entire API of the toolbar. See the &quot;toolbar&quot; manual entry for details on the commands available in the toolbar.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>help</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The help component provides a location for displaying any help strings provided in the menubar, toolbar, or mousebar. See the &quot;label&quot; widget manual entry for details on the help component item.</dd>
</dl>

<pre>Name:	<b>menubar</b>
Class:	<b>Menubar</b></pre>
<dl> 
 
<dd>The menubar component is the menubar located at the top of the window. See the &quot;menubar&quot; widget manual entry for details on the menubar component item.</dd>
</dl>

<pre>Name:	<b>mousebar</b>
Class:	<b>Toolbar</b></pre>
<dl> 
 
<dd>The mousebar component is the vertical toolbar located on the right side of the window. See the &quot;toolbar&quot; widget manual entry for details on the mousebar component item.</dd>
</dl>

<pre>Name:	<b>msgd</b>
Class:	<b>Messagedialog</b></pre>
<dl> 
 
<dd>The msgd component is a messagedialog which may be reconfigured as needed and used repeatedly throughout the application. See the &quot;messagedialog&quot; widget manual entry for details on the messagedialog component item.</dd>
</dl>

<pre>Name:	<b>status</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The status component provides a location for displaying application status information. See the &quot;label&quot; widget manual entry for details on the status component item.</dd>
</dl>

<pre>Name:	<b>toolbar</b>
Class:	<b>Toolbar</b></pre>
<dl> 
 
<dd>The toolbar component is the horizontal toolbar located on the top of the window. See the &quot;toolbar&quot; widget manual entry for details on the toolbar component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::mainwindow .mw
 #
 # Add a File menubutton
 #
 .mw menubar add menubutton file -text &quot;File&quot; -underline 0 -padx 8 -pady 2 \
    -menu {options -tearoff no
	   command new -label &quot;New&quot; -underline 0 \
	       -helpstr &quot;Create a new file&quot;
	   command open -label &quot;Open ...&quot; -underline 0 \
	       -helpstr &quot;Open an existing file&quot;
	   command save -label &quot;Save&quot; -underline 0 \
	       -helpstr &quot;Save the current file&quot;
	   command saveas -label &quot;Save As ...&quot; -underline 5 \
	       -helpstr &quot;Save the file as a differnet name&quot;
	   command print -label &quot;Print&quot; -underline 0 \
	       -helpstr &quot;Print the file&quot;
           separator sep1
	   command close -label &quot;Close&quot; -underline 0 \
	       -helpstr &quot;Close the file&quot;
	   separator sep2
	   command exit -label &quot;Exit&quot; -underline 1 \
	       -helpstr &quot;Exit this application&quot; 
    }
 #
 # Install a scrolledtext widget in the childsite.
 #
 iwidgets::scrolledtext [.mw childsite].st
 pack [.mw childsite].st -fill both -expand yes
 #
 # Activate the main window.
 #
 .mw activate</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts <br/>
</p>
<p>John A. Tucker</p> <h2>KEYWORDS</h2>
<p>mainwindow, shell, widget</p>
