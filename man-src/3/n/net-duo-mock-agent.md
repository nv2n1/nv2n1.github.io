---
title: "Net::Duo::Mock::Agent(3)"
name: "net-duo-mock-agent"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-mock-agent/"
description: "Net::Duo::Mock::Agent – Mock LWP::UserAgent for Net::Duo testing"
---

<p>Net::Duo::Mock::Agent – Mock LWP::UserAgent for Net::Duo testing</p> <h2>SYNOPSIS</h2>
<pre><code>    # Build the Net::Duo object and the mock.
    my %args = (key_file =&gt; 'admin.json');
    my $mock = Net::Duo::Mock::Agent-&gt;new(\%args);
    $args{user_agent} = $mock;
    my $duo = Net::Duo::Admin-&gt;new(\%args);
    # Indicate what to expect and then make the Net::Duo call.
    $mock-&gt;expect(
        {
            method        =&gt; 'GET',
            uri           =&gt; '/admin/v1/users',
            response_file =&gt; 'response.json',
        }
    );
    my @users = $duo-&gt;users;</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, Perl6::Slurp, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>This module provides the same interface as LWP::UserAgent, for the methods that Net::Duo calls, and verifies that the information passed in by Duo is correct. It can also simulate responses to exercise response handling in Net::Duo. To test Net::Duo, pass a Test::Mock::Duo::Agent object to the constructor of a Net::Duo-based class as the user_agent argument.</p>
<p>All tests are reported by Test::More, and no effort is made to produce a predictable number of test results. This means that any calling test program should probably not specify a plan and instead use <b>done_testing()</b>.</p>
<p>This module is primarily used by the Net::Duo test suite and can be ignored entirely when using Net::Duo normally. It is provided as part of the Net::Duo module install, instead of kept only in the distribution source tree, because it may be useful for the test suites of other Perl modules or programs that use Net::Duo internally and want to test that integration without network access or a live Duo account to point to.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new Net::Duo::Mock::Agent object. ARGS should be the same data structure passed to the Net::Duo-derived constructor (with the obvious exception of the user_agent argument, which is ignored).</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>expect(ARGS)</dt> 
<dd>Expect a REST API call from Net::Duo. This method can be called multiple times to build up a queue of expected requests. <p>ARGS is used to specify both the expected request data and the response to return to the caller. The same response is returned regardless of whether the request is correct.</p> <p>There are two ways to specify the response: a complete HTTP::Response object, or the JSON data of the response. If only the JSON data is specified, the request will return a response with a status code of 200 and a Duo success result (&quot;stat&quot; of &quot;OK&quot;), with the supplied JSON data as the &quot;response&quot; key in the JSON response data. The content will have a Content-Type of &quot;application/json&quot;.</p> <p>ARGS should be a reference to a hash with keys selected from the following:</p> </dd>
</dl> <dl> 
<dt>method</dt> 
<dd>The expected method of the request.</dd> 
<dt>uri</dt> 
<dd>The expected URI of the request. This should just be the path, not the hostname or protocol portions of the full URL, and should not include any GET parameters.</dd> 
<dt>content</dt> 
<dd>The expected content of the request. This is the parameters in the URL if the method is GET and the expected &quot;application/x-www-form-urlencoded&quot; content of the request for any other request type. It may be empty or not specified if the request should not contain any additional parameters.</dd> 
<dt>response</dt> 
<dd>An HTTP::Response object to return to the client. This object is always returned without modification to any request, even if it doesn't match the expected request.</dd> 
<dt>response_data</dt> 
<dd>A data structure that will be converted to JSON and included as the value of the &quot;response&quot; key in the returned success response to the client.</dd> 
<dt>response_file</dt> 
<dd>A file containing JSON that will be included as the value of the &quot;response&quot; key in the returned success response to the client.</dd> 
<dt>next_offset</dt> 
<dd>Return paging metadata in the response, setting the &quot;next_offset&quot; key to this value, the &quot;prev_offset&quot; key to 0, and the &quot;total_objects&quot; key to the value of the <i>total_objects</i> parameter, which must be specified as well. Set this to &quot;undef&quot; to include pagination information but without a &quot;next_offset&quot; key.</dd> 
<dt>total_objects</dt> 
<dd>Value to return in the &quot;total_objects&quot; key in the paging metadata.</dd>
</dl> 
<dl> 
<dt>request(REQUEST)</dt> 
<dd>This is the interface called internally by Net::Duo to make an API call. The interface is the same as the <b>request()</b> method of LWP::UserAgent: REQUEST is an HTTP::Request object, and Net::Duo::Mock::Agent will return an HTTP::Response object. Currently, this is the only LWP::UserAgent method implemented by this mock, since it's the only one that Net::Duo uses. <p>When <b>request()</b> is called, it checks the content of the request against whatever the mock was told to expect via the <b>expect()</b> method. The results of that comparison are reported via Test::More functions. The expected call is then cleared. This means that <b>expect()</b> must be called between each call to a Net::Duo method that would result in a REST API call request.</p> <p>If <b>request()</b> is called when no request was expected (via an <b>expect()</b> call), it throws an exception.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copyright 2019 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::Duo</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>
