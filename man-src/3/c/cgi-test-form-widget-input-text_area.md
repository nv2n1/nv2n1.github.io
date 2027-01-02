---
title: "CGI::Test::Form::Widget::Input::Text_Area(3)"
name: "cgi-test-form-widget-input-text_area"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-input-text_area/"
description: "CGI::Test::Form::Widget::Input::Text_Area – A text area"
---

<p>CGI::Test::Form::Widget::Input::Text_Area – A text area</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Input
 # $form is a CGI::Test::Form
 my $comments = $form-&gt;input_by_name("comments");
 $comments-&gt;append(&lt;&lt;EOM);
 -- 
 There's more than one way to do it.
     --Larry Wall
 EOM</code></pre><h2>DESCRIPTION</h2>
<p>This class models a text area, where users can type text.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Input, with the following additional attributes:</p>
<dl> 
<dt>&quot;columns&quot;</dt> 
<dd>Amount of displayed columns.</dd> 
<dt>&quot;rows&quot;</dt> 
<dd>Amount of displayed text rows.</dd> 
<dt>&quot;wrap_mode&quot;</dt> 
<dd>The selected work wrapping mode.</dd>
</dl> <h2>BUGS</h2>
<p>Does not handle &quot;wrap_mode&quot; and &quot;columns&quot; yet. There is actually some work done by the browser when the wrapping mode is set to &quot;hard&quot;, which alters the value transmitted back to the script upon submit.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Input</b>(3).</p>
