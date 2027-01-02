---
title: "afp_logintest(1)"
name: "afp_logintest"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afp_logintest/"
description: "afp_logintest – AFP authentication and DSI session test suite"
---

<p>afp_logintest – AFP authentication and DSI session test suite</p> <h2>Synopsis</h2>
<p>afp_logintest [-1234567CmVv] [-f test] [-h host] [-p port] [-s volume] [-u user] [-w password]</p><p>afp_logintest -l</p><h2>Description</h2>
<p><b>afp_logintest</b> is a testsuite for DSI sessions and authentication from an AFP client. It will run a range of happy path and corner case tests for establishing a DSI session with an AFP server and then use UAMs (User Authentication Methods) to authenticate with a user.</p> <h2>Options</h2>
<p><b>-1</b> : Use AFP 2.1 protocol version</p>
<p><b>-2</b> : Use AFP 2.2 protocol version</p>
<p><b>-3</b> : Use AFP 3.0 protocol version</p>
<p><b>-4</b> : Use AFP 3.1 protocol version</p>
<p><b>-5</b> : Use AFP 3.2 protocol version</p>
<p><b>-6</b> : Use AFP 3.3 protocol version</p>
<p><b>-7</b> : Use AFP 3.4 protocol version (default)</p>
<p><b>-C</b> : Turn off ANSI colors in terminal output</p>
<p><b>-f</b> <i>test</i> : Run a specific test</p>
<p><b>-h</b> <i>host</i> : Server hostname or IP address (default: localhost)</p>
<p><b>-l</b> : List available tests</p>
<p><b>-m</b> : Run tests in AppleShare (Mac) AFP server compatibility mode</p>
<p><b>-p</b> <i>port</i> : Server port number (default: 548)</p>
<p><b>-u</b> <i>user</i> : Username for authentication with AFP server (default: current uid)</p>
<p><b>-v</b> : Verbose output</p>
<p><b>-V</b> : Very verbose output</p>
<p><b>-w</b> <i>password</i> : Password for authentication with AFP server</p> <h2>Preconditions</h2>
<p>In order to test Guest and Clear Text authentication, netatalk must be configured to use the <i>uams_guest</i> and <i>uams_clrtxt.so</i> UAMs, respectively. Configure the UAMs in netatalk’s afp.conf:</p>
<dl> 
 
<dd> <pre>[Global]
uam list = uams_clrtxt.so uams_guest.so
</pre> </dd>
</dl>
<p>Other tests may require additional UAMs to be configured; see the test output for details on which tests failed due to missing UAMs.</p>
<p>Additionally, in order to test non-Guest authentication, a username and password must be passed to the test runner.</p> <h2>Examples</h2>
<p>Run all tests against an AFP server running on 10.0.0.10, without user credentials</p>
<dl> 
 
<dd> <pre>$ afp_logintest -h 10.0.0.10
Logintest:test1: DSI with no open session - PASSED
Logintest:test2: DSI with open session - PASSED
Logintest:test3: Guest login - PASSED
Logintest:test4: connection limit hit returns server-busy - PASSED
Logintest:test5: Clear text login - SKIPPED (username/password for the AFP server)
Logintest:test6: DSIOpenSession non zero parameter should be ignored by the server - SKIPPED (username/password for the AFP server)
Logintest:test7: DSI round-trip via renamed dsi_stream_send/dsi_cmd_receive - PASSED
Logintest:test8: FPLoginExt + No User Authent (direct) - PASSED
Logintest:test9: AFPLoginCont primitive round-trip - SKIPPED (username/password for the AFP server)
Logintest:test10: UAM matrix walk - PASSED
=====================
TEST RESULT SUMMARY
---------------------
Passed:     7
Skipped:    3
Failed:     0
Not tested: 0
Skipped tests (precondition not met):
    Logintest:test5: Clear text login
    Logintest:test6: DSIOpenSession non zero parameter should be ignored by the server
    Logintest:test9: AFPLoginCont primitive round-trip
</pre> </dd>
</dl> <h2>See Also</h2>
<p><b>afp_lantest</b>(1), <b>afp_spectest</b>(1), <b>afparg</b>(1), <b><a href="/docs/linux/man/8-afpd/">afpd</a></b>(8)</p>
