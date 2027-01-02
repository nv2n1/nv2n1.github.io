---
title: "iwidgets_menubar(3)"
name: "iwidgets_menubar"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_menubar/"
description: "iwidgets::menubar – Create and manipulate menubar menu widgets"
---

<p>iwidgets::menubar – Create and manipulate menubar menu widgets</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::menubar pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Menubar</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground      activeBorderWidth     activeForeground</b>
<b>anchor                background            borderWidth</b>
<b>cursor                disabledForeground    font</b>
<b>foreground            highlightBackground   hightlightColor </b>
<b>highligthThickness    justify               relief</b>
<b>padX                  padY                  wrapLength</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>helpVariable</b>
Class:	<b>HelpVariable</b>
Command-Line Switch:	<b>-helpvariable</b></pre>
<dl> 
 
<dd>Specifies the global variable to update whenever the mouse is in motion over a menu entry. This global variable is updated with the current value of the active menu entry's <b>helpStr</b>. Other widgets can &quot;watch&quot; this variable with the trace command, or as is the case with entry or label widgets, they can set their <b>textVariable</b> to the same global variable. This allows for a simple implementation of a help status bar. Whenever the mouse leaves a menu entry, the helpVariable is set to the empty string {}. The mainwindow(1) associates its helpstatus and its menubar in this fashion.</dd>
</dl>

<pre>Name:	<b>menuButtons</b>
Class:	<b>MenuButtons</b>
Command-Line Switch:	<b>-menubuttons</b></pre>
<dl> 
 
<dd>The menuButton option is a string which specifies the arrangement of menubuttons on the menubar frame. Each menubutton entry is delimited by the newline character.</dd> 
 
<dd> <pre>iwidgets::menubar .mb -menubuttons {
	menubutton file -text File
	menubutton edit -text Edit
	menubutton options -text Options
}</pre> </dd> 
 
<dd>specifies that three menubuttons will be added to the menubar (file, edit, options). Each entry is translated into an add command call.</dd> 
 
<dd>The <b>menuButtons</b> option can accept embedded variables, commands, and backslash quoting. Embedded variables and commands must be enclosed in curly braces ({}) to ensure proper parsing of the substituted values.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::menubar</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a <b>menubar</b> menu widget. Additional options, described above may be specified on the command line or in the option database to configure aspects of the menubar such as its colors and font. The <b>iwidgets::menubar</b> command returns its <i>pathName</i> argument. At the time this command is invoked, there must not exist a window named pathName, but pathName's parent must exist.</p>
<p>A <b>menubar</b> is a widget that simplifies the task of creating menu hierarchies. It encapsulates a <b>frame</b> widget, as well as <b>menubuttons</b>, <b>menus</b>, and menu <b>entries</b>. The menubar allows menus to be specified and referenced in a more consistent manner than using Tk to build menus directly.</p>
<p><b>Menubar</b> allows a menu tree to be expressed in a hierachical &quot;language&quot;. The <b>menubar</b> accepts a <b>menuButtons</b> option that allows a list of menubuttons to be added to the menubar. In turn, each menubutton accepts a <b>menu</b> option that specifies a list of menu entries to be added to the menubutton's menu. Cascade entries also accept the <b>menu</b> option for specifying a list of menu entries to be added to the cascade's menu.</p>
<p>Additionally, the menubar allows each component of the menubar system to be referenced by a simple <i>menuPathName</i> syntax. The menubar also extends the set of options for menu entries to include a <b>helpStr</b> option.</p> <h2>MENU PATH NAMES</h2>
<p>A <i>menuPathName</i> is a series of component names separated by the `.' character. Each menubar component can be referenced via these <i>menuPathNames</i>. <i>menuPathNames</i> are similar to widget pathNames in Tk. Some correspond directly to a widget pathName (components of type <b>menu</b> or <b>menubutton</b>), others correspond to a menu entry type. Every widget and entry in a menubar can be referenced with the <i>menuPathName</i> naming convention. A menubar can have four types of components:</p>
<dl> 
 
<dd><b>frame</b>. A menubar holds exactly one frame which manages menubuttons. The frame is always signified by the `.' character as the path name.</dd> 
 
<dd><b>menubutton</b>. A menubutton corresponds directly to a Tk menubutton. See menubutton(n).</dd> 
 
<dd><b>menu</b>. A menu is attached to a menubutton and corresponds directly to Tk's menu widget. A menu is always signified by the <i>menuPathName</i> ending with the keyword <b>menu</b>. See menu(n).</dd> 
 
<dd><b>entry</b>. An entry corresponds directly to Tk's menu widget entries. Menus consist of a column of one line entries. Entries may be of type: <b>command</b>, <b>checkbutton</b>, <b>radiobutton</b>, <b>separator</b>, or <b>cascade</b>. For a complete description of these types see the discussion on <b>ENTRIES</b> in menu(n).</dd>
</dl>
<p>The suffix of a <i>menuPathName</i> may have the form of:</p>
<dl> 
<dt><i>tkWidgetName</i></dt> 
<dd>Specifies the name of the component, either a <b>frame</b>, <b>menubutton</b>, <b>menu</b>, or an <b>entry</b>. This is the normal naming of widgets. For example, .file references a <b>menubutton</b> named <i>file</i>.</dd>
</dl>
<p>The <i>menuPathName</i> is a series of segment names, each separated by the '.' character. Segment names may be one of the following forms:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the index of the the component. For menubuttons, 0 corresponds to the left-most menubutton of the menu bar frame. As an example, <i>.1</i> would correspond to the second menubutton on the menu bar frame.</dd>
<dd>For entries, 0 corresponds to the top-most entry of the menu. For example, .file.0 would correspond to the first entry on the menu attached to the menubutton named <i>file</i>.</dd></dl>
<dl> 
<dt><b>end</b></dt> 
<dd>Specifes the last component. For menubuttons, it specifies the right-most entry of the menu bar frame. For menu entries, it specifies the bottom-most entry of the menu.</dd> 
<dt><b>last</b></dt> 
<dd>Same as end.</dd>
</dl>
<p>Finally, menu components always end with the <b>menu</b> keyword. These components are automatically created via the -menu option on menubuttons and cascades or via the <b>add</b> or <b>insert</b> commands.</p>
<dl> 
<dt><b>menu</b></dt> 
<dd>Specifes the menu pane that is associated with the given menubutton prefix. For example, <i>.file.menu</i> specifies the menu pane attached to the <i>.file</i> menubutton.</dd>
</dl>
<p>For example, the path <i>.file.new</i> specifies the entry named new on the menu associated with the file menubutton located on the menu bar. The path <i>.file.menu</i> specifies the menu pane associated with the menubutton <i>.file</i>. The path <i>.last</i> specifies the last menu on the menu bar. The path <i>.0.last</i> would specify the first menu (file) and the last entry on that menu (quit), yielding <i>.file.quit</i>.</p>
<p>As a restriction, the last name segment of <i>menuPathName</i> cannot be one of the keywords last, menu, end, nor may it be a numeric value (integer).</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<p>The <b>iwidgets::menubar</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>option</i> and the <i>arg</i>s determine the exact behavior of the command.</p>
<p>In addition, many of the widget commands for menubar take as one argument a path name to a menu component. These path names are called <i>menuPathName</i>s. See the discussion on <b>MENUBAR PATH NAMES</b> above.</p>
<p>The following commands are possible for menubar widgets:</p>
<dl> 
<dt><i>pathName</i> <b>add</b> <i>type</i> <i>menuPathName</i> ?<i>option value option value</i>?</dt> 
<dd>Adds either a menu to the menu bar or a menu entry to a menu pane.</dd>
<dd>If additional arguments are present, they specify <i>option</i>s available to component type <b>entry</b>. See the man pages for <b>menu</b>(1) in the section on <b>ENTRIES</b>. <p>If <i>type</i> is one of <b>cascade</b>, <b>checkbutton</b>, <b>command</b>, <b>radiobutton</b>, or <b>separator</b> it adds a new entry to the bottom of the menu denoted by the prefix of <i>menuPathName</i>. If additonal arguments are present, they specify options available to menu <b>entry</b> widgets. In addition, the <b>helpStr</b> option is added by the menubar widget to all components of type entry.</p> </dd></dl> <dl> 
<dt><b>-helpstr</b> <i>value</i></dt> 
<dd>Specifes the string to associate with the entry. When the mouse moves over the associated entry, the variable denoted by <b>helpVariable</b> is set. Another widget can bind to the helpVariable and thus display status help.</dd>
<dd>If the type of the component added is <b>menubutton</b> or <b>cascade</b>, a menubutton or cascade is added to the menubar. If additional arguments are present, they specify options available to menubutton or cascade widgets. In addition, the <b>menu</b> option is added by the menubar widget to all menubutton and cascade widgets.</dd></dl> <dl> 
<dt><b>-menu</b> <i>menuSpec</i></dt> 
<dd>This is only valid for <i>menuPathName</i>s of type <b>menubutton</b> or <b>cascade</b>. Specifes an option set and/or a set of entries to place on a menu and associate with the menubutton or cascade. The <b>option</b> keyword allows the menu widget to be configured. Each item in the <i>menuSpec</i> is treated as add commands (each with the possibility of having other -menu options). In this way a menu can be recursively built.</dd>
<dd>The last segment of <i>menuPathName</i> cannot be one of the keywords <b>last</b>, <b>menu</b>, <b>end</b>. Additionally, it may not be a <i>number</i>. However the <i>menuPathName</i> may be referenced in this manner (see discussion of <b>COMPONENT PATH NAMES</b>).</dd> 
 
<dd>Note that the same curly brace quoting rules apply to <b>-menu</b> option strings as did to <b>-menubuttons</b> option strings. See the earlier discussion on <b>umenubuttons</b> in the &quot;<b>WIDGET-SPECIFIC OPTIONS</b>&quot; section.</dd></dl> <dl> 
<dt><i>pathName</i> <b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>options</i> <i>value</i> <i>option</i> <i>value</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <b>pathName</b> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no value, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no option is specified). If one or more option-value pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string.</dd> 
<dt><i>pathName</i> <b>delete</b> <i>menuPathName</i> ?<i>menuPathName2</i>?</dt> 
<dd>If <i>menuPathName</i> is of component type <b>Menubutton</b> or <b>Menu</b>, delete operates on menus. If <i>menuPathName</i> is of component type <b>Entry</b>, delete operates on menu entries. <p>This command deletes all components between <i>menuPathName</i> and <i>menuPathName2</i> inclusive. If <i>menuPathName2</i> is omitted then it defaults to <i>menuPathName</i>. Returns an empty string.</p> <p>If <i>menuPathName</i> is of type menubar, then all menus and the menu bar frame will be destroyed. In this case <i>menuPathName2</i> is ignored.</p> </dd> 
<dt><i>pathName</i> <b>index</b> <i>menuPathName</i></dt> 
<dd>If <i>menuPathName</i> is of type menubutton or menu, it returns the position of the menu/menubutton on the menubar frame. <p>If <i>menuPathName</i> is of type <b>command</b>, <b>separator</b>, <b>radiobutton</b>, <b>checkbutton</b>, or <b>cascade</b>, it returns the menu widget's numerical index for the entry corresponding to <i>menuPathName</i>. If path is not found or the path is equal to &quot;.&quot;, a value of -1 is returned.</p> </dd> 
<dt><i>pathName</i> <b>insert</b> <i>menuPathName</i> <i>type</i> <i>name</i> ?<i>option</i> <i>value</i>?</dt> 
<dd>Insert a new component named name before the component specified by <i>menuPathName</i>.</dd>
<dd>If <i>menuPathName</i> is of type <b>Menubutton</b> or <b>Menu</b>, the new component inserted is of type <b>Menu</b> and given the name name. In this case valid <i>option</i> <i>value</i> pairs are those accepted by menubuttons.</dd> 
 
<dd>If <i>menuPathName</i> is of type <b>Entry</b>, the new component inserted is of type <b>entry</b> and given the name <i>name</i>. In this case, valid <i>option</i> <i>value</i> pairs are those accepted by menu entries. <i>Name</i> cannot be one of the keywords <b>last</b>, <b>menu</b>, <b>end</b>. Additionally, it may not be a number. However the <i>menuPathName</i> may be referenced in this manner (see discussion of <b>COMPONENT PATH NAMES</b>).</dd></dl>
<dl> 
<dt><i>pathName</i> <b>invoke</b> <i>menuPathName</i></dt> 
<dd>Invoke the action of the menu entry denoted by <i>menuPathName</i>. See the sections on the individual entries in the menu(1) man pages. If the menu entry is disabled then nothing happens. If the entry has a command associated with it then the result of that command is returned as the result of the <b>invoke</b> widget command. Otherwise the result is an empty string. <p>If <i>menuPathName</i> is not a menu entry, an error is issued.</p> </dd> 
<dt><i>pathName</i> <b>menucget</b> <i>menuPathName</i> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. The component type of <i>menuPathName</i> determines the valid available options.</dd> 
<dt><i>pathName</i> <b>menuconfigure</b> <i>menuPathName</i> ?<i>option</i> <i>value</i>?</dt> 
<dd>Query or modify the configuration options of the componet of the menubar specified by <i>menuPathName</i>. If no <i>option</i> is specified, returns a list describing all of the available options for <i>menuPathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no value, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no option is specified). If one or more option-value pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. The component type of <i>menuPathName</i> determines the valid available options.</dd> 
<dt><i>pathName</i> <b>path</b> ?<i>mode</i>? <i>pattern</i></dt> 
<dd>Returns a fully formed <i>menuPathName</i> that matches <i>pattern</i>. If no match is found it returns -1. The <i>mode</i> argument indicates how the search is to be matched against <i>pattern</i> and it must have one of the following values:</dd>
</dl> <dl> 
<dt><b>-glob</b></dt> 
<dd>Pattern is a glob-style pattern which is matched against each component path using the same rules as the string match command.</dd> 
<dt><b>-regexp</b></dt> 
<dd>Pattern is treated as a regular expression and matched against each component of the <i>menuPathName</i> using the same rules as the regexp command. The default mode is -glob.</dd>
</dl> <dl> 
<dt><i>pathName</i> <b>type</b> <i>menuPathName</i></dt> 
<dd>Returns the type of the component specified by <i>menuPathName</i>. For menu entries, this is the type argument passed to the <b>add</b>/<b>insert</b> widget command when the entry was created, such as <b>command</b> or <b>separator</b>. Othewise it is either a <b>menubutton</b> or a <b>menu</b>.</dd> 
<dt><i>pathName</i> <b>yposition</b> <i>menuPathName</i></dt> 
<dd>Returns a decimal string giving the y-coordinate within the menu window of the topmost pixel in the entry specified by <i>menuPathName</i>. If the <i>menuPathName</i> is not an entry, an error is issued.</dd>
</dl> <h2>EXAMPLE ONE: USING GRAMMAR</h2>
<p>The following example creates a menubar with &quot;File&quot;, &quot;Edit&quot;, &quot;Options&quot; menubuttons. Each of these menubuttons has an associated menu. In turn the File menu has menu entries, as well as the Edit menu and the Options menu. The Options menu is a tearoff menu with selectColor (for radiobuttons) set to blue. In addition, the Options menu has a cascade titled More, with several menu entries attached to it as well. An entry widget is provided to display help status.</p> <pre>package require Iwidgets 4.0
iwidgets::menubar .mb -helpvariable helpVar -menubuttons {
    menubutton file -text File -menu {
        options -tearoff false
        command new -label New \
            -helpstr &quot;Open new document&quot; \
            -command {puts NEW}
        command close -label Close \
            -helpstr &quot;Close current document&quot; \
            -command {puts CLOSE}
        separator sep1
        command exit -label Exit -command {exit} \
            -helpstr &quot;Exit application&quot;
    }
    menubutton edit -text Edit -menu {
        options -tearoff false
        command undo -label Undo -underline 0 \
            -helpstr &quot;Undo last command&quot; \
            -command {puts UNDO}
        separator sep2
        command cut -label Cut -underline 1 \
            -helpstr &quot;Cut selection to clipboard&quot; \
            -command {puts CUT}
        command copy -label Copy -underline 1 \
            -helpstr &quot;Copy selection to clipboard&quot; \
            -command {puts COPY}
        command paste -label Paste -underline 0 \
            -helpstr &quot;Paste clipboard contents&quot; \
            -command {puts PASTE}
    }
    menubutton options -text Options -menu {
        options -tearoff false -selectcolor blue
        radiobutton byName -variable viewMode \
            -value NAME -label &quot;by Name&quot; \
            -helpstr &quot;View files by name order&quot; \
            -command {puts NAME}
        radiobutton byDate -variable viewMode \
            -value DATE -label &quot;by Date&quot; \
            -helpstr &quot;View files by date order&quot; \
            -command {puts DATE}
        cascade prefs -label Preferences -menu {
            command colors -label Colors... \
                -helpstr &quot;Change text colors&quot; \
                -command {puts COLORS}
            command fonts -label Fonts... \
                -helpstr &quot;Change text font&quot; \
                -command {puts FONT}
        }
    }
}
frame .fr -width 300 -height 300
entry .ef -textvariable helpVar
pack .mb -anchor nw -fill x -expand yes
pack .fr -fill both -expand yes
pack .ef -anchor sw -fill x -expand yes</pre> <h2>EXAMPLE TWO: USING METHODS</h2>
<p>Alternatively the same menu could be created by using the add and configure methods:</p>

 <pre>
 package require Iwidgets 4.0
 iwidgets::menubar .mb
 .mb configure -menubuttons {
	menubutton file -text File -menu {
		command new -label New
		command close -label Close
		separator sep1
		command 	quit -label Quit
	}
	menubutton edit -text Edit
 }
 .mb add command .edit.undo -label Undo -underline 0
 .mb add separator .edit.sep2
 .mb add command .edit.cut -label Cut -underline 1
 .mb add command .edit.copy -label Copy -underline 1
 .mb add command .edit.paste -label Paste -underline 0
 .mb add menubutton .options -text Options -menu {
	radiobutton byName -variable viewMode \
		 -value NAME -label &quot;by Name&quot;
	radiobutton byDate -variable viewMode \
		 -value DATE -label &quot;by Date&quot;
}
 .mb add cascade .options.prefs -label Preferences -menu {
		command colors -label Colors...
		command fonts -label Fonts...
 }
 pack .mb -side left -anchor nw -fill x -expand yes</pre>  <h2>CAVEATS</h2>
<p>The <b>-menubuttons</b> option as well as the <b>-menu</b> option is evaluated by menubar with the <b>subst</b> command. The positive side of this is that the option string may contain variables, commands, and/or backslash substitutions. However, substitutions might expand into more than a single word. These expansions can be protected by enclosing candidate substitutions in curly braces ({}). This ensures, for example, a value for an option will still be treated as a single value and not multiple values. The following example illustrates this case:</p>
<dl> 
 
<dd> <pre>set fileMenuName &quot;File Menu&quot;
set var {}
iwidgets::menubar .mb -menubuttons {
	menubutton file -text {$fileMenuName}
	menubutton edit -text Edit -menu {
		checkbutton check \
			-label Check \
			-variable {[scope var]} \
			-onvalue 1 \
			-offvalue 0
	}
	menubutton options -text Options
}</pre> </dd> 
 
<dd>The variable <i>fileMenuName</i> will expand to &quot;File Menu&quot; when the <b>subst</b> command is used on the menubutton specification. In addition, the [<b>scope</b>...] command will expand to @scope :: var. By enclosing these inside {} they stay as a single value. Note that only {} work for this. [list...], &quot;&quot; etc. will not protect these from the subst command.</dd>
</dl> <h2>ACKNOWLEDGMENTS</h2>
<p>Bret Schumaker</p>
<dl> 
 
<dd>1994 - Early work on a menubar widget.</dd>
</dl>
<p>Mark Ulferts, Mark Harrison, John Sigler</p>
<dl> 
 
<dd>Invaluable feedback on grammar and usability of the menubar widget</dd>
</dl> <h2>AUTHOR</h2>
<p>Bill W. Scott</p> <h2>KEYWORDS</h2>
<p>frame, menu, menubutton, entries, help</p>
