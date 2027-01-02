---
title: "CGI::Test::Form::Widget::Box::Radio(3)"
name: "cgi-test-form-widget-box-radio"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-box-radio/"
description: "CGI::Test::Form::Widget::Box::Radio – A radio button widget"
---

<p>CGI::Test::Form::Widget::Box::Radio – A radio button widget</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Box
 # $form is a CGI::Test::Form
 my @title = $form-&gt;radios_named("title");
 my ($mister) = grep { $_-&gt;value eq "Mr" } @title;
 $mister-&gt;check if defined $mister;
 my $title = $form-&gt;radio_by_name("title");
 $title-&gt;check_tagged("Mr");</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a radio button widget, which may be checked at will by users. All other radio buttons of the same group are automatically unchecked.</p>
<p>If no radio button is checked initially, &quot;CGI::Test&quot; arbitrarily chooses the first one listed and warns you via &quot;warn&quot;.</p>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Box.</p>
<p>Any attempt to &quot;uncheck&quot; a radio button will be ignored, and a warning emitted via &quot;carp&quot;, to help you identify the caller.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Box</b>(3), <b>CGI::Test::Form::Widget::Box::Check</b>(3).</p>
