---
title: "afp_spectest(1)"
name: "afp_spectest"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afp_spectest/"
description: "afp_spectest – AFP specification compliance test suite"
---

<p>afp_spectest – AFP specification compliance test suite</p> <h2>Synopsis</h2>
<p>afp_spectest [-1234567aCEimVv] [-h host] [-H host2] [-p port] [-s volume] [-c path to volume] [-S volume2] [-u user] [-d user2] [-w password] [-f test]</p><p>afp_spectest -l</p><h2>Description</h2>
<p><b>afp_spectest</b> is a comprehensive AFP specification test suite, with several hundreds of test cases. It is organized into testsets, divided by the AFP commands tested, or by preconditions for testing.</p>
<p>Available testsets can be listed with the <b>-l</b> option. Single tests or entire testsets can be executed with the <b>-f</b> option.</p> <h2>Options</h2>
<p><b>-1</b> : Use AFP 2.1 protocol version</p>
<p><b>-2</b> : Use AFP 2.2 protocol version</p>
<p><b>-3</b> : Use AFP 3.0 protocol version</p>
<p><b>-4</b> : Use AFP 3.1 protocol version</p>
<p><b>-5</b> : Use AFP 3.2 protocol version</p>
<p><b>-6</b> : Use AFP 3.3 protocol version</p>
<p><b>-7</b> : Use AFP 3.4 protocol version (default)</p>
<p><b>-a</b> : Server under test uses AppleDouble v2 metadata and not filesystem EA</p>
<p><b>-c</b> <i>path</i> : Local filesystem path to test volume (required for tier 2 tests)</p>
<p><b>-C</b> : Turn off ANSI colors in terminal output</p>
<p><b>-d</b> <i>user</i> : Second username for authentication with AFP server</p>
<p><b>-E</b> : Empty the test volume before running tests</p> <p><i></i><b>WARNING:</b><i></i><b> This will delete all files and directories in the test volume!</b></p> <p><b>-f</b> <i>test</i> : Specify test or testset to run</p>
<p><b>-h</b> <i>host</i> : Server hostname or IP address (default: localhost)</p>
<p><b>-H</b> <i>host</i> : Server hostname or IP address for second host</p>
<p><b>-i</b> : Interactive mode – prompt user before each test (used for debugging)</p>
<p><b>-l</b> : List all available testsets and exit</p>
<p><b>-m</b> : Run tests in AppleShare (Mac) AFP server compatibility mode</p>
<p><b>-p</b> <i>port</i> : Server port number (default: 548)</p>
<p><b>-s</b> <i>volume</i> : Volume name to mount for testing</p>
<p><b>-S</b> <i>volume</i> : Volume name for second volume to mount for testing</p>
<p><b>-u</b> <i>user</i> : Username for authentication with AFP server (default: current uid)</p>
<p><b>-v</b> : Verbose output</p>
<p><b>-V</b> : Very verbose output</p>
<p><b>-w</b> <i>password</i> : Password for authentication with AFP server</p> <h2>Usage</h2>
<p>The tests in the spectest suite follow the same general usage pattern and parameters, with some additional required parameters or preconditions for particular tests. You set the AFP protocol version (<b>-1</b> through <b>-7</b>), then the address and credentials of the host to test (which can be localhost). Some tests require a second user and second volume to be defined.</p>
<p>The so-called <i>tier 2</i> (T2) tests must be run from localhost, and the local path to the volume under test to be provided with <b>-c</b>. This is because they modify the file system directly with system calls to set up test preconditions and validate test results.</p>
<p>There are also read-only and sleep tests that need to be run separately.</p> <h3>Extension mapping tests</h3>
<p>A handful of tests in the FPGetFileDirParms testset expect the filename extension to Classic Mac OS Type/Creator mapping to be enabled. In version 3 and later of netatalk you need to explicitly enable this extension mapping by editing <a href="/docs/linux/man/5-extmap-conf/">extmap.conf</a>(5) and uncommenting the lines for the mappings that you want to enable in this configuration file.</p> <h3>Sleep tests</h3>
<p>The <i>FPzzz</i> testset contain tests for AFP sleep mode and timeouts. Since they by necessity take much longer than other tests, they are not included when you execute the full spectest suite. Rather, you must run the testset separately using the <i>-f</i> parameter:</p>
<dl> 
 
<dd> <pre>afp_spectest -f FPzzz
</pre> </dd>
</dl> <h3>Readonly tests</h3>
<p>As the name suggests, the <i>Readonly</i> testset validates netatalk’s behavior when the shared volume is in read-only mode.</p>
<p>Needless to say, the volume you test must be configured as read-only. This can be achieved by for instance setting <i>read only = yes</i> in afp.conf.</p>
<dl> 
 
<dd> <pre>[test volume]
path = /my/path
volume name = test_volume
read only = yes
</pre> </dd>
</dl>
<p>The tests expect there to be at least two files and one directory in the read-only shared volume.</p>
<dl> 
 
<dd> <pre>echo &quot;testfile uno&quot; &gt; /my/path/first.txt
echo &quot;testfile dos&quot; &gt; /my/path/second.txt
mkdir /my/path/third
</pre> </dd>
</dl>
<p>Then run the <i>Readonly</i> testset.</p>
<dl> 
 
<dd> <pre>afp_spectest -s test_volume -f Readonly
</pre> </dd>
</dl> <h3>Return codes</h3>
<p>Each test within a testsuite returns one of the following return codes:</p>
<dl> 
<dt>•</dt> 
<dd>0 PASSED</dd> 
<dt>•</dt> 
<dd>1 FAILED</dd> 
<dt>•</dt> 
<dd>2 NOT TESTED</dd> 
<dt>•</dt> 
<dd>3 SKIPPED</dd>
</dl>
<p><i>NOT TESTED</i> means that a test setup step or precondition validation failed. This return code will flag the test run as failed.</p>
<p><i>SKIPPED</i> means that the test is not applicable to the AFP server under test, or that a particular parameter required for the test is missing. Check the test report for the specific reason that the test was skipped. This return code will <i>not</i> contribute to a failed test run.</p> <h3>Testing an AppleShare AFP server</h3>
<p>This suite of tests was designed primarily to test Netatalk AFP servers, however they can also be used to test an AppleShare AFP server hosted by an older Mac OS X or Classic Mac OS system.</p>
<p>Launch the test runner with the <b>-m</b> (Mac) option when testing an AppleShare AFP server. When running in this mode, the test runner will report tests with known current or historical differences between AppleShare and Netatalk.</p>
<p>If AppleShare and Netatalk differ, or if AppleShare results differ between versions:</p>
<dl> 
 
<dd> <pre>header.dsi_code       -5000     AFPERR_ACCESS
MAC RESULT: -5019 AFPERR_PARAM    -5010 AFPERR_BUSY
Netatalk returns AFPERR_ACCESS when a Mac return AFPERR_PARAM or AFPERR_BUSY
</pre> </dd>
</dl>
<p>When AppleShare and Netatalk historically returned different results but now behave the same way:</p>
<dl> 
 
<dd> <pre>Warning MAC and Netatalk now same RESULT!
</pre> </dd>
</dl>
<p>Apart from these cases, the spectest shall return the same results whether they are run against a native AppleShare AFP server or Netatalk.</p> <h2>Examples</h2> <h3>Configure environment</h3>
<p>Below is a sample configuration for running the AFP spec tests. Presently, only ClearTxt and Guest authentication is supported in the test runner.</p>
<dl> 
<dt>•</dt> 
<dd>2 users: user1, user2 with the same password</dd> 
<dt>•</dt> 
<dd>1 group: afpusers</dd> 
<dt>•</dt> 
<dd>user1, user2 assigned to afpusers group</dd>
</dl>
<p>Arrange two <i>empty</i> directories. Some tests will fail if there are residual files in the test directories.</p>
<dl> 
 
<dd> <pre>drwxrwsr-x    5 user1   afpusers       176 avr 27 23:56 /tmp/afptest1
drwxrwsr-x    5 user1   afpusers       176 avr 27 23:56 /tmp/afptest2
</pre> </dd>
</dl>
<p>Set afp.conf as follows:</p>
<dl> 
 
<dd> <pre>[Global]
uam list = uams_clrtxt.so uams_guest.so
[testvol1]
ea = sys
path = /tmp/afptest1
valid users = @afpusers
volume name = testvol1
[testvol2]
ea = sys
path = /tmp/afptest2
valid users = @afpusers
volume name = testvol2
</pre> </dd>
</dl> <h3>Running tests</h3>
<p>Run the afp_spectest against AFP server running on 10.0.0.10 for the “FPSetForkParms_test” testset with AFP 3.4</p>
<dl> 
 
<dd> <pre>% afp_spectest -h 10.0.0.10 -u user1 -d user2 -w passwd -s testvol1 -S testvol2 -c /srv/afptest1 -7 -f FPSetForkParms_test
===================
FPSetForkParms_test
-------------------
FPSetForkParms:test62: SetForkParams errors - PASSED
FPSetForkParms:test141: Setforkmode error - PASSED
FPSetForkParms:test217: Setfork size 64 bits - PASSED
FPSetForkParms:test306: set fork size, new size &gt; old size - PASSED
</pre> </dd>
</dl> <h2>See Also</h2>
<p><b>afp_logintest</b>(1), <b>afparg</b>(1), <b><a href="/docs/linux/man/8-afpd/">afpd</a></b>(8)</p>
