---
title: "Tk::DItem(3)"
name: "tk-ditem"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-ditem/"
description: "Tk::DItem – Tix Display Items"
---

<p>Tk::DItem – Tix Display Items</p>  <h2>DESCRIPTION</h2>
<p>The Tix <b>Display Items</b> and <b>Display Types</b> are devised to solve a general problem: many Tix widgets (both existing and planned ones) display many items of many types simultaneously.</p>
<p>For example, a hierarchical listbox widget (see Tk::HList) can display items of images, plain text and subwindows in the form of a hierarchy. Another widget, the tabular listbox widget (see Tk::TList) also displays items of the same types, although it arranges the items in a tabular form. Yet another widget, the spreadsheet widget (see Tk::TixGrid), also displays similar types items, but in yet another format.</p>
<p>In these examples, the display items in different widgets are only different in how they are arranged by the <b>host widget</b>. In Tix, display items are clearly separated from the host widgets. The advantage is two-fold: first, the creation and configuration of display items become uniform across different host widgets. Second, new display item types can be added without the need to modify the existing host widgets.</p>
<p>In a way, Tix display items are similar to the items inside Tk the canvas widget. However, unlike the Tix display items, the canvas items are not independent of the canvas widget; this makes it impossible to use the canvas items inside other types of TK widgets.</p>
<p>The appearance of a display item is controlled by a set of <i>attributes</i>. It is observed that each the attributes usually fall into one of two categroies: ``<i>individual</i>'' or ``<i>collective</i>''. For example, the text items inside a HList widget may all display a different text string; however, in most cases, the text items share the same color, font and spacing. Instead of keeping a duplicated version of the same attributes inside each display item, it will be advantageous to put the collective attributes in a special object called a <b>display style</b>. First, there is the space concern: a host widget may have many thousands of items; keeping dupilcated attributes will be very wasteful. Second, when it becomes necessary to change a collective attribute, such as changing all the text items' foreground color to red, it will be more efficient to change only the display style object than to modify all the text items one by one.</p>
<p>The attributes of the a display item are thus stored in two places: it has a set of <b>item options</b> to store its individual attributes. Each display item is also associated with a <i>display style</i>, which specifies the collective attributes of all items associated with itself.</p>
<p>The division between the individual and collective attributes are fixed and cannot be changed. Thus, when it becomes necessary for some items to differ in their collective attributes, two or more <b>display styles</b> can be used. For example, suppose you want to display two columns of text items inside an HList widget, one column in red and the other in blue. You can create a TextStyle object called ``$red'' which defines a red foreground, and another called ``$blue'', which defines a blue foreground. You can then associate all text items of the first column to ``$red'' and the second column to ``$blue''</p> <h2>DISPLAY ITEM TYPES AND OPTIONS</h2>
<p>Currently there are three types of display items: <b>text</b>, <b>imagetext</b> and <i>window</i>.</p> <h2>IMAGETEXT ITEMS</h2>
<p>Display items of the type <b>imagetext</b> are used to display an image together with a text string. Imagetext items support the following options:</p> <h3>Imagetext Item Options</h3>
<dl> 
<dt>Name:	<b>bitmap</b></dt> 
 
<dt>Class:	<b>Bitmap</b></dt> 
 
<dt>Switch:	<b>-bitmap</b></dt> 
<dd>Specifies the bitmap to display in the item.</dd> 
<dt>Name:	<b>image</b></dt> 
 
<dt>Class:	<b>Image</b></dt> 
 
<dt>Switch:	<b>-image</b></dt> 
<dd>Specifies the image to display in the item. When both the <b>-bitmap</b> and <b>-image</b> options are specified, only the image will be displayed.</dd> 
<dt>Name:	<b>imageTextStyle</b></dt> 
 
<dt>Class:	<b>ImageTextStyle</b></dt> 
 
<dt>Switch:	<b>-style</b></dt> 
<dd>Specifies the display style to use for this item. Must be the name of a <b>imagetext</b> display style that has already be created with <b>ItemStyle</b>.</dd> 
<dt>Name:	<b>showImage</b></dt> 
 
<dt>Class:	<b>ShowImage</b></dt> 
 
<dt>Switch:	<b>-showimage</b></dt> 
<dd>A Boolean value that specifies whether the image/bitmap should be displayed.</dd> 
<dt>Name:	<b>showText</b></dt> 
 
<dt>Class:	<b>ShowText</b></dt> 
 
<dt>Switch:	<b>-showtext</b></dt> 
<dd>A Boolean value that specifies whether the text string should be displayed.</dd> 
<dt>Name:	<b>text</b></dt> 
 
<dt>Class:	<b>Text</b></dt> 
 
<dt>Switch:	<b>-text</b></dt> 
<dd>Specifies the text string to display in the item.</dd> 
<dt>Name:	<b>underline</b></dt> 
 
<dt>Class:	<b>Underline</b></dt> 
 
<dt>Switch:	<b>-underline</b></dt> 
<dd>Specifies the integer index of a character to underline in the text string in the item. 0 corresponds to the first character of the text displayed in the widget, 1 to the next character, and so on.</dd>
</dl> <h3>Imagetext Style Options</h3>
<p>The style information of <b>imagetext</b> items are stored in the <b>imagetext</b> display style. The following options are supported:</p>
<p><b>STANDARD OPTIONS</b></p>
<p><b>-activebackground</b>	<b>-activeforeground</b> <b>-anchor</b>	<b>-background</b> <b>-disabledbackground</b>	<b>-disabledforeground</b> <b>-foreground</b>	<b>-font</b> <b>-justify</b>	<b>-padx</b> <b>-pady</b>	<b>-selectbackground</b> <b>-selectforeground</b>	<b>-wraplength</b></p>
<p>See Tk::options for details of the standard options.</p>
<p><b>STYLE-SPECIFIC OPTIONS</b></p>
<dl> 
<dt>Name:	<b>gap</b></dt> 
 
<dt>Class:	<b>Gap</b></dt> 
 
<dt>Switch:	<b>-gap</b></dt> 
<dd>Specifies the distance between the bitmap/image and the text string, in number of pixels.</dd> 
<dt>Name:	<b>textAnchor</b></dt> 
 
<dt>Class:	<b>TextAnchor</b></dt> 
 
<dt>Switch:	<b>-textanchor</b></dt> 
<dd>The anchor position on the image to which text part is attached. This is a perl/Tk addition. Defaults to <b>e</b> for compatibility with standard Tix. The interesting cases are</dd>
</dl> <dl> 
<dt><b>n</b></dt> 
<dd>Text is centred above the image.</dd> 
<dt><b>s</b></dt> 
<dd>Text is centred below the image</dd> 
<dt><b>e</b></dt> 
<dd>Text is centred to right of the image.</dd> 
<dt><b>w</b></dt> 
<dd>Text is centred to left of the image.</dd> 
<dt><b>c</b></dt> 
<dd>Text is centred over the image.</dd>
</dl> <p>The <b>sw</b>, <b>se</b>, <b>ne</b>, and b&lt;nw&gt; cases look rather odd.</p>
<p>To get items to line up correctly it will usually be necessary to specify <b>-anchor</b> as well. e.g. with default <b>e</b> then anchoring item as a whole <b>w</b> lines images up down left with text stuck to right side.</p> <h2>TEXT ITEMS</h2>
<p>Display items of the type <b>text</b> are used to display a text string in a widget. Text items support the following options:</p> <h3>Text Item Options</h3>
<dl> 
<dt>Name:	<b>textStyle</b></dt> 
 
<dt>Class:	<b>TextStyle</b></dt> 
 
<dt>Switch:	<b>-style</b></dt> 
<dd>Specifies the display style to use for this text item. Must be the name of a <b>text</b> display style that has already be created with <b>ItemStyle</b>.</dd> 
<dt>Name:	<b>text</b></dt> 
 
<dt>Class:	<b>Text</b></dt> 
 
<dt>Switch:	<b>-text</b></dt> 
<dd>Specifies the text string to display in the item.</dd> 
<dt>Name:	<b>underline</b></dt> 
 
<dt>Class:	<b>Underline</b></dt> 
 
<dt>Switch:	<b>-underline</b></dt> 
<dd>Specifies the integer index of a character to underline in the item. 0 corresponds to the first character of the text displayed in the widget, 1 to the next character, and so on.</dd>
</dl> <h3>Text Style Options</h3>
<p><b>STANDARD OPTIONS</b></p>
<p><b>-activebackground</b>	<b>-activeforeground</b> <b>-anchor</b>	<b>-background</b> <b>-disabledbackground</b>	<b>-disabledforeground</b> <b>-foreground</b>	<b>-font</b> <b>-justify</b>	<b>-padx</b> <b>-pady</b>	<b>-selectbackground</b> <b>-selectforeground</b>	<b>-wraplength</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WINDOW ITEMS</h2>
<p>Display items of the type <i>window</i> are used to display a sub-window in a widget. <b>Window</b> items support the following options:</p> <h3>Window Item Options</h3>
<dl> 
<dt>Name:	<b>windowStyle</b></dt> 
 
<dt>Class:	<b>WindowStyle</b></dt> 
 
<dt>Switch:	<b>-style</b></dt> 
<dd>Specifies the display style to use for this window item. Must be the name of a <i>window</i> display style that has already be created with the <b>ItemStyle</b> method.</dd> 
<dt>Name:	<b>window</b></dt> 
 
<dt>Class:	<b>Window</b></dt> 
 
<dt>Switch:	<b>-window</b></dt> 
 
<dt>Alias:	<b>-widget</b></dt> 
<dd>Specifies the sub-window to display in the item.</dd>
</dl> <h3>Window Style Options</h3>
<p><b>STYLE STANDARD OPTIONS</b></p>
<p><b>-anchor</b>	<b>-padx</b>	<b>-pady</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>CREATING DISPLAY ITEMS</h2>
<p>Display items do not exist on their and thus they cannot be created independently of the widgets they reside in. As a rule, display items are created by special methods of their ``host'' widgets. For example, the HList widgets has a method <b>item</b> which can be used to create new display items. The following code creates a new text item at the third column of the entry foo inside an HList widget:</p>

<pre> my $hlist = $parent-&gt;HList(-columns=&gt;3);
 $hlist-&gt;add('foo');
 $hlist-&gt;itemCreate('foo', 2, -itemtype=&gt;'text', -text=&gt;'Hello');
</pre>
<p>The <b>itemCreate</b> method of the HList widget accepts a variable number of arguments. The special argument <b>-itemtype</b> specifies which type of display item to create. Options that are valid for this type of display items can then be specified by one or more <i>option-value</i> pairs.</p>
<p>After the display item is created, they can then be configured or destroyed using the methods provided by the host widget. For example, the HList widget has the methods <b>itemConfigure</b>, <b>itemCget</b> and <b>itemDelete</b> for accessing the display items.</p> <h2>CREATING AND MANIPULATING ITEM STYLES</h2>
<p>Item styles are created with <b>ItemStyle</b>:</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;ItemStyle(itemType ?,-stylename=&gt;name? ?,-refwindow=&gt;pathName? ?,option=&gt;value, ...&gt;?);</code></pre><p>itemType must be one of the existing display items types such as text, imagetext, window or any new types added by the user. Additional arguments can be given in one or more option-value pairs. option can be any of the valid option for this display style or any of the following:</p><dl> 
<dt><b>-stylename</b> =&gt; <i>name</i></dt> 
<dd>Specifies a name for this style. If unspecified, then a default name will be chosen for this style.</dd> 
<dt><b>-refwindow</b> =&gt; <i>$otherwidget</i><i></i></dt> 
<dd>Specifies a window to use for determine the default values of the display type. If unspecified, the <i>$widget</i><i></i> will be used. Default values for the display types can be set via the options database. The following example sets the <b>-disablebackground</b> and <b>-disabledforeground</b> options of a <b>text</b> display style via the option database:  <pre>  $widget-&gt;optionAdd('*table.list*disabledForeground' =&gt; 'blue');
  $widget-&gt;optionAdd('*table.list*disabledBackground' =&gt; 'darkgray');
  $widget-&gt;ItemStyle('text', -refwindow =&gt; $table_list, -fg =&gt; 'red');
    </pre> <p>By using the option database to set the options of the display styles, we can advoid hard-coding the option values and give the user more flexibility in customization. See Tk::option for a detailed description of the option database.</p> </dd>
</dl><h2>STYLE METHODS</h2>
<p>The <b>ItemStyle</b> method creates an object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above.</p>
<p>The following additional methods are available for item styles:</p>
<dl> 
<dt><i>$style</i><i></i>-&gt;<b>delete</b></dt> 
<dd>Destroy this display style object.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example creates two columns of data in a HList widget. The first column is in red and the second column in blue. The colors of the columns are controlled by two different <b>text</b> styles. Also, the anchor and font of the second column is chosen so that the income data is aligned properly.</p>

<pre>   use strict;
   use Tk;
   use Tk::HList;
   use Tk::ItemStyle;
   my $mw = MainWindow-&gt;new();
   my $hlist = $mw-&gt;HList(-columns=&gt;2)-&gt;pack;
   my $red  = $hlist-&gt;ItemStyle('text', -foreground=&gt;'#800000');
   my $blue = $hlist-&gt;ItemStyle('text', -foreground=&gt;'#000080', -anchor=&gt;'e');
   my $e;
   foreach ([Joe =&gt; '$10,000'], [Peter =&gt; '$20,000'],
            [Raj =&gt; '$90,000'],  [Zinh =&gt; '$0']) {
       $e = $hlist-&gt;addchild(&quot;&quot;);
       $hlist-&gt;itemCreate($e, 0, -itemtype=&gt;'text',
                -text=&gt;$_-&gt;[0], -style=&gt;$red );
       $hlist-&gt;itemCreate($e, 1, -itemtype=&gt;'text',
                -text=&gt;$_-&gt;[1], -style=&gt;$blue);
   }
   Tk::MainLoop;
</pre> <h2>SEE ALSO</h2>
<p>Tk::HList Tk::TixGrid Tk::TList</p> <h2>KEYWORDS</h2>
<p>display item, display style, item style</p>
