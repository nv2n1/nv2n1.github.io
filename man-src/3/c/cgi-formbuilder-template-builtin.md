---
title: "CGI::FormBuilder::Template::Builtin(3)"
name: "cgi-formbuilder-template-builtin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-template-builtin/"
description: "CGI::FormBuilder::Template::Builtin – Builtin HTML rendering"
---

<p>CGI::FormBuilder::Template::Builtin – Builtin HTML rendering</p> <h2>SYNOPSIS</h2>
<pre><code>    my $form = CGI::FormBuilder-&gt;new;
    $form-&gt;render;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides default rendering for <b>FormBuilder</b>. It is automatically called by FormBuilder's render() method if no external template is specified. See the documentation in CGI::FormBuilder for more details.</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Template::HTML, CGI::FormBuilder::Template::Text, CGI::FormBuilder::Template::TT2, CGI::FormBuilder::Template::Fast, CGI::FormBuilder::Template::CGI_SSI</p> <h2>REVISION</h2>
<p>$Id: Builtin.pm 97 2007-02-06 17:10:39Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
