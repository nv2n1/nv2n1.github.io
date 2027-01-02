---
title: "menubar(3)"
name: "menubar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menubar/"
description: "menubar – Creates an instance of the menubar Class."
---

<p>menubar – Creates an instance of the <i>menubar</i> Class.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require Tk 8.6</p><p>package require menubar ?0.5.1?</p><p>menubar new ?options?</p><p>mBarInst define body</p><p>mBarInst install pathName body</p><p>mBarInst menu.configure option tag-settings ?option tag-settings ...?</p><p>mBarInst menu.namespace tag namespace</p><p>mBarInst menu.hide tag</p><p>mBarInst menu.show tag</p><p>mBarInst tag.add tag value</p><p>mBarInst tag.configure pathName tag ?option value ...option value?</p><p>mBarInst tag.cget pathName tag ?option?</p><p>mBarInst group.add tag label ?cmd? ?accel? ?sequence? ?state?</p><p>mBarInst group.delete tag label</p><p>mBarInst group.move direction tag label</p><p>mBarInst group.configure tag label ?option value ...option value?</p><p>mBarInst group.serialize tag</p><p>mBarInst group.deserialize tag stream</p><p>mBarInst notebook.addTabStore pathname</p><p>mBarInst notebook.deleteTabStore pathname</p><p>mBarInst notebook.setTabValue pathname tag</p><p>mBarInst notebook.restoreTabValues pathname</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>menubar new</b> ?options?</dt> 

</dl>
<p>Create and return a new instance of the menubar class. The menubar class encapsulates the definition, installation and dynamic behavior of a menubar. The class doesn't depend on a widget framework and therefore can be used with or without a framework (e.g. Bwidget, IWidget, Snit, etc.). Unlike other Tk widget commands, the menubar command doesn't have a <i>pathName</i> argument because menubars are handled by the window manager (i.e. wm) and not the application.</p> <h2>OPTIONS</h2>
<p>The following options can be passed to the <i>menubar new</i> command.</p>
<p>These options are inherited from the Tk menu command, their effect is platform specific.</p>
<dl> 
<dt><b></b><i>-activebackground</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-activebackground]</dt> 
 
<dt><b></b><i>-activeborderwidth</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-activeborderwidth]</dt> 
 
<dt><b></b><i>-activeforeground</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-activeforeground]</dt> 
 
<dt><b></b><i>-background</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-background]</dt> 
 
<dt><b></b><i>-borderwidth</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-borderwidth]</dt> 
 
<dt><b></b><i>-cursor</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-cursor]</dt> 
 
<dt><b></b><i>-disabledforeground</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-disabledforeground]</dt> 
 
<dt><b></b><i>-font</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-font]</dt> 
 
<dt><b></b><i>-foreground</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-foreground]</dt> 
 
<dt><b></b><i>-relief</i> [http://docs.activestate.com/activetcl/8.5/tcl/TkCmd/options.htm#M-relief]</dt> 

</dl> <h2>INTRODUCTION</h2>
<p>An instance of the menubar class provides methods for compiling a description of the menubar, configuring menu items and installing the menubar in toplevel windows.</p>
<p>A menubar can be thought of as a tree of cascading menus. Users define a menubar using a language that results in a human readable description of a menubar. The description of the menubar is then compiled by an instance of the menubar class after which it can be installed in one or more toplevel windows.</p>
<p>The menubar class provides many unique capabilities that are not found in other tcl/tk menubar implementation. Some of these are:</p>
<ul> <li>A tagging system that simplifies access to menu entries in the menu tree.</li> <li>Support for user defined tags that depend on the toplevel window context.</li> <li>A simplified and uniform interface for all callback commands.</li> <li>Namespace support for all callback commands so callback commands can be easily grouped into namespaces.</li> <li>Support for hiding and exposing menus on the menubar.</li> <li>A simplified method for creating radiobutton groups.</li> <li>Automatic management of state variables for checkbuttons and radiobuttons.</li> <li>Scope control for the state variables of checkbuttons and radiobuttons.</li> <li>Tear-off menu management that ensures only one tearoff menu is created.</li> <li>Support for dynamic menu extension to simplify the creation of recent document menus.</li> <li>Support for saving and restoring dynamic menu extensions.</li>
</ul> <h2>TERMINOLOGY</h2>
<dl> 
<dt>MENUBAR</dt> 
<dd>The visible rendering of a menubar in a toplevel window is a horizontally group of cascading Tk menus.</dd> 
<dt>MENU</dt> 
<dd>A menu is an ordered list of items that is rendered vertically. Menus are not visible until a user preforms some action (normally a &lt;ButtonPress-1&gt; event). A menu may contain any number of child menus that are rendered as cascading menus. Cascading menus are rendered next to the parent menu when they are activated.</dd> 
<dt>MENU ENTRY</dt> 
<dd>A menu contains an ordered list of items called entries. Menu entries have a type and the menubar class supports the following 6 entry types: <i>Command</i>, <i>Checkbutton</i>, <i>Radiobutton</i>, <i>Separator</i>, <i>Group</i> and <i>Menu</i>.</dd> 
<dt>ENTRY LABEL</dt> 
<dd>Each menu entry has a visible string that is called the entry label.</dd> 
<dt>TAG</dt> 
<dd>A tag is name that is normally used to referr to an item in a menu tree. A tag name is an alphanumeric character string that may include the underscore character. Menu tree tags are defined for all nodes and leafs in a menu tree. This provides a flat abstraction of the tree and simplifies item referencing in menubar methods. Without this abstraction it would be necessary to reference menu elements using a tree path which could change at run-time. The menubar class also has a method that can create a user defined tag. User defined tags store values that change based on the currently active toplevel window. User defined tags can be used to store widget pathnames use by callback code so that output can be routed to the appropriate toplevel window.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><i>mBarInst</i> <b>define</b> <i>body</i></dt> 
<dd>Compiles <i>body</i> into a tree of menu entries which define the visual layout of the menubar. The <i>body</i> argument describes the layout using the following syntax, where the elements of the syntax are described below. <p><i>body == definitions</i></p> </dd>
</dl> <pre>definitions    ::= { &lt;ignore&gt; | &lt;definition&gt; | &lt;definition&gt; &lt;definitions&gt; }
ignore         ::= { &lt;nl&gt; | &lt;white-space&gt; &lt;nl&gt; | # &lt;comment&gt; &lt;nl&gt; }
definition     ::= { &lt;command&gt; | &lt;checkbutton&gt; | &lt;radiobutton&gt; | &lt;separator&gt; | &lt;group&gt; | &lt;menu&gt; }
command        ::= &lt;label&gt; C &lt;tag&gt; &lt;nl&gt;
checkbutton    ::= &lt;label&gt; X&lt;scope&gt; { &lt;tag&gt; | &lt;tag&gt;+ } &lt;nl&gt;
radiobutton    ::= &lt;label&gt; R&lt;scope&gt; { &lt;tag&gt; | &lt;tag&gt;+ } &lt;nl&gt;
separator      ::= &lt;stext&gt; S &lt;tag&gt; &lt;nl&gt;
group          ::= &lt;dummy&gt; G &lt;tag&gt; &lt;nl&gt;
menu           ::= &lt;label&gt; { M:&lt;tag&gt; | M:&lt;tag&gt;+ } &lt;nl&gt; &lt;definitions&gt;
stext          ::= '--' | &lt;label&gt;
scope          ::= '' | '@' | '='
</pre> <dl> 
 
<dd><i> </i></dd>
</dl> <dl> 
<dt>C - Command</dt> 
<dd>The C type entry is the most common type of entry. This entry executes a command when it is invoked.</dd> 
<dt>X - Checkbutton</dt> 
<dd>A X type entry behaves much like a Tk checkbutton widget. When it is invoked it toggles back and forth between a selected and deselected states. The value of a checkbutton is a boolean (i.e. 1 or 0). By default all checkbuttons are deselected. If you want the checkbutton to be initially selected then include a trailing plus (+) with the tag name. See SCOPE CONTROL below for a description of the scope indicator.</dd> 
<dt>R - Radiobutton</dt> 
<dd>A R type menu entry behaves much like a Tk radiobutton widget. Each radiobutton entry is a member of a radiobutton group that controls the behavior of the radiobuttons in the group. All radiobuttons in a group are given the same tag name. In the example below Red, Green and Blue all have the same tag and are therefore all in the same radiobutton group. A trailing plus (+) on the tag name of a radiobutton entry will cause the entry to be the initially selected entry. See SCOPE CONTROL below for a description of the scope indicator.</dd> 
<dt>S - Separator</dt> 
<dd>A S type menu entry is an entry that is displayed either as a horizontal dividing line or a label. Separators are not active elements of a menu and have no associated behavior if they are invoked. If &lt;stext&gt; is two dashes (i.e. '--') then the separator will be displayed as a horizontal line otherwise &lt;stext&gt; will be displayed as a bold label surrounded by double dashes (e.g. &quot;-- &lt;stext&gt; --&quot;) with a lightgray background.</dd> 
<dt>G - Command Group</dt> 
<dd>The G type menu entry marks a location in the menu tree where entries can be dynamically added and removed. Menu extension can only occur at the end of a menu so G type entries must be the last item on a menu. A G	type entry is rendered as a separator line. The <i>group.&lt;xxx&gt;</i> sub-commands are used to manipulate command group entries.</dd> 
<dt>M - Menu</dt> 
<dd>An M type entry is used to define both menubar menus and cascading menus. Menu entries are the most complicated of the 6 menu types. A menu entry is composed of three list elements. The first element of the list is its label. The second element of the list is a composite string consisting of a type identifier (M) followed by an optional tag (beginning with a ':' separator) and finally an optional plus (+) which indicates that the menu is a tear-off menu. The final element of the list is a LIST VALUE.</dd>
</dl> <dl> 
<dt><i>mBarInst</i> <b>install</b> <i>pathName body</i></dt> 
<dd>The <i>install</i> method installs the menubar created with the <i>define</i> method into toplevel window <i>pathName</i>. The <i>body</i> argument of the command contains a tcl script which is used to initialize the installed menubar. Normally the tcl script will contain calls to various menubar methods to perform the initialization. The initialization code is only run once when the menubar is installed. The namespace in which the <i>install</i> method is executed becomes the default namespace for callback commands (see <i>menu.namespace</i> below for more details).</dd>
</dl> <h2>METHODS - MENU.XXX</h2>
<dl> 
<dt><i>mBarInst</i> <b>menu.configure</b> <i>option tag-settings ?option tag-settings ...?</i></dt> 
<dd>Configures the tags of a menubar and returns an empty string. This method provides a convenient way to configure a larger number of tags without the verbosity of using the <i>tag.configure</i> method.</dd>
</dl> <dl> 
<dt><i>option</i></dt> 
<dd><i>Option</i> may have any of the values accepted by the <i>tag.configure</i> method.</dd> 
<dt><i>tag-settings</i></dt> 
<dd>The <i>tag-settings</i> argument is a string that is converted to a list of tag-value pairs using the following syntax. <p>Syntax for <i>tag-settings</i>.</p> </dd>
</dl> <pre>tag-settings ::= { &lt;ignore&gt; | &lt;value&gt; | &lt;value&gt; &lt;tag-settings&gt; }
ignore       ::= { &lt;nl&gt; | &lt;white-space&gt; &lt;nl&gt; | # &lt;comment&gt; &lt;nl&gt; }
value        ::= &lt;tag&gt; &lt;option-value&gt; &lt;nl&gt;
</pre> <dl> 
<dt><i>mBarInst</i> <b>menu.namespace</b> <i>tag namespace</i></dt> 
<dd>Change the namespace for a sub-tree of the menubar starting at entry <i>tag</i>. The new value will be <i>namespace</i>. Each entry in the menubar tree has an associated namespace which will be used for its callback procedure. The default namespace is the namespace where the <i>install</i> method was executed. The <i>namespace</i> method can be used to change the namespace that will be used for callbacks in a sub-tree of the menubar. This method can only be used in the context of an <i>install</i> script.</dd> 
<dt><i>mBarInst</i> <b>menu.hide</b> <i>tag</i></dt> 
<dd>Remove (hide) a menubar entry. When a menubar tree is defined all entries are visible by default. This method can be used to hide a menubar entry. The <i>hide</i> methods can be used in the context of an <i>install</i> script so that a menu will be initially hidden at application start up. The <i>tag</i> argument is the tag name of the menu to be hidden.</dd> 
<dt><i>mBarInst</i> <b>menu.show</b> <i>tag</i></dt> 
<dd>Exposes (shows) a hidden menubar entry. When a menubar tree is defined all entries are visible by default. If a entry is hidden from the user (using the menu.hide method) then it can be exposed again using the show method. The <i>tag</i> argument is the tag name of the menu to be shown.</dd>
</dl> <h2>METHODS - TAG.XXX</h2>
<dl> 
<dt><i>mBarInst</i> <b>tag.add</b> <i>tag value</i></dt> 
<dd>Add a user defined <i>tag</i> value. The <i>tag.add</i> method adds a new tag-value pair to the the tags defined for a menubar. User defined tags are different from the tags created by the <i>define</i> method. The <i>tag.add</i> method can only be used in an <i>install</i> script and its value is associated with the toplevel where the menubar is installed. This makes the tag context sensitive so callback code that queries the tag value will receive a value that is associated with the window that performed the callback.</dd> 
<dt><i>mBarInst</i> <b>tag.configure</b> <i>pathName tag ?option value ...option value?</i></dt> 
<dd>Given the <i>pathName</i> of a toplevel window and a <i>tag</i> this method configures the menu entry associated with the tag and return an empty string.</dd>
</dl> <dl> 
<dt><i>Standard Options</i></dt> 
<dd>These option are the same as those described for menu entries in the Tk <i>menu</i> documentation.</dd>
</dl> <dl> 
<dt><b>-activebackground</b></dt> 
 
<dt><b>-activeforeground</b></dt> 
 
<dt><b>-background</b></dt> 
 
<dt><b>-bitmap</b></dt> 
 
<dt><b>-columnbreak</b></dt> 
 
<dt><b>-compound</b></dt> 
 
<dt><b>-font</b></dt> 
 
<dt><b>-foreground</b></dt> 
 
<dt><b>-hidemargin</b></dt> 
 
<dt><b>-image</b></dt> 
 
<dt><b>-indicatoron</b></dt> 
 
<dt><b>-label</b></dt> 
 
<dt><b>-selectcolor</b></dt> 
 
<dt><b>-selectimage</b></dt> 
 
<dt><b>-state</b></dt> 

<dd><i> </i></dd></dl>
<dl> 
<dt>Class Specific Options</dt> 

</dl> <dl> 
<dt><b>-bind</b> {uline accel sequence}</dt> 
<dd>The value of the <i>-bind</i> option is three element list where the values are as follows.</dd>
</dl> <dl> 
<dt>uline</dt> 
<dd>An integer index of a character to underline in the entry. This value performs the same function as the Tk <i>menu</i> -underline option. If this value is an empty string then no underlining is performed.</dd> 
<dt>accel</dt> 
<dd>A string to display at the right side of the menu entry. The string normally describes an accelerator keystroke sequence that may be typed to invoke the same function as the menu entry. This value performs the same function as the Tk <i>menu</i> -accelerator option. If this value is an empty string then no accelerator is displayed.</dd> 
<dt>sequence</dt> 
<dd>A bind sequence that will cause the entries associated command to fire.</dd>
</dl> <dl> 
<dt><b>-command</b> cmdprefix</dt> 
<dd>The value of the <i>-command</i> option a command prefix that is evaluated when the menu entry is invoked. By default the callback is evaluate in the namespace where the <i>install</i> method was executed. Additional values are appended to the <i>cmdprefix</i> and are thus passed to the callback command as argument. These additional arguments are described in the list below.</dd>
</dl> <dl> 
<dt>command entry</dt> 
<dd>1) The pathname of the toplevel window that invoked the callback.</dd> 
<dt>checkbutton entry</dt> 
<dd>1) The pathname of the toplevel window that invoked the callback. <p>2) The checkbutton's tag name</p> <p>3) The new value for the checkbutton</p> </dd> 
<dt>radiobutton entry</dt> 
<dd>1) The pathname of the toplevel window that invoked the callback. <p>2) The radiobutton's tag name</p> <p>3) The label of the button that was selected</p> </dd> 
<dt>group entry</dt> 
<dd>1) The pathname of the toplevel window that invoked the callback.</dd>
</dl> <dl> 
<dt><i>mBarInst</i> <b>tag.cget</b> <i>pathName tag ?option?</i></dt> 
<dd>Returns the value of the configuration option given by <i>option</i> or the value of a user defined tag. The option argument may be any of the options accepted by the <i>tag.configure</i> method for the <i>tag</i> type. User defined tags are queried without an <i>option</i> value.</dd>
</dl> <h2>METHODS - GROUP.XXX</h2>
<dl> 
<dt><i>mBarInst</i> <b>group.add</b> <i>tag label ?cmd? ?accel? ?sequence? ?state?</i></dt> 
<dd>Add a command to the group with tag name <i>tag</i>. This method appends a new command entry to the end of a command group. The order of the arguments is fixed but arguments to the right can be ignored. Arguments to this method have the following meaning.</dd>
</dl> <dl> 
<dt>tag <i>(string)</i></dt> 
<dd>The tag name of the command group.</dd> 
<dt>label <i>(string)</i></dt> 
<dd>The displayed label for the menu entry.</dd> 
<dt>cmd <i>(string)</i></dt> 
<dd>A command prefix that will be used for callback command.</dd> 
<dt>accel <i>(string)</i></dt> 
<dd>An accelerator string that will be displayed next to the entry label.</dd> 
<dt>sequence <i>(string)</i></dt> 
<dd>A bind sequence that will be bound to the callback command.</dd> 
<dt>state <i>(enum)</i></dt> 
<dd>Sets the active state of the command. One of: normal, disabled, active</dd>
</dl> <dl> 
<dt><i>mBarInst</i> <b>group.delete</b> <i>tag label</i></dt> 
<dd>Delete a command from a group with tag name <i>tag</i>. This method deletes command <i>label</i> from a command group.</dd> 
<dt><i>mBarInst</i> <b>group.move</b> <i>direction tag label</i></dt> 
<dd>Change the position of an entry in a group with tag name <i>tag</i>. The <i>direction</i> argument is the direction ('up' or 'down') the entry will be moved. The entry that is moved has the name <i>label</i>.</dd> 
<dt><i>mBarInst</i> <b>group.configure</b> <i>tag label ?option value ...option value?</i></dt> 
<dd>Configure the options of an entry in the command group with tag name <i>tag</i>. This method is similar to the <i>tag.configure</i> method except that it works on entries in a command group. Set documentation for the <i>tag.configure</i> method (above) for more details on command entry options.</dd> 
<dt><i>mBarInst</i> <b>group.serialize</b> <i>tag</i></dt> 
<dd>Return a string serialization of the entries in a command group. The argument <i>tag</i> is the tag name for the group that is to be serialized. The resulting serialization is a list containing three element (1) the tag name of the group (2) a dictionary containing group level options (3tk) a list of zero or more similar three element lists that describe the entries in the group.</dd> 
<dt><i>mBarInst</i> <b>group.deserialize</b> <i>tag stream</i></dt> 
<dd>Replace the contents of group tag <i>tag</i> with the commands defined in the serialization <i>stream</i>. The original contents of the group are lost.</dd>
</dl> <h2>METHODS - NOTEBOOK.XXX</h2>
<dl> 
<dt><i>mBarInst</i> <b>notebook.addTabStore</b> <i>pathname</i></dt> 
<dd>This method should be used in code that creates a new notebook tab. Execution of this method will cause state storage to be allocated for the new notebook tab. The pathname for the notebook tab is passed as an argument to the method.</dd> 
<dt><i>mBarInst</i> <b>notebook.deleteTabStore</b> <i>pathname</i></dt> 
<dd>This command deallocates the state store for a notebook tab. The pathname for the notebook tab is passed as an argument to the method.</dd> 
<dt><i>mBarInst</i> <b>notebook.setTabValue</b> <i>pathname tag</i></dt> 
<dd>This method should be used in the callback for menubar checkbuttons or radiobuttons that have notebook tab scope control. When this method is executed it will move the value associated with tag into the tab store for the tab identified by pathname.</dd> 
<dt><i>mBarInst</i> <b>notebook.restoreTabValues</b> <i>pathname</i></dt> 
<dd>This method should be place in a bind script that is triggered by a notebooks &lt;&lt;NotebookTabChanged&gt;&gt; event.</dd>
</dl> <h2>SCOPE CONTROL</h2>
<p>By default a menubar instance looks the same in all installed toplevel windows. As changes are made to one instance of a menubar all the other instances are immediately updated. This means the internal state of all the menu entries for the instances are synchronized. This behavior is called global scope control of the menubar state.</p>
<p>The menubar class allows finer scope control on check and radio buttons. The scope of these entry types can be modified by adding a modifier character to their type character. Two modifier characters are supported as show in the table below.</p>  <p>When the local scope character (@) is added to the definition of a button, the button is given a new variable for each installed toplevel window. This has the effect of making the button's state local to the window (i.e. local scope). An example use case for this behavior might be a status bar that can be toggled on an off by a checkbutton. The developer may want to allow the user to control the visibility of the status bar on a per window basis. In this case a local modifier would be added to the status bar selector so the callback code would receive an appropriate value based on the current toplevel window.</p>
<p>The notebook tab scope character (=) is similar in effect to the local scope character but it allows a notebook tab selection to also manage the state of of a button. Adding the notebook tab scope modifier enables notebook tab scope control but the developer must then make use of the notebook.xxxx sub-commands to actively manage state values as tabs are added, deleted and selected.</p> <h2>EXAMPLE</h2> <pre>package require Tcl
package require Tk
package require menubar
set tout [text .t -width 25 -height 12]
pack ${tout} -expand 1 -fill both
set mbar [menubar new \
    -borderwidth 4 \
    -relief groove  \
    -foreground black \
    -background tan \
    ]
${mbar} define {
    File M:file {
        Exit                 C      exit
    }
    Edit M:items+ {
    #   Label               Type    Tag Name(s)
    #   -----------------   ----    ---------
        &quot;Cut&quot;               C       cut
        &quot;Copy&quot;              C       copy
        &quot;Paste&quot;             C       paste
        --                  S       s2
        &quot;Options&quot; M:opts {
            &quot;CheckList&quot; M:chx+ {
                Coffee      X       coffee+
                Donut       X       donut
                Eggs        X       eggs
                }
            &quot;RadioButtons&quot; M:btn+ {
                &quot;Red&quot;       R       color
                &quot;Green&quot;     R       color+
                &quot;Blue&quot;      R       color
                }
        }
    }
    Help M:help {
        About               C       about
    }
}
${mbar} install . {
    ${mbar} tag.add tout ${tout}
    ${mbar} menu.configure -command {
        # file menu
        exit            {Exit}
        # Item menu
        cut             {CB Edit cut}
        copy            {CB Edit copy}
        paste           {CB Edit paste}
        # boolean menu
        coffee          {CB CheckButton}
        donut           {CB CheckButton}
        eggs            {CB CheckButton}
        # radio menu
        color           {CB RadioButton}
        # Help menu
        about           {CB About}
    } -bind {
        exit        {1 Cntl+Q  Control-Key-q}
        cut         {2 Cntl+X  Control-Key-x}
        copy        {0 Cntl+C  Control-Key-c}
        paste       {0 Cntl+V  Control-Key-v}
        coffee      {0 Cntl+A  Control-Key-a}
        donut       {0 Cntl+B  Control-Key-b}
        eggs        {0 Cntl+C  Control-Key-c}
        about       0
    } -background {
        exit red
    } -foreground {
        exit white
    }
}
proc pout { txt } {
    global mbar
    set tout [${mbar} tag.cget . tout]
    ${tout} insert end &quot;${txt}\n&quot;
}
proc Exit { args } {
    puts &quot;Goodbye&quot;
    exit
}
proc CB { args } {
    set alist [lassign ${args} cmd]
    pout &quot;${cmd}: [join ${alist} {, }]&quot;
}
wm minsize . 300 300
wm geometry . +4+4
wm protocol . WM_DELETE_WINDOW exit
wm title . &quot;Example&quot;
wm focusmodel . active
pout &quot;Example started ...&quot;
</pre> <h2>CAVEATS</h2>
<p>This implementation uses TclOO so it requires 8.6. The code has been tested on Windows (Vista), Linux and OSX (10.4).</p> <h2>REFERENCES</h2>
<p>See also</p>
<dl> 
<dt>[1]</dt> 
<dd><i>menu</i> [http://www.tcl.tk/man/tcl8.6/TkCmd/menu.htm]</dd> 
<dt>[2]</dt> 
<dd><i>A command that creates menubar objects</i> [http://wiki.tcl.tk/25231]</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>menubar</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Tom Krehbiel &lt;krehbiel.tom@gmail.com&gt; All rights reserved.
</pre>
