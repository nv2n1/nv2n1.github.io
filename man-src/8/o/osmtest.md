---
title: "osmtest(8)"
name: "osmtest"
section: "8"
letter: "o"
url: "/docs/linux/man/8-osmtest/"
description: "osmtest – InfiniBand subnet manager and administration (SM/SA) test program"
---

<p>osmtest – InfiniBand subnet manager and administration (SM/SA) test program</p>
 <h2>SYNOPSIS</h2>
<pre><code>osmtest [-f(low) &lt;c|a|v|s|e|f|m|q|t&gt;] [-w(ait) &lt;trap_wait_time&gt;] [-d(ebug) &lt;number&gt;] [-m(ax_lid) &lt;LID in hex&gt;] [-g(uid)[=]&lt;GUID in hex&gt;] [-p(ort)] [-i(nventory) &lt;filename&gt;] [-s(tress)] [-M(ulticast_Mode)] [-t(imeout) &lt;milliseconds&gt;] [-l | --log_file] [-v] [-vf &lt;flags&gt;] [-h(elp)]</code></pre><h2>DESCRIPTION</h2>
<p>osmtest is a test program to validate InfiniBand subnet manager and administration (SM/SA).</p>
<p>Default is to run all flows with the exception of the QoS flow.</p>
<p>osmtest provides a test suite for opensm.</p>
<p>osmtest has the following capabilities and testing flows:</p>
<p>It creates an inventory file of all available Nodes, Ports, and PathRecords, including all their fields. It verifies the existing inventory, with all the object fields, and matches it to a pre-saved one. A Multicast Compliancy test. An Event Forwarding test. A Service Record registration test. An RMPP stress test. A Small SA Queries stress test.</p>
<p>It is recommended that after installing opensm, the user should run &quot;osmtest -f c&quot; to generate the inventory file, and immediately afterwards run &quot;osmtest -f a&quot; to test OpenSM.</p>
<p>Another recommendation for osmtest usage is to create the inventory when the IB fabric is stable, and occasionally run &quot;osmtest -v&quot; to verify that nothing has changed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--flow</b></dt> 
<dd>This option directs osmtest to run a specific flow: <br/> FLOW DESCRIPTION <br/> c = create an inventory file with all nodes, ports and paths <br/> a = run all validation tests (expecting an input inventory) <br/> v = only validate the given inventory file <br/> s = run service registration, deregistration, and lease test <br/> e = run event forwarding test <br/> f = flood the SA with queries according to the stress mode <br/> m = multicast flow <br/> q = QoS info: dump VLArb and SLtoVL tables <br/> t = run trap 64/65 flow (this flow requires running of external tool) <br/> (default is all flows except QoS)</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>This option specifies the wait time for trap 64/65 in seconds It is used only when running -f t - the trap 64/65 flow (default to 10 sec)</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>This option specifies a debug option. These options are not normally needed. The number following -d selects the debug option to enable as follows: <p> <br/> OPT Description <br/> --- ----------------- <br/> -d0 - Ignore other SM nodes <br/> -d1 - Force single threaded dispatching <br/> -d2 - Force log flushing after each log message <br/> -d3 - Disable multicast support <br/> -d4 - Use full world path record queries</p> </dd> 
<dt><b>-m</b>, <b>--max_lid</b></dt> 
<dd>This option specifies the maximal LID number to be searched for during inventory file build (default to 100)</dd> 
<dt><b>-g</b>, <b>--guid</b></dt> 
<dd>This option specifies the local port GUID value with which OpenSM should bind. OpenSM may be bound to 1 port at a time. If GUID given is 0, OpenSM displays a list of possible port GUIDs and waits for user input. Without -g, OpenSM trys to use the default port.</dd> 
<dt><b>-p</b>, <b>--port</b></dt> 
<dd>This option displays a menu of possible local port GUID values with which osmtest could bind</dd> 
<dt><b>-i</b>, <b>--inventory</b></dt> 
<dd>This option specifies the name of the inventory file. Normally, osmtest expects to find an inventory file, which osmtest uses to validate real-time information received from the SA during testing If -i is not specified, osmtest defaults to the file ´osmtest.dat´ See -f c option for related information</dd> 
<dt><b>-s</b>, <b>--stress</b></dt> 
<dd>This option runs the specified stress test instead of the normal test suite Stress test options are as follows: <p> <br/> OPT Description <br/> --- ----------------- <br/> -s1 - Single-MAD (RMPP) response SA queries <br/> -s2 - Multi-MAD (RMPP) response SA queries <br/> -s3 - Multi-MAD (RMPP) Path Record SA queries <br/> -s4 - Single-MAD (non RMPP) get Path Record SA queries</p> <p>Without -s, stress testing is not performed</p> </dd> 
<dt><b>-M</b>, <b>--Multicast_Mode</b></dt> 
<dd>This option specify length of Multicast test: <p> <br/> OPT Description <br/> --- ----------------- <br/> -M1 - Short Multicast Flow (default) - single mode <br/> -M2 - Short Multicast Flow - multiple mode <br/> -M3 - Long Multicast Flow - single mode <br/> -M4 - Long Multicast Flow - multiple mode</p> <p>Single mode - Osmtest is tested alone, with no other apps that interact with OpenSM MC</p> <p>Multiple mode - Could be run with other apps using MC with OpenSM. Without -M, default flow testing is performed</p> </dd> 
<dt><b>-t</b>, <b>--timeout</b></dt> 
<dd>This option specifies the time in milliseconds used for transaction timeouts. Specifying -t 0 disables timeouts. Without -t, OpenSM defaults to a timeout value of 200 milliseconds.</dd> 
<dt><b>-l</b>, <b>--log_file</b></dt> 
<dd>This option defines the log to be the given file. By default the log goes to stdout.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>This option increases the log verbosity level. The -v option may be specified multiple times to further increase the verbosity level. See the -vf option for more information about. log verbosity.</dd> 
<dt><b>-V</b></dt> 
<dd>This option sets the maximum verbosity level and forces log flushing. The -V is equivalent to '-vf 0xFF -d 2'. See the -vf option for more information about. log verbosity.</dd> 
<dt><b>-vf</b></dt> 
<dd>This option sets the log verbosity level. A flags field must follow the -D option. A bit set/clear in the flags enables/disables a specific log level as follows: <p> <br/> BIT LOG LEVEL ENABLED <br/> ---- ----------------- <br/> 0x01 - ERROR (error messages) <br/> 0x02 - INFO (basic messages, low volume) <br/> 0x04 - VERBOSE (interesting stuff, moderate volume) <br/> 0x08 - DEBUG (diagnostic, high volume) <br/> 0x10 - FUNCS (function entry/exit, very high volume) <br/> 0x20 - FRAMES (dumps all SMP and GMP frames) <br/> 0x40 - ROUTING (dump FDB routing information) <br/> 0x80 - currently unused.</p> <p>Without -vf, osmtest defaults to ERROR + INFO (0x3) Specifying -vf 0 disables all messages Specifying -vf 0xFF enables all messages (see -V) High verbosity levels may require increasing the transaction timeout with the -t option</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this usage info then exit.  </dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Hal Rosenstock</dt> 
<dd>&lt;<i>hal.rosenstock@gmail.com</i>&gt;</dd> 
<dt>Eitan Zahavi</dt> 
<dd>&lt;<i>eitan@mellanox.co.il</i>&gt;</dd>
</dl>
