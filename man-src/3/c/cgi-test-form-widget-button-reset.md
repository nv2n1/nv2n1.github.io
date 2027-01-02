---
title: "CGI::Test::Form::Widget::Button::Reset(3)"
name: "cgi-test-form-widget-button-reset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-button-reset/"
description: "CGI::Test::Form::Widget::Button::Reset – A reset button"
---

<p>CGI::Test::Form::Widget::Button::Reset – A reset button</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Button
 # $form is a CGI::Test::Form
 my @reset = $form-&gt;buttons_matching(sub { $_[0]-&gt;is_reset });
 $reset[0]-&gt;press if @reset;</code></pre><h2>DESCRIPTION</h2>
<p>This class models a reset button. Pressing this buttom immediately resets the form to its original state. The processing is done on the client-side, and no request is made to the HTTP server.</p>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Button.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Button</b>(3).</p>
