---
title: "CGI::Test::Form::Widget::Input::Text_Field(3)"
name: "cgi-test-form-widget-input-text_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-input-text_field/"
description: "CGI::Test::Form::Widget::Input::Text_Field – A text field"
---

<p>CGI::Test::Form::Widget::Input::Text_Field – A text field</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Input
 # $form is a CGI::Test::Form
 my $desc = $form-&gt;input_by_name("description");
 $desc-&gt;replace("small and beautiful");</code></pre><h2>DESCRIPTION</h2>
<p>This class models a single-line text field, where users can type text.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Input, with the following additional attributes:</p>
<dl> 
<dt>&quot;max_length&quot;</dt> 
<dd>The maximum allowed text length within the field. If not defined, it means the length is not limited.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>The size of the displayed text field, in characters. The text held within the field can be much larger than that, however.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Input</b>(3).</p>
