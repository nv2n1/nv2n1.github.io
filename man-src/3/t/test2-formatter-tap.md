---
title: "Test2::Formatter::TAP(3)"
name: "test2-formatter-tap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-formatter-tap/"
description: "Test2::Formatter::TAP – Standard TAP formatter"
---

<p>Test2::Formatter::TAP – Standard TAP formatter</p> <h2>DESCRIPTION</h2>
<p>This is what takes events and turns them into TAP.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Formatter::TAP;
    my $tap = Test2::Formatter::TAP-&gt;new();
    # Switch to utf8
    $tap-&gt;encoding('utf8');
    $tap-&gt;write($event, $number); # Output an event</code></pre><h2>METHODS</h2>
<dl> 
<dt>$bool = $tap-&gt;no_numbers</dt> 
 
<dt>$tap-&gt;set_no_numbers($bool)</dt> 
<dd>Use to turn numbers on and off.</dd> 
<dt>$arrayref = $tap-&gt;handles</dt> 
 
<dt>$tap-&gt;set_handles(\@handles);</dt> 
<dd>Can be used to get/set the filehandles. Indexes are identified by the &quot;OUT_STD&quot; and &quot;OUT_ERR&quot; constants.</dd> 
<dt>$encoding = $tap-&gt;encoding</dt> 
 
<dt>$tap-&gt;encoding($encoding)</dt> 
<dd>Get or set the encoding. By default no encoding is set, the original settings of STDOUT and STDERR are used. <p>This directly modifies the stored filehandles, it does not create new ones.</p> </dd> 
<dt>$tap-&gt;write($e, $num)</dt> 
<dd>Write an event to the console.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Kent Fredric &lt;kentnl@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
