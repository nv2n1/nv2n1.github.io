---
title: "tixDisplayStyle(3)"
name: "tixdisplaystyle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixdisplaystyle/"
description: "tixDisplayStyle – Create style object for Tix display items."
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixDisplayStyle - Create style object for Tix display items.</p> <h2>SYNOPSIS</h2>
<pre><code>tixDisplayStyle itemType ?-stylename name? ?-refwindow pathName? ?options value ...?</code></pre><h2>DESCRIPTION</h2>
<p>The Tix <b>Display Items</b> mechanism is devised to solve a general problem: many Tix widgets (both existing and planned ones) display many items of many types simutaneously.</p>
<p>For example, a hierarchical listbox widget (HList) can display items of images, plain text and subwindows in the form of a hierarchy. Another widget, the tabular listbox, (TList, currently planned and will be released in Tix 4.1) also display items of the same types, although it arranges the items in a tabular form. Yet another widget, the spreadsheet widget, also displays similar types items, but in yet another format.</p>
<p>In these examples, the display items in different widgets are only different in how they are arranged by the <b>host widget</b>. In Tix, display items are clearly separated from the host widgets. The advantage is two-fold: first, the creation and configuration of display items become uniform across different host widgets. Second, new display item types can be added without the need to modify the existing host widgets.</p>
<p>In a way, Tix display items are similar to the items inside Tk the canvas widget. However, unlike the Tix display items, the canvas items are not independent of the canvas widget; this makes it impossible to use the canvas items inside other types of TK widgets.</p>
<p>The appearance of a display item is controlled by a set of <i>attributes</i>. It is observed that each the attributes usually fall into one of two categroies: &quot;<i>individual</i>&quot; or &quot;<i>collective</i>&quot;. For example, the text items inside a HList widget may all display a different text string; however, in most cases, the text items share the same color, font and spacing. Instead of keeping a duplicated version of the same attributes inside each display item, it will be advantageous to put the collective attributes in a special object called a <b>display style</b>. First, there is the space concern: a host widget may have many thousands of items; keeping dupilcated attributes will be very wasteful. Second, when it becomes necessary to change a collective attribute, such as changing all the text items' foreground color to red, it will be more efficient to change only the display style object than to modify all the text items one by one.</p>
<p>The attributes of the a display item are thus stored in two places: it has a set of <b>item options</b> to store its individual attributes. Each display item is also associated with a <i>display style</i>, which specifies the collective attributes of all items associated with itself.</p>
<p>The division between the individual and collective attributes are fixed and cannot be changed. Thus, when it becomes necessary for some items to differ in their collective attributes, two or more <b>display</b> <b>styles</b> can be used. For example, suppose you want to display two columns of text items inside an HList widget, one column in red and the other in blue. You can create a TextStyle object called &quot;red&quot;, which defines a red foreground, and another called &quot;blue&quot;, which defines a blue foreground. You can then associate all text items of the first column to &quot;red&quot; and the second column to &quot;blue&quot;.</p> <h2>DISPLAY ITEM TYPES AND OPTIONS</h2>
<p>Currently there are four types of display items: <b>text</b>, <b>image</b>, <b>imagetext</b> and <b>window</b>. (TODO: need to document the &quot;image&quot; item)</p> <h2>IMAGETEXT ITEMS</h2>
<p>Display items of the type <b>imagetext</b> are used to display an image together with a text string. Imagetext items support the following options:</p>
<p><b>ITEM OPTIONS</b></p>

<p>[<b>-bitmap</b> <i>bitmap</i>] Specifies the bitmap to display in the item. [<b>-image</b> <i>image</i>] Specifies the image to display in the item. When both the <b>-bitmap</b> and <b>-image</b> options are specified, only the image will be displayed. [<b>-style</b> <i>imageTextStyle</i>] Specifies the display style to use for this item. Must be the name of a <b>imagetext</b> display style that has already be created by the <b>tixDisplayStyle(n)</b> command. [<b>-showimage</b> <i>showImage</i>] A Boolean value that specifies whether the image/bitmap should be displayed. [<b>-showtext</b> <i>showText</i>] A Boolean value that specifies whether the text string should be displayed. [<b>-text</b> <i>text</i>] Specifies the text string to display in the item. [<b>-underline</b> <i>underline</i>] Specifies the integer index of a character to underline in the text string in the item. 0 corresponds to the first character of the text displayed in the widget, 1 to the next character, and so on.</p>
<p><b>STYLE OPTIONS</b></p>
<p>The style information of <b>imagetext</b> items are stored in the <b>imagetext</b> display style. The following options are supported:</p> <p><b>STANDARD OPTIONS</b></p>

<pre>activeBackground	activeForeground
anchor			background
disabledBackground	disabledForeground
foreground		font
justify			padX
padY			selectBackground
selectForeground	wrapLength</pre>
<p>See the <b>options(n)</b> manual entry for details on the standard options.</p>
<p><b>STYLE-SPECIFIC OPTIONS</b></p>

<pre>Name:		<b>gap</b>
Class:		<b>Gap</b>
Switch:		<b>-gap</b></pre>
<dl> 
 
<dd>Specifies the distance between the bitmap/image and the text string, in number of pixels.</dd>
</dl> <h2>TEXT ITEMS</h2>
<p>Display items of the type <b>text</b> are used to display a text string in a widget. Text items support the following options:</p>
<p><b>ITEM OPTIONS</b></p>

<p>[<b>-style</b> <i>textStyle</i>] Specifies the display style to use for this text item. Must be the name of a <b>text</b> display style that has already be created by the <b>tixDisplayStyle(n)</b> command. [<b>-text</b> <i>text</i>] Specifies the text string to display in the item. [<b>-underline</b> <i>underline</i>] Specifies the integer index of a character to underline in the item. 0 corresponds to the first character of the text displayed in the widget, 1 to the next character, and so on.</p><p><b>STYLE OPTIONS</b></p> <p><b>STANDARD OPTIONS</b></p>

<pre>activeBackground	activeForeground
anchor			background
disabledBackground	disabledForeground
foreground		font
justify			padX
padY			selectBackground
selectForeground	wrapLength</pre>
<p>See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WINDOW ITEMS</h2>
<p>Display items of the type <b>window</b> are used to display a sub-window in a widget. <b>Window</b> items support the following options:</p>
<p><b>ITEM OPTIONS</b></p>

<p>[<b>-style</b> <i>windowStyle</i>] Specifies the display style to use for this window item. Must be the name of a <b>window</b> display style that has already be created by the <b>tixDisplayStyle(n)</b> command.</p>
<pre>Name:		<b>window</b>
Class:		<b>Window</b>
Switch:		<b>-window</b>
Alias:		<b>-widget</b></pre>
<dl> 
 
<dd>Specifies the sub-window to display in the item.</dd>
</dl><p><b>STYLE OPTIONS</b></p>
<p><b>STANDARD OPTIONS</b></p>
<pre>anchor
padX		padY</pre>
<p>See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>CREATING DISPLAY ITEMS</h2>
<p>Display items do not exist on their and thus they cannot be created independently of the widgets they reside in. As a rule, display items are created by special widget commands of their &quot;host&quot; widgets. For example, the HList widgets has a command <b>item</b> which can be used to create new display items. The following code creates a new imagetext item at the third column of the entry foo inside an HList widget:</p>

<pre> tixHList .h -columns 3
 .h add foo
 .h item create foo 2 -itemtype imagetext -text Hello -image image1</pre>
<p>The <b>item create</b> command of the HList widget accepts a variable number of arguments. The special argument <b>-itemtype</b> specifies which type of display item to create. Options that are valid for this type of display items can then be specified by one or more <i>option-value</i> pairs.</p>
<p>After the display item is created, they can then be configured or destroyed using the commands provided by the host widget. For example, the HList widget has the command <b>item configure</b>, <b>item cget</b> and <b>item delete</b> for accessing the display items.</p> <h2>CREATING AND MANIPULATING DISPLAY STYLES</h2>
<p>Display styles are created by the command <b>tixDisplayStyle</b>:</p>
<p><i>itemType</i> must be one of the existing display items types such as <b>text</b>, <b>imagetext</b>, <b>window</b> or any new types added by the user. Additional arguments can be given in one or more <i>option-value</i> pairs. <i>option</i> can be any of the valid option for this display style or any of the following:</p>
 <dl> 
<dt><b>-stylename </b><i>name</i></dt> 
<dd>Specifies a name for this style. If unspecified, then a default name will be chosen for this style.</dd> 
<dt><b>-refwindow </b><i>pathName</i></dt> 
<dd>Specifies a window to use for determine the default values of the display type. If unspecified, the main window will be used. Default values for the display types can be set via the options database. The following example sets the <b>-disablebackground</b> and <b>-disabledforeground</b> options of a <b>text</b> display style via the option database: option add *table.list*disabledForeground blue option add *table.list*disabledBackground darkgray tixDisplayStyle text -refwindow .table.list -fg red</dd>
</dl>
<p>By using the option database to set the options of the display styles, we can advoid hard-coding the option values and give the user more flexibility in customization. See option(n) for a detailed description of the option database.</p> <h2>STYLE COMMAND</h2>
<p>The <b>tixDisplayStyle</b> command creates a new Tcl command whose name is the same as the name of the newly created display style. This command may be used to invoke various operations on the display style. It has the following general form:</p>
<p><i>styleName option </i>?<i>arg arg ...</i>?</p><p><i>styleName</i> is the name of the command. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible:</p><dl> 
<dt><i>styleName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the valid options of this display style.</dd> 
<dt><i>styleName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the display style. If no <i>option</i> is specified, returns a list describing all of the available options for <i>styleName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the valid options of this display style.</dd> 
<dt><i>styleName </i><b>delete</b></dt> 
<dd>Destroy this display style object.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example creates two columns of data in a HList widget. The first column is in red and the second column in blue. The colors of the columns are controlled by two different <b>text</b> styles. Also, the anchor and font of the second column is chosen so that the income data is aligned properly.</p>
<p>set courier {courier 14} set h [tixHList .h -columns 2]; pack $h set red [tixDisplayStyle text -fg #800000] set blue [tixDisplayStyle text -fg #000080 \ <br/> -anchor e -font $courier]</p>
<p>foreach n {{Joe $10,000} {Peter $20,000} {Raj $90,000}} { <br/> set entry [$h addchild {}] <br/> $h item create $entry 0 -itemtype text \ 	-text [lindex $n 0] -style $red <br/> $h item create $entry 1 -itemtype text \ 	-text [lindex $n 1] -style $blue }</p> <h2>KEYWORDS</h2>
<p>display item, display style, imagetext</p>
