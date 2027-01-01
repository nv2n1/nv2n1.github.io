---
title: "tepam_argument_dialogbox(3)"
name: "tepam_argument_dialogbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tepam_argument_dialogbox/"
description: "tepam::argument_dialogbox – TEPAM argument_dialogbox, reference manual"
---

<p>tepam::argument_dialogbox – TEPAM argument_dialogbox, reference manual</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require Tk 8.3</p><p>package require tepam ?0.5?</p><p>tepam::argument_dialogbox item_name item_attributes ?item_name item_attributes? ?...?</p><p>tepam::argument_dialogbox {item_name item_attributes ?item_name item_attributes? ?...?}</p><pre><code></code></pre> <h2>ARGUMENT DIALOGBOX CALL</h2>
<p>The TEPAM <b>argument_dialogbox</b> is a flexible and easily usable data entry form generator that is available if Tk has been loaded. Each data entry element of a form is defined via a <i>data entry item</i> that can be provided to <b>argument_dialogbox</b> in two formats:</p>
<dl> 
<dt><b>tepam::argument_dialogbox</b> <i>item_name item_attributes ?item_name item_attributes? ?...?</i></dt> 
<dd>Using this first format, each <i>data entry item</i> is defined via a pair of two arguments. The first one is the <i>item name</i> that defines the entry widget that has to be used in the form. The second argument, called <i>item attributes</i>, specifies the variable which is attributed to the data entry element as well as eventual formatting and context information. <p>The <b>argument_dialogbox</b> returns <b>ok</b> if the entered data have been acknowledged (via the <i>OK</i> button) and validated by a data checker. If the entered data have been rejected (via the <i>Cancel</i> button) the <b>argument_dialogbox</b> returns <b>cancel</b>.</p> <p>A small example illustrates how the <b>argument_dialogbox</b> can be employed:</p> </dd>
</dl> <pre>set DialogResult [<b>tepam::argument_dialogbox</b> \
   <b>-title</b> &quot;Itinerary selection&quot; \
   <b>-file</b> {<i>-label &quot;Itinerary report&quot; -variable report_file</i>} \
   <b>-frame</b> {<i>-label &quot;Itinerary start&quot;</i>} \
      <b>-comment</b> {<i>-text &quot;Specify your itinerary start location&quot;</i>} \
      <b>-entry</b> {<i>-label &quot;City&quot; -variable start_city -type string</i>} \
      <b>-entry</b> {<i>-label &quot;Street&quot; -variable start_street -type string -optional 1</i>} \
      <b>-entry</b> {<i>-label &quot;Street number&quot; -variable start_street_nbr -type integer -optional 1</i>} \
   <b>-frame</b> {<i>-label &quot;Itinerary destination&quot;</i>} \
      <b>-comment</b> {<i>-text &quot;Specify your itinerary destination&quot;</i>} \
      <b>-entry</b> {<i>-label &quot;City&quot; -variable dest_city -type string</i>} \
      <b>-entry</b> {<i>-label &quot;Street&quot; -variable dest_street -type string -optional 1</i>} \
      <b>-entry</b> {<i>-label &quot;Street number&quot; -variable dest_street_nbr -type integer -optional 1</i>} \
   <b>-frame</b> {} \
   <b>-checkbutton</b> {<i>-label &quot;Don't use highways&quot; -variable no_highway</i>}]</pre> <dl> 
 
<dd>This example opens a dialog box that has the title <i>Itinerary selection</i>. A first entry widget in this box allows selecting a report file. It follows two frames to define respectively an itinerary start and end location. Each of these locations that are described with a comment has three entry widgets to specify respectively the city, street and the street number. Bellow the second frame there is a check button that allows specifying if eventual highways should be ignored.</dd>
</dl>
<dl> 
<dt><b>tepam::argument_dialogbox</b> {<i>item_name item_attributes ?item_name item_attributes? ?...?</i>}</dt> 
<dd>Sometimes it is simpler to provide all the data entry item definitions in form of a single list to <b>argument_dialogbox</b>, and not as individual arguments. The second format that is supported by <b>argument_dialogbox</b> corresponds exactly to the first one, except that all item definitions are packed into a single list that is provided to <b>argument_dialogbox</b>. The previous example can therefore also be written in the following way:</dd>
</dl> <pre>set DialogResult [<b>tepam::argument_dialogbox {</b>
   <b>-title</b> &quot;Itinerary selection&quot;
   <b>-file</b> {<i>-label &quot;Itinerary report&quot; -variable report_file</i>}
   ...
   <b>-checkbutton</b> {<i>-label &quot;Don't use highways&quot; -variable no_highway</i>} <b>}</b>]</pre> <p>The commands <b>argument_dialogbox</b> as well as <b>procedure</b> are exported from the namespace <b>tepam</b>. To use these commands without the <b>tepam::</b> namespace prefix, it is sufficient to import them into the main namespace:</p> <pre><b>namespace import tepam::*</b>
set DialogResult [<b>argument_dialogbox</b> \
   -title &quot;Itinerary selection&quot;
   ...</pre><p>The following subsections explain the different argument item types that are accepted by the <b>argument_dialogbox</b>, classified into three groups. The first data entry item definition format will be used in the remaining document, knowing that this format can always be transformed into the second format by putting all arguments into a single list that is then provided to <b>argument_dialogbox</b>.</p><h3>CONTEXT DEFINITION ITEMS</h3>
<p>The first item group allows specifying some context aspects of an argument dialog box. These items are taking a simple character string as item attribute:</p> <pre>tepam::argument_dialogbox \
   <b>-&lt;argument_name&gt;</b> <i>string</i> \
   ...</pre><p>The following items are classified into this group:</p><dl> 
<dt>-title <i>string</i></dt> 
<dd>The dialog box window title which is by default <i>Dialog</i> can be changed with the <i>-title</i> item:</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-title</b> &quot;System configuration&quot; \
   ...</pre> <dl> 
<dt>-window <i>string</i></dt> 
<dd>The argument dialog box uses by default <i>.dialog</i> as dialog top level window. This path can be changed with the <i>-window</i> item:</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-window</b> .dialog \
   ...</pre> <dl> 
<dt>-parent <i>string</i></dt> 
<dd>By defining a parent window, the argument dialog box will be displayed beside this one. Without explicit parent window definition, the top-level window will be considered as parent window.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-parent</b> .my_appl \
   ...</pre> <dl> 
<dt>-context <i>string</i></dt> 
<dd>If a context is defined the dialog box state, e.g. the entered data as well as the window size and position, is restored the next time the argument dialog box is called. The assignment of a context allows saving the dialog box state in its context to distinguish between different usages of the argument dialog box.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-context</b> destination_definitions \
   ...</pre> <h3>FORMATTING AND DISPLAY OPTIONS</h3>
<p>Especially for big, complex forms it becomes important that the different data entry widgets are graphically well organized and commented to provide an immediate and clear overview to the user. A couple of items allow structuring and commenting the dialog boxes.</p>
<p>The items of this classification group require as item attributes a definition list, which contains itself attribute name and value pairs:</p> <pre>tepam::argument_dialogbox \
   ...
   <b>-&lt;argument_name&gt;</b> { <i></i>
<i>      ?-&lt;attribute_name&gt; &lt;attribute_value&gt;?</i>
<i>      ?-&lt;attribute_name&gt; &lt;attribute_value&gt;?</i>
<i>      ?...?</i>
   }
   ...</pre><p>The following items are classified into this group:</p><dl> 
<dt>-frame <i>list</i></dt> 
<dd>The <i>-frame</i> item allows packing all following entry widgets into a labeled frame, until a next frame item is defined or until the last entry widget has been defined. It recognizes the following attributes inside the item attribute list:</dd>
</dl> <dl> 
<dt>-label <i>string</i></dt> 
<dd>An optional frame label can be specified with the <i>-label</i> statement.</dd>
<dd>Example:</dd></dl> <pre>tepam::argument_dialogbox \
   ...
   <b>-frame</b> {<i>-label &quot;Destination address&quot;</i>}
   ...</pre> <dl> 
 
<dd>To close an open frame without opening a new one, an empty list has to be provided to the <i>-frame</i> statement.</dd>
</dl> <pre>tepam::argument_dialogbox \
   ...
   <b>-frame</b> {}
   ...</pre> <dl> 
<dt>-sep [const {{}}]</dt> 
<dd>Entry widgets can be separated with the <i>-sep</i> statement which doesn't require additional definitions. The related definition list has to exist, but its content is ignored.</dd>
</dl> <pre>tepam::argument_dialogbox \
   ...
   <b>-sep</b> {}
   ...</pre> <dl> 
<dt>-comment <i>string</i></dt> 
<dd>Comments and descriptions can be added with the <i>-text</i> attribute of the <i>-comment</i> item. Please note that each entry widget itself can also contain a <i>-text</i> attribute for comments and descriptions. But the <i>-comment</i> item allows for example adding a description between two frames.</dd>
</dl> <pre>tepam::argument_dialogbox \
   ...
   <b>-comment</b> {<i>-text &quot;Specify bellow the destination address&quot;</i>}
   ...</pre> <dl> 
<dt>-yscroll <b>0</b>|<b>1</b>|<b>auto</b></dt> 
<dd>This attribute allows controlling an eventual vertical scrollbar. Setting it to <b>0</b> will permanently disable the scrollbar, setting it to <b>1</b> will enable it. By default it is set to <b>auto</b>. The scrollbar is enabled in this mode only if the vertical data entry form size exceeds 66% of the screen height.</dd>
</dl> <pre>tepam::argument_dialogbox \
   ...
   <b>-yscroll</b> <b>auto</b>
   ...</pre> <h3>GLOBAL CUSTOM DATA VALIDATION</h3>
<p>This item group allows specifying global custom checks to validate the entered data.</p>
<dl> 
<dt>-validatecommand <i>script</i></dt> 
<dd>Custom data checks can be performed via validation commands that are defined with the <i>-validatecommand</i> item. Example:</dd>
</dl> <pre>tepam::argument_dialogbox \
   -entry {-label &quot;Your comment&quot; -variable YourCom} \
   <b>-validatecommand</b> {IllegalWordDetector $YourCom}</pre> <dl> 
 
<dd>The validation command is executed in the context of the calling procedure, once all the basic data checks have been performed and data variables are assigned. All data is accessed via the data variables. Note that there is also an entry widget specific attribute <i>-validatecommand</i> that allows declaring custom checks for specific data entries. <p>The attribute <i>-validatecommand</i> can be repeated to declare multiple custom checks.</p> </dd>
</dl>
<dl> 
<dt>-validatecommand_error_text <i>string</i></dt> 
<dd>This item allows overriding the default error message for a global custom argument validation (defined by <i>-validatecommand</i>). Also this attribute can be repeated in case multiple checks are declared.</dd> 
<dt>-validatecommand2 <i>script</i></dt> 
 
<dt>-validatecommand2_error_text <i>string</i></dt> 
<dd>These items are mainly for TEPAM internal usage. <p>These items corrspond respectively to <i>-validatecommand</i> and <i>-validatecommand_error_text</i>. However, the data validation is not performed in the next upper stack level, but two stack levels higher.</p> </dd>
</dl> <h3>DATA ENTRY WIDGET ITEMS</h3>
<p>Data entry widgets are created with the widget items. These items require as item attributes a definition list, which contains itself attribute name and value pairs:</p> <pre>tepam::argument_dialogbox \
   ...
   <b>-&lt;argument_name&gt;</b> { <i></i>
<i>      ?-&lt;attribute_name&gt; &lt;attribute_value&gt;?</i>
<i>      ?-&lt;attribute_name&gt; &lt;attribute_value&gt;?</i>
<i>      ?...?</i>
   }
   ...</pre><p>The attribute list can contain various attributes to describe and comment an entry widget and to constrain its entered value. All entry widgets are accepting a common set of attributes that are described in the section <b>Entry Widget Item Attributes</b>.</p><p>TEPAM defines a rich set of entry widgets. If necessary, this set can be extended with additional application specific entry widgets (see <b>APPLICATION SPECIFIC ENTRY WIDGETS</b>):</p>
<dl> 
<dt>-entry <i>list</i></dt> 
<dd>The <i>-entry</i> item generates the simplest but most universal data entry widget. It allows entering any kind of data in form of single line strings.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-entry</b> {-label Name -variable Entry}</pre> <dl> 
<dt>-text <i>list</i></dt> 
<dd>The <i>-text</i> item generates a multi line text entry widget. The widget height can be selected with the <i>-height</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-text</b> {-label Name -variable Text -height 5}</pre> <dl> 
<dt>-checkbox <i>list</i></dt> 
<dd>A group of check boxes is created with the <i>-checkbox</i> item. The number of check boxes and their option values are specified with a list assigned to the <i>-choices</i> attribute or via a variable declared with the <i>-choicevariable</i> attribute:</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-checkbox</b> {-label &quot;Font sytle&quot; -variable FontStyle \
               -choices {bold italic underline} -default italic}</pre> <dl> 
 
<dd>If the labels of the check boxes should differ from the option values, their labels can be defined with the <i>-choicelabels</i> attribute:</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-checkbox</b> {-label &quot;Font sytle&quot; -variable FontStyle \
              -choices {bold italic underline} \
              -choicelabels {Bold Italic Underline} \
              -default italic}</pre> <dl> 
 
<dd>In contrast to a radio box group, a check box group allows selecting simultaneously several choice options. The selection is stored for this reason inside the defined variable in form of a list, even if only one choice option has been selected.</dd>
</dl>
<dl> 
<dt>-radiobox <i>list</i></dt> 
<dd>A group of radio boxes is created with the <i>-radiobox</i> item. The number of radio boxes and their option values are specified with a list assigned to the <i>-choices</i> attribute or via a variable declared with the <i>-choicevariable</i> attribute. <p>In contrast to a check box group, a radio box group allows selecting simultaneously only one choice option. The selected option value is stored directly, and not in form of a list, inside the defined variable.</p> </dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-radiobox</b> {-label &quot;Text adjustment&quot; -variable Adjustment \
              -choices {left center right} -default left}</pre> <dl> 
 
<dd>If the labels of the radio boxes should differ from the option values, their labels can be defined with the <i>-choicelabels</i> attribute:</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-radiobox</b> {-label &quot;Text adjustment&quot; -variable Adjustment \
              -choices {left center right} \
              -choicelabels {Left Center Right} -default left}</pre> <dl> 
<dt>-checkbutton <i>list</i></dt> 
<dd>The <i>-checkbutton</i> entry widget allows activating or deactivating a single choice option. The result written into the variable will either be <b>0</b> if the check button was not activated or <b>1</b> if it was activated. An eventually provided default value has also to be either <b>0</b> or <b>1</b>.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-checkbutton</b> {-label Capitalize -variable Capitalize -default 1}</pre> <p>Several types of list and combo boxes are available to handle selection lists.</p>
<dl> 
<dt>-combobox <i>list</i></dt> 
<dd>The combobox is a combination of a normal entry widget together with a drop-down list box. The combobox allows selecting from this drop-down list box a single element. The list of the available elements can be provided either as a list to the <i>-choices</i> attribute, or via a variable that is specified with the <i>-choicevariable</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-combobox</b> {-label &quot;Text size&quot; -variable Size -choices {8 9 10 12 15 18} -default 12}</pre> <dl> 
 
<dd>And here is an example of using a variable to define the selection list:</dd>
</dl> <pre>set TextSizes {8 9 10 12 15 18}
tepam::argument_dialogbox \
   <b>-combobox</b> {-label &quot;Text size&quot; -variable Size -choicevariable TextSizes -default 12}</pre> <dl> 
<dt>-listbox <i>list</i></dt> 
<dd>In contrast to the combo box, the list box is always displayed by the <i>listbox</i> entry widget. Only one element is selectable unless the <i>-multiple_selection</i> attribute is set. The list box height can be selected with the <i>-height</i> attribute. If the height is not explicitly defined, the list box height is automatically adapted to the argument dialog box size. The first example uses a variable to define the available choices:</dd>
</dl> <pre>set set AvailableSizes
for {set k 0} {$k&lt;16} {incr k} {lappend AvailableSizes [expr 1&lt;&lt;$k]}
tepam::argument_dialogbox \
   <b>-listbox</b> {-label &quot;Distance&quot; -variable Distance \
             -choicevariable AvailableSizes -default 6 -height 5}</pre> <dl> 
 
<dd>Here is a multi-element selection example. Please note that also the default selection can contain multiple elements:</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-listbox</b> {-label &quot;Text styles&quot; -variable Styles \
             -choices {bold italic underline overstrike} \
             -choicelabels {Bold Italic Underline Overstrike} \
             -default {bold underline} -multiple_selection 1 \
             -height 3}</pre> <dl> 
<dt>-disjointlistbox <i>list</i></dt> 
<dd>A disjoint list box has to be used instead of a normal list box if the selection order is important. The disjoint list box entry widget has in fact two list boxes, one to select elements and one to display the selected elements in the chosen order. <p>Disjoint listboxes allow always selecting multiple elements. With the exception of the <i>-multiple_selection</i> attribute, disjointed list boxes are accepting the same attributes as the normal listbox, e.g. <i>-height, -choices, -choicevariable, -default</i>.</p> </dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-disjointlistbox</b> {-label &quot;Preferred scripting languages&quot; -variable Languages \
             -comment &quot;Please select your preferred languages in the order&quot; \
             -choices {JavaScript Lisp Lua Octave PHP Perl Python Ruby Scheme Tcl} \
             -default {Tcl Perl Python}}</pre> <p>The file and directory selectors are building a next group of data entry widgets. A paragraph of section <b>Entry Widget Item Attributes</b> explains the widget specific attributes that allow specifying the targeted file types, active directory etc.</p>
<dl> 
<dt>-file <i>list</i></dt> 
<dd>The item <i>-file</i> creates a group composed by an entry widget together with a button that allows opening a file browser. The data type <i>file</i> is automatically selected for this entry if no data type has been explicitly defined with the <i>-type</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-file</b> {-label &quot;Image file&quot; -variable ImageF \
          -filetypes {{&quot;GIF&quot; {*.gif}} {&quot;JPG&quot; {*.jpg}}} \
          -initialfile &quot;picture.gif&quot;}</pre> <dl> 
<dt>-existingfile <i>list</i></dt> 
<dd>The item <i>-existingfile</i> creates a group composed by an entry widget together with a button that allows opening a browser to select an existing file. The data type <i>existingfile</i> is automatically selected for this entry if no data type has been explicitly defined with the <i>-type</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-existingfile</b> {-label &quot;Image file&quot; -variable ImageF \
                  -filetypes {{&quot;GIF&quot; {*.gif}} {&quot;JPG&quot; {*.jpg}}} \
                  -initialfile &quot;picture.gif&quot;}</pre> <dl> 
<dt>-directory <i>list</i></dt> 
<dd>The item <i>-directory</i> creates a group composed by an entry widget together with a button that allows opening a directory browser. The data type <i>directory</i> is automatically selected for this entry if no data type has been explicitly defined with the <i>-type</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-directory</b> {-label &quot;Report directory&quot; -variable ReportDir}</pre> <dl> 
<dt>-existingdirectory <i>list</i></dt> 
<dd>The item <i>-existingdirectory</i> creates a group composed by an entry widget together with a button that allows opening a browser to select an existing directory. The data type <i>existingdirectory</i> is automatically selected for this entry if no data type has been explicitly defined with the <i>-type</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-existingdirectory</b> {-label &quot;Report directory&quot; -variable ReportDir}</pre> <p>Finally, there is a last group of some other special data entry widgets.</p>
<dl> 
<dt>-color <i>list</i></dt> 
<dd>The color selector is composed by an entry widget together with a button that allows opening a color browser. The data type <i>color</i> is automatically selected for this entry widget type if no data type has been explicitly defined with the <i>-type</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-color</b> {-label &quot;Background color&quot; -variable Color -default red}</pre> <dl> 
<dt>-font <i>list</i></dt> 
<dd>The font selector is composed by an entry widget together with a button that allows opening a font browser. The data type <i>font</i> is automatically selected for this entry widget type if no data type has been explicitly defined with the <i>-type</i> attribute. The entry widget displays an example text in the format of the selected font. <p>The font browser allows selecting by default the font families provided by the <b>font families</b> Tk command as well as a reasonable set of different font sizes between 6 points and 40 points. Different sets of font families and font sizes can be specified respectively via the <i>-font_families</i> or <i>-font_sizes</i> attributes.</p> <p>If no default font is provided via the <i>-default</i> attribute, the default font of the label widget to display the selected font will be used as default selected font. If the font family of this label widget is not part of the available families the first available family is used as default. If the font size of this label widget is not part of the available sizes the next close available size is selected as default size.</p> </dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-font</b> {-label &quot;Font&quot; -variable Font \
          -font_sizes {8 10 12 16} \
          -default {Arial 20 italic}}</pre> <h3>ENTRY WIDGET ITEM ATTRIBUTES</h3>
<p>All the entry widget items are accepting the following attributes:</p>
<dl> 
<dt>-text <i>string</i></dt> 
<dd>Eventual descriptions and comments specified with the <i>-text</i> attribute are displayed above the entry widget.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -entry {<b>-text &quot;Please enter your name bellow&quot;</b> -variable Name}</pre> <dl> 
<dt>-label <i>string</i></dt> 
<dd>The label attribute creates left to the entry widget a label using the provided string as label text:</dd>
</dl> <pre>tepam::argument_dialogbox \
   -entry {<b>-label Name</b> -variable Name}</pre> <dl> 
<dt>-variable <i>string</i></dt> 
<dd>All entry widgets require a specified variable. After accepting the entered information with the OK button, the entry widget data is stored inside the defined variables.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -existingdirectory {-label &quot;Report directory&quot; <b>-variable ReportDir</b>}</pre> <dl> 
<dt>-default <i>string</i></dt> 
<dd>Eventual default data for the entry widgets can be provided via the <i>-default</i> attribute. The default value is overridden if an argument dialog box with a defined context is called another time. The value acknowledged in a previous call will be used in this case as default value.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -checkbox {-label &quot;Font sytle&quot; -variable FontStyle \
               -choices {bold italic underline} <b>-default italic</b>}</pre> <dl> 
<dt>-optional <b>0</b>|<b>1</b></dt> 
<dd>Data can be specified as optional or mandatory with the <i>-optional</i> attribute that requires either <b>0</b> (mandatory) or <b>1</b> (optional) as attribute data. <p>In case an entry is optional and no data has been entered, e.g. the entry contains an empty character string, the entry will be considered as undefined and the assigned variable will not be defined.</p> </dd>
</dl> <pre>tepam::argument_dialogbox \
   -entry {-label &quot;City&quot; -variable start_city -type string} \
   -entry {-label &quot;Street&quot; -variable start_street -type string <b>-optional 0</b>} \
   -entry {-label &quot;Street number&quot; -variable start_street_nbr -type integer <b>-optional 1</b>} \</pre> <dl> 
<dt>-type <i>string</i></dt> 
<dd>If the data type is defined with the <i>-type</i> attribute the argument dialog box will automatically perform a data type check after acknowledging the entered values and before the dialog box is closed. If a type incompatible value is found an error message box appears and the user can correct the value. <p>The argument dialog box accepts all types that have been specified by the TEPAM package and that are also used by <b>tepam::procedure</b> (see the <i>tepam::procedure reference manual</i>).</p> <p>Some entry widgets like the file and directory widgets, as well as the color and font widgets are specifying automatically the default data type if no type has been specified explicitly with the <i>-type</i> attribute.</p> </dd>
</dl> <pre>tepam::argument_dialogbox \
   <b>-entry</b> {-label &quot;Street number&quot; -variable start_street_nbr <b>-type integer</b>} \</pre> <dl> 
<dt>-range <i>string</i></dt> 
<dd>Values can be constrained with the <i>-range</i> attribute. The valid range is defined with a list containing the minimum valid value and a maximum valid value. <p>The <i>-range</i> attribute has to be used only for numerical arguments, like integers and doubles.</p> </dd>
</dl> <pre>tepam::argument_dialogbox \
   -entry {-label Month -variable Month -type integer <b>-range {1 12}</b>}</pre> <dl> 
<dt>-validatecommand <i>string</i></dt> 
<dd>Custom argument value validations can be performed via specific validation commands that are defined with the <i>-validatecommand</i> attribute. The provided validation command can be a complete script in which the pattern <i>%P</i> is placeholder for the argument value that has to be validated.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -entry {-label &quot;Your comment&quot; -variable YourCom \
           <b>-validatecommand</b> &quot;IllegalWordDetector %P&quot;}</pre> <dl> 
 
<dd>While the purpose of this custom argument validation attribute is the validation of a specific argument, there is also a global data validation attribute <i>-validatecommand</i> that allows performing validation that involves multiple arguments.</dd>
</dl>
<dl> 
<dt>-validatecommand_error_text <i>string</i></dt> 
<dd>This attribute allows overriding the default error message for a custom argument validation (defined by <i>-validatecommand</i>).</dd>
</dl>
<p>Some other attributes are supported by the list and combo boxes as well as by the radio and check buttons.</p>
<dl> 
<dt>-choices <i>string</i></dt> 
<dd>Choice lists can directly be defined with the <i>-choices</i> attribute. This way to define choice lists is especially adapted for smaller, fixed selection lists.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -listbox {-label &quot;Text styles&quot; -variable Styles \
             <b>-choices {bold italic underline}</b> -default underline</pre> <dl> 
<dt>-choicelabels <i>string</i> <i>(only check and radio buttons)</i></dt> 
<dd>If the labels of the check and radio boxes should differ from the option values, they can be defined with the <i>-choicelabels</i> attribute:</dd>
</dl> <pre>tepam::argument_dialogbox \
   -checkbox {-label &quot;Font sytle&quot; -variable FontStyle \
              -choices {bold italic underline} \
              <b>-choicelabels {Bold Italic Underline}</b></pre> <dl> 
<dt>-choicevariable <i>string</i></dt> 
<dd>Another way to define the choice lists is using the <i>-choicevariable</i> attribute. This way to define choice lists is especially adapted for huge and eventually variable selection lists.</dd>
</dl> <pre>set TextSizes {8 9 10 12 15 18}
tepam::argument_dialogbox \
   -combobox {-label &quot;Text size&quot; -variable Size <b>-choicevariable TextSizes</b>}</pre> <dl> 
<dt>-multiple_selection <b>0</b>|<b>1</b></dt> 
<dd>The list box item (<b>-listbox</b>) allows by default selecting only one list element. By setting the <i>-multiple_selection</i> attribute to <b>1</b>, multiple elements can be selected.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -listbox {-label &quot;Text styles&quot; -variable Styles \
             -choices {bold italic underline} -default underline \
             <b>-multiple_selection 1</b> -height 3}</pre> <p>Some additional attributes are supported by the file and directory selection widgets.</p>
<dl> 
<dt>-filetypes <i>string</i></dt> 
<dd>The file type attribute is used by the <b>-file</b> and <b>-existingfile</b> items to define the file endings that are searched by the file browser.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -file {-label &quot;Image file&quot; -variable ImageF \
          <b>-filetypes {{&quot;GIF&quot; {*.gif}} {&quot;JPG&quot; {*.jpg}}}</b>}</pre> <dl> 
<dt>-initialfile <i>string</i></dt> 
<dd>The initial file used by the file browsers of the <b>-file</b> and <b>-existingfile</b> widgets are by default the file defined with the <i>-default</i> attribute, unless a file is specified with the <i>-initialfile</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -file {-variable ImageF <b>-initialfile &quot;picture.gif&quot;</b>}</pre> <dl> 
<dt>-activedir <i>string</i></dt> 
<dd>The <i>-activedir</i> attribute will override the default active search directory used by the file browsers of all file and directory entry widgets. The default active search directory is defined by the directory of a specified initial file (<i>-initialfile</i>) if defined, and otherwise by the directory of the default file/directory, specified with the <i>-default</i> attribute.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -file &quot;-variable ImageF <b>-activedir $pwd</b>&quot;</pre> <p>Finally, there is a last attribute supported by some widgets:</p>
<dl> 
<dt>-height <i>string</i></dt> 
<dd>All widgets containing a selection list (<b>-listbox</b>, <b>-disjointlistbox</b>, <b>-font</b>) as well as the multi line <b>-text</b> widget are accepting the <i>-height</i> attribute that defines the number of displayed rows of the selection lists.</dd>
</dl> <pre>tepam::argument_dialogbox \
   -listbox {-label &quot;Text size&quot; -variable Size \
             -choices {8 9 10 12 15 18} -default 12 <b>-height 3</b>}</pre> <dl> 
 
<dd>If the no height has been explicitly specified the height of the widget will be dynamically adapted to the argument dialog box size.</dd>
</dl> <h2>APPLICATION SPECIFIC ENTRY WIDGETS</h2>
<p>An application specific entry widget can be made available to the argument dialog box by adding a dedicated procedure to the <b>tepam</b> namespace. This procedure has three arguments; the first one is the widget path, the second one a subcommand and the third argument has various purposes:</p> <pre><i>proc</i> tepam::ad_form(&lt;WidgetName&gt;) {W Command {Par &quot;&quot;}} {
   <i>upvar Option Option; # if required</i>
   <i>variable argument_dialogbox; # if required</i>
   switch $Command {
      &quot;create&quot; &lt;CreateCommandSequence&gt;
      &quot;set_choice&quot; &lt;SetChoiceCommandSequence&gt;
      &quot;set&quot; &lt;SetCommandv&gt;
      &quot;get&quot; &lt;GetCommandSequence&gt;
   }
}</pre><p><b>Argument_dialogbox</b> takes care about the <i>-label</i> and <i>-text</i> attributes for all entry widgets. For any data entry widget it creates a frame into which the data entry widget components can be placed. The path to this frame is provided via the <i>W</i> argument.</p><p>The entry widget procedure has to support 3 mandatory and an optional command that are selected via the argument <i>Command</i>:</p>
<dl> 
<dt><i>create</i></dt> 
<dd>The entry widget is called a first time with the command <i>create</i> to build the data entry widget. <p>The frames that are made available by <b>argument_dialogbox</b> for the entry widgets are by default only extendable in the X direction. To make them also extendable in the Y direction, for example for extendable list boxes, the command <b>ad_form(make_expandable) $W</b> has to be executed when an entry widget is built.</p> </dd> 
<dt><i>set_choice</i></dt> 
<dd>The entry widget procedure is only called with the <i>set_choice</i> command if the <i>-choices</i> or <i>-choicevariable</i> has been specified. The command is therefore only relevant for list and combo boxes. <p>The available selection list that is either specified with the <i>-choices</i> or <i>-choicevariable</i> attribute is provided via the <i>Par</i> argument to the entry widget procedure. This list can be used to initialize an available choice list.</p> </dd> 
<dt><i>set</i></dt> 
<dd>If a default value is either defined via the <i>-default</i> attribute or via a preceding call the entry widget procedure is called with the <i>set</i> command. The argument <i>Par</i> contains in this case the value to which the entry widget has to be initialized.</dd> 
<dt><i>get</i></dt> 
<dd>The entry widget procedure command <i>get</i> has to return the current value of the entry widget.</dd>
</dl>
<p>Eventually specified entry widget item attributes are available via the <b>Option</b> array variable of the calling procedure. This variable becomes accessible inside the entry widget procedure via the <b>upvar</b> command.</p>
<p>There may be a need to store some information in a variable. The array variable <b>argument_dialogbox</b> has to be used for this purpose together with array indexes starting with <i>&quot;$W,&quot;</i>, e.g. <i>argument_dialogbox($W,values)</i>.</p>
<p>Examples of entry widget procedures are directly provided by the TEPAM package source file that specifies the standard entry widget procedures. The simplest procedure is the one for the basic <i>entry</i> widget:</p> <pre>proc tepam::ad_form(entry) {W Command {Par &quot;&quot;}} {
   switch $Command {
      &quot;create&quot; {pack [entry \$W.entry] -fill x \
                        -expand yes -pady 4 -side left}
      &quot;set&quot; {\$W.entry insert 0 $Par}
      &quot;get&quot; {return [\$W.entry get]}
   }
}</pre><p>It is also possible to relay on an existing entry widget procedure to derive a new, more specific one. The <i>radiobox</i> widget is used for example, to create a new entry widget that allows selecting either <i>left</i>, <i>center</i> or <i>right</i>. The original <i>radiobox</i> widget is called with the <i>set_choice</i> command immediately after the <i>create</i> command, to define the fixed list of selection options.</p><pre>proc tepam::ad_form(rcl) {W Command {Par &quot;&quot;}} {
   set Res [ad_form(radiobox) $W $Command $Par]
   if {$Command==&quot;create&quot;} {
      ad_form(radiobox) $W set_choice {left center right}
   }
   return $Res
}</pre><p>Please consult the TEPAM package source file to find additional and more complex examples of entry widget procedures.</p><h2>VARIABLES</h2>
<p>The <b>argument_dialogbox</b> is using two variables inside the namespace <b>::tepam</b>:</p>
<dl> 
<dt><b>argument_dialogbox</b></dt> 
<dd>Application specific entry widget procedures can use this array variable to store their own data, using as index the widget path provided to the procedure, e.g. <i>argument_dialogbox($W,&lt;sub_index&gt;)</i>.</dd> 
<dt><b>last_parameters</b></dt> 
<dd>This array variable is only used by an argument dialog box if its context has been specified via the <i>-context</i> attribute. The argument dialog box position and size as well as its entered data are stored inside this variable if the data are acknowledged and the form is closed. This allows the form to restore its previous state once it is called another time. <p>To reuse the saved parameters not just in the actual application session but also in another one, it is sufficient to store the <b>last_parameter</b> array variable contents in a configuration file which is loaded the next time an application is launched.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>tepam(3tcl), tepam::procedure(3tcl)</p> <h2>KEYWORDS</h2>
<p>data entry form, parameter entry form</p> <h2>CATEGORY</h2>
<p>Argument entry form, mega widget</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2013, Andreas Drollinger
</pre>
