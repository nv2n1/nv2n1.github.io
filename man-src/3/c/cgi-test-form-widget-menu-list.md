---
title: "CGI::Test::Form::Widget::Menu::List(3)"
name: "cgi-test-form-widget-menu-list"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-menu-list/"
description: "CGI::Test::Form::Widget::Menu::List – A scrolling list menu"
---

<p>CGI::Test::Form::Widget::Menu::List – A scrolling list menu</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget::Menu
 # $form is a CGI::Test::Form
 my $action = $form-&gt;menu_by_name("action");
 $action-&gt;unselect("allow-gracetime");
 $action-&gt;select("reboot");</code></pre><h2>DESCRIPTION</h2>
<p>This class models a scrolling list menu, from which items may be selected and unselected.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget::Menu, with the following additional attribute:</p>
<dl> 
<dt>&quot;size&quot;</dt> 
<dd>The amount of choices displayed.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget::Menu</b>(3).</p>
