---
title: "iwidgets_disjointlistbox(3)"
name: "iwidgets_disjointlistbox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_disjointlistbox/"
description: "iwidgets::disjointlistbox – Create and manipulate a disjointlistbox widget"
---

<p>iwidgets::disjointlistbox – Create and manipulate a disjointlistbox widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::disjointlistbox pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Disjointlistbox</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground    selectBorderWidth   selectForeground</b>
<b>activeForeground    activeRelief        background</b>
<b>borderWidth         buttonPlacement     clientData</b>
<b>cursor              foreground          highlightColor</b>
<b>highlightThickness  disabledForeground  elementBorderWidth</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>lhsButtonLabel</b> <b>rhsButtonLabel</b></pre>
<p>See the &quot;button&quot; widget manual entry for details on the above associated options.</p>

<pre><b>labelFont</b> <b>lhsLabelText</b> <b>rhsLabelText</b></pre>
<p>See the &quot;label&quot; widget manual entry for details on the above associated options.</p>

<pre><b>jump</b> <b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget class manual entry for details on the above associated options.</p>

<pre><b>textBackground</b> <b>textFont</b>
<b>lhsItems</b> <b>rhsItems</b></pre>
<p>See the &quot;scrolledlistbox&quot; widget manual entry for details on the above associated options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>buttonPlacement</b>
Class:	<b>ButtonPlacement</b>
Command-Line Switch:	<b>-buttonplacement</b></pre>
<dl> 
 
<dd>Specifies the placement of the insertion and removal buttons relative to the scrolledlistbox widgets<b>n</b>, <b>bottom</b>, or <b>center</b>. The default is bottom.</dd>
</dl>

<pre>Name:	<b>lhsLabelText</b>
Class:	<b>LabelText</b>
Command-Line Switch:	<b>-lhslabeltext</b></pre>
<dl> 
 
<dd>Specifies the text for the label of the lhs scrolledlistbox. The default is &quot;Available&quot;.</dd>
</dl>

<pre>Name:	<b>rhsLabelText</b>
Class:	<b>LabelText</b>
Command-Line Switch:	<b>-rhslabeltext</b></pre>
<dl> 
 
<dd>Specifies the text for the label of the rhs scrolledlistbox. The default is &quot;Available&quot;.</dd>
</dl>

<pre>Name:	<b>lhsButtonLabel</b>
Class:	<b>LabelText</b>
Command-Line Switch:	<b>-lhsbuttonlabel</b></pre>
<dl> 
 
<dd>Specifies the text for the button of the lhs scrolledlistbox. The default is &quot;Insert &gt;&gt;&quot;.</dd>
</dl>

<pre>Name:	<b>rhsButtonLabel</b>
Class:	<b>LabelText</b>
Command-Line Switch:	<b>-rhsbuttonlabel</b></pre>
<dl> 
 
<dd>Specifies the text for the button of the rhs scrolledlistbox. The default is &quot;&lt;&lt; Remove&quot;.</dd>
</dl>

<pre>Name:	<b>lhsSortOption</b>
Class:	<b>LhsSortOption</b>
Command-Line Switch:	<b>-lhssortoption</b></pre>
<dl> 
 
<dd>Specifies the sort function to be applied to the lhs scrolledlistbox after items are inserted. Accepts the same sort options as the scrolledlistbox sort method (Tcl's lsort command). If &quot;none&quot; is specified, the inserted items are appended to the end of the list, and no sorting is performed. The default is &quot;increasing&quot;.</dd>
</dl>

<pre>Name:	<b>rhsSortOption</b>
Class:	<b>RhsSortOption</b>
Command-Line Switch:	<b>-rhssortoption</b></pre>
<dl> 
 
<dd>Specifies the sort function to be applied to the rhs scrolledlistbox after items are inserted. Accepts the same sort options as the scrolledlistbox sort method (Tcl's lsort command). If &quot;none&quot; is specified, the inserted items are appended to the end of the list, and no sorting is performed. The default is &quot;increasing&quot;.</dd>
</dl>

<h2>DESCRIPTION</h2>
<p>The <b>iwidgets::disjointlistbox</b> command creates a disjoint pair of listboxs similar to the OSF/Motif &quot;Book&quot; printing dialog of the &quot;FrameMaker&quot; program. It is implementation constists of a two Scrolledlistboxs, 2 buttons, and 2 labels.</p>
<p>The disjoint behavior of this widget exists between the interaction of the two Scrolledlistboxes with one another. That is, a given instance of a Disjointlistbox will never exist, without the aid of a hack magician, which has Scrolledlistbox widgets with items in common. That means the relationship between the two is maintained similar to that of disjoint sets.</p>
<p>Users may transfer items between the two Listbox widgets using the the two buttons.</p>
<p>Options exists which include the ability to configure the &quot;items&quot; displayed by the 2 Scrolledlistboxes and to control the placement of the insertion and removal buttons.</p> <h2>METHODS</h2>
<p>The <b>iwidgets::disjointlistbox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for disjointlistbox widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::disjointlistbox</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::disjointlistbox</b> command.</dd> 
<dt><i>pathName </i><b>setlhs</b></dt> 
<dd>Set the current contents of the left-most Scrolledlistbox with the input list of items. Removes all (if any) items from the right-most Scrolledlistbox which exist in the input list option to maintain the disjoint property between the two</dd> 
<dt><i>pathName </i><b>setrhs</b></dt> 
<dd>Set the current contents of the right-most Scrolledlistbox with the input list of items. Removes all (if any) items from the left-most Scrolledlistbox which exist in the input list option to maintain the disjoint property between the two</dd> 
<dt><i>pathName </i><b>getlhs</b></dt> 
<dd>Returns the current contents of the left-most Scrolledlistbox</dd> 
<dt><i>pathName </i><b>getrhs</b></dt> 
<dd>Returns the current contents of the right-most Scrolledlistbox</dd> 
<dt><i>pathName </i><b>insertlhs</b></dt> 
<dd>Add the input list of items to the current contents of the left-most Scrolledlistbox. Removes all (if any) items from the right-most Scrolledlistbox which exist in the input list option to maintain the disjoint property between the two</dd> 
<dt><i>pathName </i><b>insertrhs</b></dt> 
<dd>Add the input list of items to the current contents of the right-most Scrolledlistbox. Removes all (if any) items from the left-most Scrolledlistbox which exist in the input list option to maintain the disjoint property between the two.</dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>lhs</b>
Class:	<b>Scrolledlistbox</b></pre>
<dl> 
 
<dd>The lhs component is the scrolledlistbox for the rhs button. See the &quot;scrolledlistbox&quot; widget manual entry for details on the lhs component item.</dd>
</dl>

<pre>Name:	<b>rhs</b>
Class:	<b>Scrolledlistbox</b></pre>
<dl> 
 
<dd>The rhs component is the scrolledlistbox for the rhs button. See the &quot;scrolledlistbox&quot; widget manual entry for details on the rhs component item.</dd>
</dl>

<pre>Name:	<b>lhsbutton</b>
Class:	<b>utton</b></pre>
<dl> 
 
<dd>The lhsbutton component is the button for users to remove selected items from the lhs Scrolledlistbox. See the &quot;button&quot; widget manual entry for details on the lhs button component.</dd>
</dl>

<pre>Name:	<b>rhsbutton</b>
Class:	<b>Button</b></pre>
<dl> 
 
<dd>The rhsbutton component is the button for users to remove selected items from the rhs Scrolledlistbox. See the &quot;button&quot; widget manual entry for details on the rhs button component.</dd>
</dl>

<pre>Name:	<b>lhsCount</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The lhsCount component is the label for displaying a count of the current items in the Scrolledlistbox. See the &quot;Label&quot; widget manual entry for details on the lhsCount label component.</dd>
</dl>

<pre>Name:	<b>rhsCount</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The rhsCount component is the label for displaying a count of the current items in the Scrolledlistbox. See the &quot;Label&quot; widget manual entry for details on the rhsCount label component.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::disjointlistbox .dlb
pack .dlb -padx 10 -pady 10 -fill both -expand yes </pre>  <h2>AUTHOR(S)</h2>
<p>John A. Tucker <br/>
</p>
<p>Anthony Parent</p> <h2>KEYWORDS</h2>
<p>disjointlistbox, widget</p>
