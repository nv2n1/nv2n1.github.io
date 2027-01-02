---
title: "CGI::Test::Form::Widget::Box::Check(3)"
name: "cgi-test-form-widget-box-check"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-box-check/"
description: "CGI::Test::Form::Widget::Box::Check – A checkbox widget"
---

<p>CGI::Test::Form::Widget::Box::Check – A checkbox widget</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Box
 # $form is a CGI::Test::Form
 my ($agree, $ads) = $form-&gt;checkbox_by_name(qw(i_agree ads));
 die "expected a standalone checkbox" unless $agree-&gt;is_standalone;
 $agree-&gt;check;
 $ads-&gt;uncheck_tagged("spam OK");</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a checkbox widget, which may be checked or unchecked at will by users.</p>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Box.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Box</b>(3), <b>CGI::Test::Form::Widget::Box::Radio</b>(3).</p>
