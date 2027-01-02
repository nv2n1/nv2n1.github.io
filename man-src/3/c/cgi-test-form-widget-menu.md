---
title: "CGI::Test::Form::Widget::Menu(3)"
name: "cgi-test-form-widget-menu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-menu/"
description: "CGI::Test::Form::Widget::Menu – Abstract representation of a menu"
---

<p>CGI::Test::Form::Widget::Menu – Abstract representation of a menu</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget</code></pre><h2>DESCRIPTION</h2>
<p>This class is the abstract representation of a menu from which one can choose one or several items, i.e. either a popup menu or a scrollable list (with possibly multiple selections).</p>
<p>There is an interface to query the selected items, get at the presented labels and associated values, and naturally &quot;select()&quot; or &quot;unselect()&quot; items.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget, with the following additions:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;known_values&quot;</dt> 
<dd>An hash reference, recording valid menu values, as tuples (<i>value</i> =&gt; <i>count</i>), with <i>count</i> set to the number of times the same value is re-used amongst the proposed options.</dd> 
<dt>&quot;multiple&quot;</dt> 
<dd>Whether menu allows multiple selections.</dd> 
<dt>&quot;option_labels&quot;</dt> 
<dd>A list reference, providing the labels to choose from, in the order in which they appear. The retained labels are either the content of the &lt;OPTION&gt; elements, or the value of their &quot;label&quot; attribute, when specified.</dd> 
<dt>&quot;option_values&quot;</dt> 
<dd>A list reference, providing the underlying values that the user chooses from when he selects labels, in the order in which they appear in the menu.</dd> 
<dt>&quot;selected&quot;</dt> 
<dd>An hash reference, whose keys are the selected values.</dd> 
<dt>&quot;selected_count&quot;</dt> 
<dd>The amount of currently selected items.</dd>
</dl> <h3>Attribute Setting</h3>
<dl> 
<dt>&quot;select&quot; <i>value</i></dt> 
<dd>Mark the option <i>value</i> as selected. If &quot;multiple&quot; is false, any previously selected value is automatically unselected. <p>Note that this takes a <i>value</i>, not a <i>label</i>.</p> </dd> 
<dt>&quot;unselect&quot; <i>value</i></dt> 
<dd>Unselect an option <i>value</i>. It is not possible to do that on a popup menu: you must &quot;select&quot; another item to unselect any previously selected one.</dd>
</dl> <h3>Menu Probing</h3>
<dl> 
<dt>&quot;is_selected&quot; <i>value</i></dt> 
<dd>Test whether an option <i>value</i> is currently selected or not. This is not testing a label, but a value, which is what the script will get back eventually: labels are there for human consumption only.</dd>
</dl> <h3>Widget Classification Predicates</h3>
<p>There is an additional predicate to distinguish between a popup menu (single selection mandatory) from a scrolling list (multiple selection allowed, and may select nothing).</p>
<dl> 
<dt>&quot;is_popup&quot;</dt> 
<dd>Returns <i>true</i> for a popup menu.</dd>
</dl> <h3>Miscellaneous Features</h3>
<p>Although documented, those features are more targetted for internal use...</p>
<dl> 
<dt>&quot;set_selected&quot; <i>value</i>, <i>flag</i></dt> 
<dd>Change the selection status of an option <i>value</i>. <p>You should use the &quot;select&quot; and &quot;unselect&quot; convenience routines instead of calling this feature.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget</b>(3), <b>CGI::Test::Form::Widget::Menu::List</b>(3), <b>CGI::Test::Form::Widget::Menu::Popup</b>(3).</p>
