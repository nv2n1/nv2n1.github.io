---
title: "CGI::Test::Form::Widget::Input::Password(3)"
name: "cgi-test-form-widget-input-password"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-input-password/"
description: "CGI::Test::Form::Widget::Input::Password – A password field"
---

<p>CGI::Test::Form::Widget::Input::Password – A password field</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Input
 # $form is a CGI::Test::Form
 my $passwd = $form-&gt;input_by_name("password");
 $passwd-&gt;replace("foobar");</code></pre><h2>DESCRIPTION</h2>
<p>This class models a password field, which is a text field whose input is masked by the browser, but which otherwise behaves like a regular text field.</p>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Input::Text_Field.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Input</b>(3).</p>
