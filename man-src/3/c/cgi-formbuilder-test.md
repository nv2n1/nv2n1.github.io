---
title: "CGI::FormBuilder::Test(3)"
name: "cgi-formbuilder-test"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-test/"
description: "CGI::FormBuilder::Test – Test harness for FormBuilder"
---

<p>CGI::FormBuilder::Test – Test harness for FormBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::FormBuilder::Test;
    my $test = 1;
    for (@tests) {
        my $outfile = outfile($test++);
    }</code></pre> <h2>REVISION</h2>
<p>$Id: Test.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
