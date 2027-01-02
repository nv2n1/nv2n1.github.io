---
title: "CGI::Test::Form::Widget::Input::File(3)"
name: "cgi-test-form-widget-input-file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-input-file/"
description: "CGI::Test::Form::Widget::Input::File – A file upload control"
---

<p>CGI::Test::Form::Widget::Input::File – A file upload control</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Input
 # $form is a CGI::Test::Form
 my $upload = $form-&gt;input_by_name("upload");
 $upload-&gt;replace("/tmp/file");</code></pre><h2>DESCRIPTION</h2>
<p>This class models a file upload control, which is a text field to enter a file name, with a little &quot;browse&quot; control button nearby that allows the user to select a file via a GUI...</p>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Input::Text_Field.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Input</b>(3).</p>
