---
title: "Fennec::Collector(3)"
name: "fennec-collector"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fennec-collector/"
description: "Fennec::Collector – Funnel results from child to parent"
---

<p>Fennec::Collector – Funnel results from child to parent</p> <h2>DESCRIPTION</h2>
<p>The collector is responsible for 2 jobs: 1) In the parent process it is responsible for gathering all test results from the child processes. 2) In the child processes it is responsible for sending results to the parent process.</p> <h2>METHODS SUBCLASSES MUST OVERRIDE</h2>
<dl> 
<dt>$bool = ok( $bool, $description )</dt> 
<dd>Fennec sometimes needs to report the result of an internal check. These checks will pass a boolean true/false value and a description.</dd> 
<dt>diag( $msg )</dt> 
<dd>Fennec uses this to report internal diagnostics messages</dd> 
<dt>end_pid</dt> 
<dd>Called just before a child process exits.</dd> 
<dt>collect</dt> 
<dd>Used by the parent process at an interval to get results from children and display them.</dd>
</dl> <h2>METHODS SUBCLASSES MAY OVERRIDE</h2>
<dl> 
<dt>new</dt> 
<dd>Builds the object from params, then calls init.</dd> 
<dt>init</dt> 
<dd>Called by new</dd> 
<dt>finish</dt> 
<dd>Called at the very end of &quot;done_testing()&quot; no tests should be reported after this.</dd>
</dl> <h2>METHODS SUBCLASSES MUST BE AWARE OF</h2>
<dl> 
<dt>test_count</dt> 
<dd>Holds the test count so far.</dd> 
<dt>test_failed</dt> 
<dd>Holds the number of tests failed so far.</dd> 
<dt>inc_test_count</dt> 
<dd>Used to add 1 to the number of tests.</dd> 
<dt>inc_test_failed</dt> 
<dd>Used to add 1 to the number of failed tests.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Chad Granum</p>
<p>Fennec is free software; Standard perl license (GPL and Artistic).</p>
<p>Fennec is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
