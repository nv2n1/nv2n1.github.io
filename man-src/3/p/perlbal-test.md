---
title: "Perlbal::Test(3)"
name: "perlbal-test"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-test/"
description: "Perlbal::Test – Test harness for perlbal server"
---

<p>Perlbal::Test – Test harness for perlbal server</p> <h2>SYNOPSIS</h2>
<pre><code># my $msock = Perlbal::Test::start_server();</code></pre><h2>DESCRIPTION</h2>
<p>Perlbal::Test provides access to a perlbal server running on the local host, for testing purposes.</p>
<p>The server can be an already-existing server, a child process, or the current process.</p>
<p>Various functions are provided to interact with the server.</p>  <h2><i></i><b><i>mgmt_port()</i></b><i></i></h2>
<p>Return the current management port number.</p> <h2><i>dump_res($http_response)</i></h2>
<p>Return a readable string formatted from an HTTP::Response object. Only the first 80 characters of returned content are returned.</p> <h2><i></i><b><i>tempdir()</i></b><i></i></h2>
<p>Return a newly created temporary directory. The directory will be removed automatically upon program exit.</p> <h2><i></i><b><i>new_port()</i></b><i></i></h2>
<p>Return the next free port number in the series. Port numbers are assigned starting at 60000.</p> <h2><i></i><b><i>test_port()</i></b><i></i></h2>
<p>Return 1 if the port is free to use for listening on $free_port else return 0.</p> <h2><i>filecontent($file</i>&gt;</h2>
<p>Return a string containing the contents of the file $file. If $file cannot be opened, then return undef.</p> <h2><i>foreach_aio($callback)</i></h2>
<p>Set the server into each AIO mode (none, ioaio) and call the specified callback function with the mode name as argument.</p> <h2><i>manage($cmd, </i><i>%opts</i><i>)</i></h2>
<p>Send a command $cmd to the server, and return the response line from the server.</p>
<p>Optional arguments are:</p>

<pre>  quiet_failure =&gt; 1
</pre>
<p>Output a warning if the response indicated an error, unless $opts{quiet_failure} is true, or the command was 'shutdown' (which doesn't return a response).</p> <h2><i>manage_multi($cmd)</i></h2>
<p>Send a command $cmd to the server, and return a multi-line response. Return the number zero if there was an error or no response.</p> <h2><i>start_server($conf)</i></h2>
<p>Optionally start a perlbal server and return a socket connected to its management port.</p>
<p>The argument $conf is a string specifying initial configuration commands.</p>
<p>If the environment variable TEST_PERLBAL_FOREGROUND is set to a true value then a server will be started in the foreground, in which case this function does not return. When the server function finishes, <b>exit()</b> will be called to terminate the process.</p>
<p>If the environment variable TEST_PERLBAL_USE_EXISTING is set to a true value then a socket will be returned which is connected to an existing server's management port.</p>
<p>Otherwise, a child process is forked and a socket is returned which is connected to the child's management port.</p>
<p>The management port is assigned automatically, a new port number each time this function is called. The starting port number is 60000.</p> <h2><i></i><b><i>msock()</i></b><i></i></h2>
<p>Return a reference to the socket connected to the server's management port.</p> <h2><i></i><b><i>ua()</i></b><i></i></h2>
<p>Return a new instance of LWP::UserAgent.</p> <h2><i>wait_on_child($pid, </i><i>$port</i><i>)</i></h2>
<p>Return a socket which is connected to a child process.</p>
<p>$pid specifies the child process id, and $port is the port number on which the child is listening.</p>
<p>Several attempts are made; if the child dies or a connection cannot be made within 5 seconds then this function dies with an error message.</p> <h2><i>resp_from_sock($sock)</i></h2>
<p>Read an HTTP response from a socket and return it as an HTTP::Response object</p>
<p>In scalar mode, return only the $http_response object.</p>
<p>In array mode, return an array of ($http_response, $firstline) where $firstline is the first line read from the socket, for example:</p>
<p>&quot;HTTP/1.1 200 OK&quot;</p>
