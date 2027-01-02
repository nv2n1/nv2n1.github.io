---
title: "Apache::TestHandler(3)"
name: "apache-testhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-testhandler/"
description: "Apache::TestHandler – a few response handlers and helpers"
---

<p>Apache::TestHandler – a few response handlers and helpers</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Test;
    use Apache::TestHandler ();
    sub handler {
        my ($r) = @_;
        my $result = do_my_test;
        Apache::TestHandler::ok1 $r, $result;
    }
    sub handler2 {
        my ($r) = @_;
        my $result = do_my_test;
        Apache::TestHandler::ok $r, $result;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Apache::TestHandler&quot; provides 2 very simple response handler.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>ok $r, $boolean</dt> 
<dd>The handler simply prints out &quot;ok&quot; or &quot;not ok&quot; depending on the optional $boolean parameter. <p>If $boolean is omitted &quot;true&quot; is assumed.</p> </dd> 
<dt>ok1 $r, $boolean</dt> 
<dd>This handler implements a simple response-only test. It can be used on its own to check if for a certain URI the response phase is reached. Or it can be called like a normal function to print out the test result. The client side is automatically created as described in &lt;http://perl.apache.org/docs/general/testing/testing.html#Developing_Response_only_Part_of_a_Test&gt;. <p>$boolean is optional. If omitted &quot;true&quot; is assumed.</p> </dd> 
<dt>same_interp_counter</dt> 
 
<dt>same_interp_fixup</dt> 
<dd>TODO</dd>
</dl> <h2>SEE ALSO</h2>
<p>The Apache-Test tutorial: &lt;http://perl.apache.org/docs/general/testing/testing.html&gt;.</p>
<p>Apache::Test.</p> <h2>AUTHOR</h2>
<p>Doug MacEachern, Geoffrey Young, Stas Bekman, Torsten Förtsch and others.</p>
<p>Questions can be asked at the test-dev &lt;at&gt; httpd.apache.org list For more information see: http://httpd.apache.org/test/.</p>
