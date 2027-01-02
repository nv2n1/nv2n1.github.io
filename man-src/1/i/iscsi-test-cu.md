---
title: "iscsi-test-cu(1)"
name: "iscsi-test-cu"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iscsi-test-cu/"
description: "iscsi-test-cu – iSCSI/SCSI test suite"
---

<p>iscsi-test-cu – iSCSI/SCSI test suite</p> <h2>SYNOPSIS</h2>
<p>iscsi-test-cu [ OPTIONS ] &lt;ISCSI-PORTAL&gt;</p><p>iscsi-test-cu [-i --initiator-name=&lt;IQN&gt;] [-I --initiator-name-2=&lt;IQN&gt;] [-l --list] [-t --test=&lt;family&gt;|*[.&lt;suite&gt;|*[.&lt;test&gt;|*]]] [-d --dataloss] [-s --allow-sanitize] [-V --Verbose-scsi] [-x --xml] [-? --help]</p><h2>DESCRIPTION</h2>
<p>iscsi-test-cu is a test suite for iSCSI/SCSI.</p> <h2>ISCSI PORTAL URL FORMAT</h2>
<p>iSCSI portal format is 'iscsi://[&lt;username&gt;[%&lt;password&gt;]@]&lt;host&gt;[:&lt;port&gt;]/&lt;iqn-name&gt;/&lt;lun&gt;'</p>
<p>Port is the TCP port on the target to connect to. Default is 3260.</p>
<p>Username and password are only required if the target requires CHAP authentication. Optionally you can specify the username and password via the environment variables LIBISCSI_CHAP_USERNAME and LIBISCSI_CHAP_PASSWORD.</p>
<p>Host can be specified either as a hostname, an IPv4 address or an IPv6 address. Examples:</p>
 <pre>	iscsi://192.0.2.1/iqn.ronnie.test/1
	iscsi://[2001:DB8::1]:3261/iqn.ronnie.test/1
	iscsi://ronnie%password@iscsi.example.com/iqn.ronnie.test/1
      </pre>  <h2>OPTIONS</h2>
<p>-i --initiator-name=&lt;IQN&gt;</p>
<p>All tests use at least one iSCSI connection to the target and this is the initiator name used for that primary session and it defaults to 'iqn.2007-10.com.github:sahlberg:libiscsi:iscsi-test'</p><p>This argument is used to change what initiator name to use for the primary session.</p> <p>-I --initiator-name-2=&lt;IQN&gt;</p>
<p>Some tests use a second connection to the target, such as the 'it nexus loss tests'. The default name used for this second connection is 'iqn.2007-10.com.github:sahlberg:libiscsi:iscsi-test-2'</p><p>This argument is used to change what initiator name to use for the secondary session.</p> <p>-l --list</p>
<p>This argument lists all available tests.</p><p>The tests are divided up into 'families', 'suites' and 'tests' separated by '.'.</p>
 <pre>iscsi-test-cu -l
ALL
ALL.CompareAndWrite
ALL.CompareAndWrite.Simple
ALL.CompareAndWrite.Miscompare
ALL.GetLBAStatus
ALL.GetLBAStatus.Simple
ALL.GetLBAStatus.BeyondEol
...
	    </pre>  <p>-t --test=&lt;family&gt;|*[.&lt;suite&gt;|*[.&lt;test&gt;|*]]</p>
<p>This argument specifies a comma-separated list of the test expressions to run. If this argument is omitted then all tests will be executed. You can also just specify a filename from which to read the list of tests.</p> <pre>To run all tests:
iscsi-test-cu --test=ALL iscsi://192.0.2.1/iqn.ronnie/test/1
To run the READ16 test suite:
iscsi-test-cu --test=SCSI.Read16.* \
  iscsi://192.0.2.1/iqn.ronnie/test/1
To just run a single specific test:
iscsi-test-cu --test=iSCSI.iSCSIResiduals.Read10Invalid \
  iscsi://192.0.2.1/iqn.ronnie/test/1
Run all tests in the TestUnitReady suite and also the Reaqd16.Flags test
iscsi-test-cu --test=SCSI.TestUnitReady.*,SCSI.Read16.Flags \
  iscsi://192.0.2.1/iqn.ronnie/test/1
Run all tests listed in the file ~/tests-to-run
iscsi-test-cu --test=~/tests-to-run
  iscsi://192.0.2.1/iqn.ronnie/test/1
	    </pre>  <p>-d --dataloss</p>
<p>By default the test tool will only run non-destructive tests. To test commands that mutates the data, such as the Write* tests you must specify the --dataloss flag.</p><p>The tests that requre --dataloss will overwrite the data on the LUN and any and all data on that LUN will be destroyed when running these tests.</p> <p>-s --allow-sanitize</p>
<p>The SBC SANITIZE opcode is expected to take significant time before it completes and thus tests for this opcode are not suitable for normal test runs.</p><p>By default any SBC SANITIZE tests will be skipped. Use these arguments if you really want to perform SANITIZE tests.</p> <p>-V --Verbose-scsi</p>
<p>The tests aims to be self-documenting. By specifying the -V flag the test tool will print all SCSI commands that are sent to the device, the arguments and the expected result.</p><p>If a test fails, re-run the failing test with the -V argument to see why it failed. If that also fails it is time to pull out wireshark and have a look at what happened.</p>
 <pre>iscsi-test-cu --test SCSI.Read10.BeyondEol iscsi://192.0.2.1/iqn.ronnie.test/1 -V
Suite: Read10
  Test: BeyondEol ... 
    Test READ10 1-256 blocks one block beyond the end
    Send READ10 (Expecting LBA_OUT_OF_RANGE) LBA:2097152 blocks:1 rdprotect:0 dpo:0 fua:0 fua_nv:0 group:0
    [OK] READ10 returned ILLEGAL_REQUEST/LBA_OUT_OF_RANGE.
...
	    </pre>  <p>-x --xml</p>
<p>This option to produce test results in machine readable format for automated testing.</p><p>iscsi-test-cu can produce machine-readable test results for consumption by your CI server. Use the --xml option with any test suite(s), and a file called CUnitAutomated-Results.xml will be written to your current working directory. These results can be converted to JUnit format using this script: http://git.cyrusimap.org/cyrus-imapd/plain/cunit/cunit-to-junit.pl</p>
<p>The return status of the script reflects whether the tests were successful or not. If you would rather have the script return a status to reflect whether the conversion from cunit to junit was successful you can patch the script with this:</p>
 <pre>diff --git a/cunit-to-junit.pl.orig b/cunit-to-junit.pl
index 7cf9320..9182ff0 100644
--- a/cunit-to-junit.pl.orig
+++ b/cunit-to-junit.pl
@@ -226,4 +226,4 @@ foreach my $s (@suites)
 }
 print &quot;$0: ran $nrun tests, $nfailed failed\n&quot;;
-exit(1) if ($nfailed &gt; 0);
+#exit(1) if ($nfailed &gt; 0);
	    </pre>  <p>-? --help</p>
<p>Display basic help text.</p> <h2>SEE ALSO</h2>
<p><b>http://github.com/sahlberg/libiscsi</b></p>
