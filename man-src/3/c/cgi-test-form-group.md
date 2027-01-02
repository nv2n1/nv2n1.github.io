---
title: "CGI::Test::Form::Group(3)"
name: "cgi-test-form-group"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form-group/"
description: "CGI::Test::Form::Group – Records groups of box-type widgets"
---

<p>CGI::Test::Form::Group – Records groups of box-type widgets</p> <h2>SYNOPSIS</h2>
<pre><code> # $form is a CGI::Test::Form object
 use CGI::Test;
 my $rgroup = $form-&gt;radio_groups;
 ok 1, defined $rgroup;
 my @title = $rgroup-&gt;widgets_in("title");
 my ($mister) = grep { $_-&gt;value eq "Mr" } @title;
 ok 2, $mister-&gt;is_checked;</code></pre><h2>DESCRIPTION</h2>
<p>This class is a container for box-type widgets, i.e. radio buttons and checkboxes, which may be groupped by name.</p>
<p>It can be queried to easily retrieve widgets belonging to a group, or to get all the group names.</p>
<p>It is also used internally by &quot;CGI::Test&quot; to keep track of associated radio buttons, so that checking one automatically unchecks the others in the same group.</p> <h2>INTERFACE</h2>
<p>The following features are available:</p>
<dl> 
<dt>&quot;is_groupname&quot; <i>name</i></dt> 
<dd>Checks whether <i>name</i> is the name of a group.</dd> 
<dt>&quot;names&quot;</dt> 
<dd>Returns a list of group names, in random order.</dd> 
<dt>&quot;widget_count&quot; <i>groupname</i></dt> 
<dd>Returns amount of widgets held in <i>groupname</i>, 0 if none.</dd> 
<dt>&quot;widgets_in&quot; <i>groupname</i></dt> 
<dd>Returns a list of all the widgets in the given <i>groupname</i>. If the name is not a valid group name, the list will be empty.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Form</b>(3), <b>CGI::Test::Form::Widget::Box</b>(3).</p>
