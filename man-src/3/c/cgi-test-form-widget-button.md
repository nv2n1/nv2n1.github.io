---
title: "CGI::Test::Form::Widget::Button(3)"
name: "cgi-test-form-widget-button"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-button/"
description: "CGI::Test::Form::Widget::Button – Abstract representation of a button"
---

<p>CGI::Test::Form::Widget::Button – Abstract representation of a button</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget</code></pre><h2>DESCRIPTION</h2>
<p>This class is the abstract representation of a button, i.e. a submit button, an image button, a reset button or a plain button.</p>
<p>Pressing a button is achieved by calling &quot;press()&quot; on it, which returns a new page, as a &quot;CGI::Test::Page&quot; object, or &quot;undef&quot; if pressing had no round-trip effect.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget, with the following additions:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;is_pressed&quot;</dt> 
<dd>True when the button is pressed.</dd>
</dl> <h3>Attribute Setting</h3>
<dl> 
<dt>&quot;press&quot;</dt> 
<dd>Press the button, setting &quot;is_pressed&quot; to true. <p>If the button is a reset button (&quot;is_reset&quot; is true), all widgets are reset to their initial state, and &quot;undef&quot; is returned.</p> <p>If the button is a submit button (&quot;is_submit&quot; is true), then a GET/POST request is issued as appropriate and the reply is made available through a &quot;CGI::Test::Page&quot; object.</p> <p>Otherwise, the button pressing is ignored, a warning is issued from the perspective of the caller, via &quot;carp&quot;, and &quot;undef&quot; is returned.</p> </dd>
</dl> <h3>Widget Classification Predicates</h3>
<p>There is an additional set of predicates to distinguish between the various buttons:</p>
<dl> 
<dt>&quot;is_plain&quot;</dt> 
<dd>Returns <i>true</i> for a plain button, i.e. a button that has no submit/reset effects. Usually, those buttons are linked to a script, but &quot;CGI::Test&quot; does not support scripting yet.</dd> 
<dt>&quot;is_reset&quot;</dt> 
<dd>Returns <i>true</i> for reset buttons.</dd> 
<dt>&quot;is_submit&quot;</dt> 
<dd>Returns <i>true</i> for submit buttons, whether they are really shown as buttons or as images. A submit button will cause an HTTP request to be issued in response to its being pressed.</dd>
</dl> <h3>Miscellaneous Features</h3>
<p>Although documented, those features are more targetted for internal use...</p>
<dl> 
<dt>&quot;set_is_pressed&quot; <i>flag</i></dt> 
<dd>Change the pressed status of the button, to the value of <i>flag</i>. It does not raise any other side effect, like submitting an HTTP request if the button is a submit button. <p>You should probably use the &quot;press&quot; convenience routine instead of calling this feature directly.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget</b>(3), <b>CGI::Test::Form::Widget::Button::Image</b>(3), <b>CGI::Test::Form::Widget::Button::Plain</b>(3), <b>CGI::Test::Form::Widget::Button::Reset</b>(3), <b>CGI::Test::Form::Widget::Button::Submit</b>(3).</p>
