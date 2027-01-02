---
title: "CGI::Test::Form::Widget::Button::Image(3)"
name: "cgi-test-form-widget-button-image"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-button-image/"
description: "CGI::Test::Form::Widget::Button::Image – A nice submit button"
---

<p>CGI::Test::Form::Widget::Button::Image – A nice submit button</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Button
 # $form is a CGI::Test::Form
 my $send = $form-&gt;submit_by_name("send");
 my $answer = $send-&gt;press;</code></pre><h2>DESCRIPTION</h2>
<p>This class models an image button. Apart from the fact that it's probably nicer on a browser, this widget otherwise behaves like your ordinary submit button.</p>
<p>Pressing it immediately triggers an HTTP request, as defined by the form.</p>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Button.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Button</b>(3).</p>
