---
title: "CGI::Test::Form::Widget(3)"
name: "cgi-test-form-widget"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget/"
description: "CGI::Test::Form::Widget – Ancestor of all form widget classes"
---

<p>CGI::Test::Form::Widget – Ancestor of all form widget classes</p> <h2>SYNOPSIS</h2>
<pre><code> # Deferred class, only heirs can be created</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;CGI::Test::Form::Widget&quot; class is deferred. It is an abstract representation of a &lt;FORM&gt; widget, i.e. a graphical control element like a popup menu or a submit button.</p>
<p>Here is an outline of the class hierarchy tree, with the leading &quot;CGI::Test::Form::&quot; string stripped for readability, and a trailing &quot;*&quot; indicating deferred classes:</p>

<pre>    Widget*
    . Widget::Box*
    . . Widget::Box::Check
    . . Widget::Box::Radio
    . Widget::Button*
    . . Widget::Button::Plain
    . . Widget::Button::Submit
    . .   Widget::Button::Image
    . . Widget::Button::Reset
    . Widget::Hidden
    . Widget::Input*
    . . Widget::Input::Text_Area
    . . Widget::Input::Text_Field
    . .   Widget::Input::File
    . .   Widget::Input::Password
    . Widget::Menu*
    . . Widget::Menu::List
    . . Widget::Menu::Popup
</pre>
<p>Only leaf nodes are concrete classes, and there is one such class for each known control type that can appear in the &lt;FORM&gt; element.</p>
<p>Those classes are constructed as needed by &quot;CGI::Test&quot;. They are the programmatic artefacts which can be used to manipulate those graphical elements, on which you would otherwise click and fill within a browser.</p> <h2>INTERFACE</h2>
<p>This is the interface defined at the &quot;CGI::Test::Form::Widget&quot; level, and which is therefore common to all classes in the hierarchy. Each subclass may naturally add further specific features.</p>
<p>It is very important to stick to using common widget features when writing a matching callback for the &quot;widgets_matching&quot; routine in &quot;CGI::Test::Form&quot;, or you run the risk of getting a runtime error since Perl is not statically typed.</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;form&quot;</dt> 
<dd>The &quot;CGI::Test::Form&quot; to which this widget belongs.</dd> 
<dt>&quot;gui_type&quot;</dt> 
<dd>A human readable description of the widget, as it would appear on a GUI, like &quot;popup menu&quot; or &quot;radio button&quot;. Meant for logging only, not to determine the object type.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>The CGI parameter name.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>The current CGI parameter value.</dd>
</dl> <h3>Attribute Setting</h3>
<dl> 
<dt>&quot;set_value&quot; <i>new_value</i></dt> 
<dd>Change the &quot;value&quot; attribute to <i>new_value</i>. The widget must not be &quot;is_read_only&quot; nor &quot;is_disabled&quot;.</dd>
</dl> <h3>Widget Modification Predicates</h3>
<p>Those predicates may be used to determine whether it is possible to change the value of a widget from the user interface.</p>
<dl> 
<dt>&quot;is_disabled&quot;</dt> 
<dd>When <i>true</i>, the widget is disabled, i.e. not available for editing. It would typically appear as being <i>grayed out</i> within a browser. <p>This predicate is not architecturally defined: a widget may or may not be marked as disabled in HTML via a suitable attribute.</p> </dd> 
<dt>&quot;is_mutable&quot; [<i>warn_flag</i>]</dt> 
<dd>Test whether widget can change value. Returns <i>false</i> when the widget &quot;is_read_only&quot; or &quot;is_disabled&quot;. <p>When the optional <i>warn_flag</i> is true, &quot;carp&quot; is called to emit a warning from the perspective of the caller.</p> </dd> 
<dt>&quot;is_read_only&quot;</dt> 
<dd>When <i>false</i>, the &quot;value&quot; parameter can be changed with &quot;set_value&quot;. This is an architecturally defined predicate, i.e. its value depends only on the widget type.</dd>
</dl> <h3>Widget Classification Predicates</h3>
<p>Those predicates may be used to determine the overall widget type. The classification is rather high level and only helps determining the kind of calls that may be used on a given widget object.</p>
<dl> 
<dt>&quot;is_box&quot;</dt> 
<dd>Returns true for radio buttons and checkboxes.</dd> 
<dt>&quot;is_button&quot;</dt> 
<dd>Returns true for all buttons that are not boxes.</dd> 
<dt>&quot;is_file&quot;</dt> 
<dd>Returns true for a <i>file upload</i> widget, which allows file selection.</dd> 
<dt>&quot;is_hidden&quot;</dt> 
<dd>Returns true for hidden fields, which have no graphical representation by definition.</dd> 
<dt>&quot;is_input&quot;</dt> 
<dd>Returns true for all input fields, where the user can type text.</dd> 
<dt>&quot;is_menu&quot;</dt> 
<dd>Returns true for popup menus and scrolling lists.</dd>
</dl> <h3>Miscellaneous Features</h3>
<p>Although documented, those features are more targetted for internal use...</p>
<dl> 
<dt>&quot;delete&quot;</dt> 
<dd>Breaks circular references. This is normally done by the &quot;delete&quot; routine on the enclosing form.</dd> 
<dt>&quot;is_submitable&quot;</dt> 
<dd>Returns <i>true</i> when the name/value tupple of this widget need to be part of the submitted parameters. The rules for determining the submitable nature of a widget vary depending on the widget type.</dd> 
<dt>&quot;reset_state&quot;</dt> 
<dd>Reset the widget's &quot;value&quot; to the one it had initially. Invoked internally when a reset button is pressed.</dd> 
<dt>&quot;submit_tuples&quot;</dt> 
<dd>For submitable widgets, return the list of (name =&gt; value) tupples that should be part of the submitted data. Widgets like scrolling list may return more than one tuple. <p>This routine is invoked to compute the parameter list that must be sent back when pressing a submit button.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form</b>(3), <b>CGI::Test::Form::Widget::Box</b>(3), <b>CGI::Test::Form::Widget::Button</b>(3), <b>CGI::Test::Form::Widget::Input</b>(3), <b>CGI::Test::Form::Widget::Hidden</b>(3), <b>CGI::Test::Form::Widget::Menu</b>(3).</p>
