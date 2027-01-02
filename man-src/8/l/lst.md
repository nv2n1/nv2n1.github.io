---
title: "lst(8)"
name: "lst"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lst/"
description: "lst – Start the Lustre LNET Self-test"
---

<p>lst – Start the Lustre LNET Self-test</p> <h2>SYNOPSIS</h2>
<pre><code>lst
lst --list-commands</code></pre><h2>DESCRIPTION</h2>
<p>LNET self-test helps site administrators confirm that Lustre Networking (LNET) has been properly installed and configured. The self-test also confirms that LNET and the network software and hardware underlying it are performing according to expectations.</p>
<p>Every LNET self-test runs in the context of a session. A node can be associated with only one session at a time to ensure the session has exclusive use of the nodes on which it is running. A session is created, controlled and monitored from a single node; this is referred to as the self-test console.</p>
<p>Any node may act as the self-test console. Nodes are named and allocated to a self-test session in groups. This allows all nodes in a group to be referenced by a single name.</p>
<p>Test configurations are built by describing and running test batches. A test batch is simply a named collection of tests, with each test composed of a number of individual point-to-point tests running in parallel. These individual point-to-point tests are instantiated according to the test type, source group, target group and distribution specified when the test is added to the test batch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list-commands</b></dt> 
<dd>Output a list of the commands supported by the lst utility</dd>
</dl> <h2>MODULES</h2>
<p>To run LNET self-test, load these modules: libcfs, lnet, lnet_selftest and any one of the klnds (i.e, ksocklnd, ko2iblnd...). To load all necessary modules, run modprobe lnet_selftest, which recursively loads the modules that lnet_selftest depends on.</p>
<p>There are two types of nodes for LNET self-test: the console node and test nodes. Both node types require all previously-specified modules to be loaded. (The userspace test node does not require these modules.)</p>
<p>A console user can invite a test node to join the test session by running lst add_group <i>NID</i>.</p> <h2>UTILITIES</h2>
<p><b>lst</b> is the user interface for the self-test console (run on console node). It provides a list of commands to control the entire test system, such as create session, create test groups, etc.</p> <h2>EXAMPLE SCRIPT</h2>
<p>Below is a sample LNET self-test script which simulates the traffic pattern of a set of Lustre servers on a TCP network, accessed by Lustre clients on an IB network (connected via LNET routers), with half the clients reading and half the clients writing.</p>

<pre>#!/usr/bin/bash
export LST_SESSION=$$
lst new_session read/write
lst add_group servers 192.168.10.[8,10,12-16]@tcp
lst add_group readers 192.168.1.[1-253/2]@o2ib
lst add_group writers 192.168.1.[2-254/2]@o2ib
lst add_batch bulk_rw
lst add_test --batch bulk_rw --from readers --to servers     brw read check=simple size=1M
lst add_test --batch bulk_rw --from writers --to servers     brw write check=full size=4K
# start running
lst run bulk_rw
# display server stats for 30 seconds
lst stat servers &amp; sleep 30; kill $!
# tear down
lst end_session</pre> <h2>SEE ALSO</h2>
<p>This manual page was extracted from Introduction to LNET Self-Test, section 19.4.1 of the Lustre Operations Manual. For more detailed information, please refer to that document.</p>
