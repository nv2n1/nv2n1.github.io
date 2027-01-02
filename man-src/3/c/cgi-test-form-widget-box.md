---
title: "CGI::Test::Form::Widget::Box(3)"
name: "cgi-test-form-widget-box"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-widget-box/"
description: "CGI::Test::Form::Widget::Box – Abstract representation of a tickable box"
---

<p>CGI::Test::Form::Widget::Box – Abstract representation of a tickable box</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Form::Widget</code></pre><h2>DESCRIPTION</h2>
<p>This class is the abstract representation of a tickable box, i.e. a radio button or a checkbox.</p>
<p>To simulate user checking or un-checking on a box, use the &quot;check()&quot; and &quot;uncheck()&quot; routines, as described below.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Form::Widget, with the following additions:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;group&quot;</dt> 
<dd>The &quot;CGI::Test::Form::Group&quot; object which holds all the groups of the same widget type.</dd> 
<dt>&quot;group_list&quot;</dt> 
<dd>The list of widgets belonging to the same group as we do.</dd> 
<dt>&quot;is_checked&quot;</dt> 
<dd>True when the box is checked, i.e. marked with a tick.</dd>
</dl> <h3>Attribute Setting</h3>
<dl> 
<dt>&quot;check&quot;</dt> 
<dd>Check the box, by ticking it.</dd> 
<dt>&quot;check_tagged&quot; <i>tag</i></dt> 
<dd>This may be called on any box, and it will locate the box whose value attribute is <i>tag</i> within the &quot;group_list&quot;, and then check it. <p>If the specified <i>tag</i> is not found, the caller will get a warning via &quot;carp&quot;.</p> </dd> 
<dt>&quot;uncheck&quot;</dt> 
<dd>Uncheck the box, by removing its ticking mark. It is not possible to do this on a radio button: you must <i>check</i> another radio button of the same group instead.</dd> 
<dt>&quot;uncheck_tagged&quot; <i>tag</i></dt> 
<dd>This may be called on any box, and it will locate the box whose value attribute is <i>tag</i> within the &quot;group_list&quot;, and then remove its ticking mark. It is not possible to do this on a radio button, as explained in &quot;uncheck&quot; above. <p>If the specified <i>tag</i> is not found, the caller will get a warning via &quot;carp&quot;.</p> </dd>
</dl> <h3>Widget Classification Predicates</h3>
<p>There is an additional predicate to distinguish between a checkbox and a radio button:</p>
<dl> 
<dt>&quot;is_radio&quot;</dt> 
<dd>Returns <i>true</i> for a radio button.</dd> 
<dt>&quot;is_standalone&quot;</dt> 
<dd>Returns <i>true</i> if the box is the sole member of its group. <p>Normally only useful for checkboxes: a standalone radio button, although perfectly legal, would always remain in the checked state, and therefore not be especially interesting...</p> </dd>
</dl> <h3>Miscellaneous Features</h3>
<p>Although documented, those features are more targetted for internal use...</p>
<dl> 
<dt>&quot;set_is_checked&quot; <i>flag</i></dt> 
<dd>Change the checked status. Radio buttons can only be checked, i.e. the <i>flag</i> must be true: all other radio buttons in the same group are immediately unchecked. <p>You should use the &quot;check&quot; and &quot;uncheck&quot; convenience routines instead of calling this feature.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form::Widget</b>(3), <b>CGI::Test::Form::Widget::Box::Radio</b>(3), <b>CGI::Test::Form::Widget::Box::Check</b>(3).</p>
