---
title: "Test::AnyEventFTPServer(3)"
name: "test-anyeventftpserver"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-anyeventftpserver/"
description: "Test::AnyEventFTPServer – Test (non-blocking) ftp clients against a real FTP server"
---

<p>Test::AnyEventFTPServer – Test (non-blocking) ftp clients against a real FTP server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use Test2:V0;
 use Test::AnyEventFTPServer;
 
 # exit this script after 30s to avoid hung test
 global_timeout_ok;
 
 # $test_server isa AnyEvent::FTP::Server
 # and          isa Test::AnyEventFTPServer
 my $test_server = create_ftpserver_ok;
 
 $test_server-&gt;command_ok('HELP')
             -&gt;code_is(214)
             -&gt;message_like(qr{the following commands are recognize});
 
 # $res isa AnyEvent::FTP::Client::Response
 # from that last HELP command
 my $res = $test_server-&gt;res;
 
 # $client isa AnyEvent::FTP::Client
 my $client = $test_server-&gt;connect_ftpclient_ok;
 
 # check to make sure that all FTP commands have help
 $test_server-&gt;help_coverage_ok;
 
 done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This module makes it easy to test ftp clients against a real AnyEvent::FTP FTP server. The FTP server is non-blocking in and does not &quot;fork&quot;, so if you are testing a FTP client that blocks then you will need to do it in a separate process. AnyEvent::FTP::Client is a client that doesn't block and so is safe to use in testing against the server.</p> <h2>ATTRIBUTES</h2> <h3>test_uri</h3>
<pre> my $uri = $test_server-&gt;test_uri
</pre>
<p>The full URL (including host, port, username and password) of the test ftp server. This is returned as URI.</p> <h3>res</h3>
<pre> my $res = $test_server-&gt;res
</pre>
<p>The last AnyEvent::FTP::Client::Response object returned from the server after calling the &quot;command_ok&quot; method.</p> <h3>content</h3>
<pre> my $content = $test_server-&gt;content
</pre>
<p>The last content retrieved from a &quot;list_ok&quot;, &quot;nlst_ok&quot; or &quot;transfer_ok&quot; test.</p> <h3>auto_login</h3>
<pre> my $bool = $test_server-&gt;auto_login
</pre>
<p>If true (the default) automatically login using the correct credentials. Normally if you are testing file transfers you want to keep this to the default value, if you are testing the authentication of a server context then you want to set this to false.</p> <h2>METHODS</h2> <h3>create_ftpserver_ok</h3>
<pre> my $test_server = create_ftpserver_ok;
 my $test_server = create_ftpserver_ok($default_context);
 my $test_server = create_ftpserver_ok($default_context, $test_name);
</pre>
<p>Create the FTP server with a random username and password for logging in. You can get the username/password from the &quot;test_uri&quot; attribute, or connect to the server using AnyEvent::FTP::Client automatically with the &quot;connect_ftpclient_ok&quot; method below.</p> <h3>connect_ftpclient_ok</h3>
<pre> my $client = $test_server-&gt;connect_ftpclient_ok;
 my $client = $test_server-&gt;connect_ftpclient_ok($test_name);
</pre>
<p>Connect to the FTP server, return the AnyEvent::FTP::Client object which can be used for testing.</p> <h3>help_coverage_ok</h3>
<pre> $test_server-&gt;help_coverage_ok;
 $test_server-&gt;help_coverage_ok($context_class);
 $test_server-&gt;help_coverage_ok($context_class, $test_name);
</pre>
<p>Test that there is a &quot;help_*&quot; method for each &quot;cmd_*&quot; method in the given context class (the server's default context class is used if it isn't provided). This can also be used to test help coverage of context roles.</p> <h3>command_ok</h3>
<pre> $test_command-&gt;command_ok( $command, $arguments );
 $test_command-&gt;command_ok( $command, $arguments, $test_name );
</pre>
<p>Execute the given command with the given arguments on the remote server. Fails only if a valid FTP response is not returned from the server (even error responses are okay).</p>
<p>The response is stored in the &quot;res&quot; attribute.</p>
<p>This method returns the test server object, so you can chain this command:</p>

<pre> $server-&gt;command_ok('HELP', 'HELP') # get help on the help command
        -&gt;code_is(214)               # returns status code 214
        -&gt;message_like(qr{HELP});    # the help command mentions the help command
</pre> <h3>code_is</h3>
<pre> $test_server-&gt;code_is($code);
 $test_server-&gt;code_is($code, $test_name);
</pre>
<p>Verifies that the status code of the last command executed matches the given code exactly.</p> <h3>code_like</h3>
<pre> $test_server-&gt;code_like($regex);
 $test_server-&gt;code_like($regex, $test_name);
</pre>
<p>Verifies that the status code of the last command executed matches the given regular expression..</p> <h3>message_like</h3>
<pre> $test_server-&gt;message_like($regex);
 $test_server-&gt;message_like($regex, $test_name);
</pre>
<p>Verifies that the message portion of the response of the last command executed matches the given regular expression.</p> <h3>message_is</h3>
<pre> $test_server-&gt;message_is($string);
 $test_server-&gt;message_is($string, $test_name);
</pre>
<p>Verifies that the message portion of the response of the last command executed matches the given string.</p>
<p>If the response message has multiple lines, then only one of the lines needs to match the given string.</p> <h3>list_ok</h3>
<pre> $test_server-&gt;list_ok;
 $test_server-&gt;list_ok($location);
 $test_server-&gt;list_ok($location, $test_name)
</pre>
<p>Execute a the &quot;LIST&quot; command on the given $location and wait for the results. You can see the result using the &quot;content&quot; attribute or test it with the &quot;content_is&quot; method.</p> <h3>nlst_ok</h3>
<pre> $test_server-&gt;nlst_ok;
 $test_server-&gt;nlst_ok( $location );
 $test_server-&gt;nlst_ok( $location, $test_name );
</pre>
<p>Execute a the &quot;NLST&quot; command on the given $location and wait for the results. You can see the result using the &quot;content&quot; attribute or test it with the &quot;content_is&quot; method.</p> <h3>content_is</h3>
<pre> $test_server-&gt;content_is($string);
 $test_server-&gt;content_is($string, $test_name);
</pre>
<p>Test that the given $string matches the content returned by the last &quot;list_ok&quot; or &quot;nlst_ok&quot; method.</p> <h3>global_timeout_ok</h3>
<pre> global_timeout_ok;
 global_timeout_ok($timeout);
 global_timeout_ok($timeout, $test_name)
</pre>
<p>Set a global timeout on the entire test script. If the timeout is exceeded the test will exit. Handy if you have test automation and your test automation doesn't handle hung tests.</p>
<p>The default timeout is 120 seconds.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
