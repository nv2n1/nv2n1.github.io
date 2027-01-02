---
title: "CGI::Test::Form::Widget::Input(3)"
name: "cgi-test-form-widget-input"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-input/"
description: "CGI::Test::Form::Widget::Input – Abstract representation of an input field"
---

<p>CGI::Test::Form::Widget::Input – Abstract representation of an input field</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget</code></pre><h2>DESCRIPTION</h2>
<p>This class is the abstract representation of a text input field, i.e. a text field, a password field, a file upload field or a text area.</p>
<p>To simulate user input in those fields, there are a set of routines to &quot;prepend()&quot;, &quot;append()&quot;, &quot;replace()&quot;, &quot;clear()&quot; or even run existing text through &quot;filter()&quot;.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget, with the following additions:</p> <h3>Attribute Setting</h3>
<p>There are a number of convenience routines that are wrappers on &quot;set_value()&quot;:</p>
<dl> 
<dt>&quot;append&quot; <i>string</i></dt> 
<dd>Appends the <i>string</i> text to the existing text.</dd> 
<dt>&quot;clear&quot;</dt> 
<dd>Clears existing text.</dd> 
<dt>&quot;filter&quot; <i>filter_routine</i></dt> 
<dd>Runs existing text through the given <i>filter_routine</i>. The $_ variable is set to the whole text value, and is made available to the filter. Hence you may write:  <pre>    $input-&gt;filter(sub { s/this/that/g });
    </pre> <p>to replace all instances of &quot;this&quot; by &quot;that&quot; within the input text.</p> </dd> 
<dt>&quot;prepend&quot; <i>string</i></dt> 
<dd>Prepends the <i>string</i> text to the existing text.</dd> 
<dt>&quot;replace&quot; <i>string</i></dt> 
<dd>Replaces the existing text with <i>string</i>.</dd>
</dl> <h3>Widget Classification Predicates</h3>
<p>There are additional predicates to distinguish between the various input fields:</p>
<dl> 
<dt>&quot;is_area&quot;</dt> 
<dd>Returns <i>true</i> for a text area.</dd> 
<dt>&quot;is_field&quot;</dt> 
<dd>Returns <i>true</i> for a pure text field.</dd> 
<dt>&quot;is_file&quot;</dt> 
<dd>Returns <i>true</i> for a file upload field (text field with browser support for file selection).</dd> 
<dt>&quot;is_password&quot;</dt> 
<dd>Returns <i>true</i> for a password field (text field with input masked by GUI).</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget</b>(3), <b>CGI::Test::Form::Widget::Input::File</b>(3), <b>CGI::Test::Form::Widget::Input::Password</b>(3), <b>CGI::Test::Form::Widget::Input::Text_Area</b>(3), <b>CGI::Test::Form::Widget::Input::Text_Field</b>(3).</p>
