---
title: "CGI::Test::Form::Widget::Menu::Popup(3)"
name: "cgi-test-form-widget-menu-popup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-menu-popup/"
description: "CGI::Test::Form::Widget::Menu::Popup – A popup menu"
---

<p>CGI::Test::Form::Widget::Menu::Popup – A popup menu</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Menu
 # $form is a CGI::Test::Form
 my $action = $form-&gt;menu_by_name("action");
 $action-&gt;select("reboot");</code></pre><h2>DESCRIPTION</h2>
<p>This class models a popup menu, from which one item at most may be selected, and for which there is at least one item selected, i.e. where exactly one item is chosen.</p>
<p>If no item was explicitely selected, &quot;CGI::Test&quot; arbitrarily chooses the first item in the popup (if not empty) and warns you via &quot;warn&quot;.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Menu.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Menu</b>(3).</p>
