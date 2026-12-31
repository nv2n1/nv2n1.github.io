---

title: "dbpmda(1)"
name: "dbpmda"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbpmda/"
description: "dbpmda – debugger for Performance Co-Pilot PMDAs"
---

<p><b>dbpmda</b> - debugger for Performance Co-Pilot PMDAs</p> <h2>SYNOPSIS</h2>
<pre><code>dbpmda [-D debug] [-efiv?] [-n pmnsfile] [-q timeout] [-U username]</code></pre><h2>DESCRIPTION</h2>
<p><b>dbpmda</b> is an interactive interface to the interactions between a Performance Metric Domain Agent (<b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)) and the Performance Metric Collector Daemon (<b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)). This allows PMDAs to be attached, initialized and exercised to test for correctness.</p>
<p><b>dbpmda</b> interactively prompts the user for commands, many of which emulate the Protocol Data Units (PDUs) that may be sent by a <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) process. After running <b>dbpmda</b>, enter the command <b>help</b> to get a list of the available commands. The example section below illustrates a session using <b>dbpmda</b> to test a PMDA.</p>
<p>To simplify repetitive testing of a PMDA, the file <i>.dbpmdarc</i> in the current working directory can contain a list of commands that will be executed by <b>dbpmda</b> on startup, before the user is prompted to enter further commands interactively. While processing the <i>.dbpmdarc</i> file, interactive mode and command echoing are enabled and then reset at the end of the <i>.dbpmdarc</i> file (see the <b>-i</b> and <b>-e</b> command line options below).</p>
<p>The <b>-f</b> command line option prevents startup processing of a <i>.dbpmdarc</i> file (if it exists).</p>
<p>If the system supports <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) then this will be used to read commands when input is from a tty device, so history and command line editing are available.</p>
<p>As there are no timeout constraints on a PMDA while using <b>dbpmda</b> (as compared to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)), another debugger like <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) can be used on the PMDA process once it has been attached to <b>dbpmda</b>.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-e</b>, <b>--echo-input</b></dt> 
<dd>Echo the input to <b>stdout</b>. This is useful when the input is redirected from a file.</dd> 
<dt><b>-f</b>, <b>--norc</b></dt> 
<dd>Do not process the <b>.dbpmdarc</b> file.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Emulate interactive behavior and prompt for new commands, even if standard input is not a tty device.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-q</b> <i>timeout</i>, <b>--creds-timeout</b>=<i>timeout</i></dt> 
<dd>The pmcd to agent version exchange protocol (new in PCP 2.0 - introduced to provide backward compatibility) uses this timeout to specify how long <b>dbpmda</b> should wait before assuming that no version response is coming from an agent. If this timeout is reached, the agent is assumed to be an agent which does not understand the PCP 2.0 protocol. The default timeout interval is three seconds, but the <b>-q</b> option allows an alternative timeout interval (which must be greater than zero) to be specified. The unit of time is seconds.</dd> 
<dt><b>-U</b> <i>username</i>, <b>--username</b>=<i>username</i></dt> 
<dd>User account under which to run <b>dbpmda</b>.</dd> 
<dt><b>-v</b>, <b>--valgrind</b></dt> 
<dd>Useful when running <b>dbpmda</b> under the control of <b><a href="/docs/linux/man/1-valgrind/">valgrind</a></b>(1) to triage problems in a DSO PMDA. If the <b>-v</b> option is used then <b>dbpmda</b> will do not call <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3) before exiting, this allows <b><a href="/docs/linux/man/1-valgrind/">valgrind</a></b>(1) to access the symbol table of the DSO PMDA when reporting which makes debugging much easier.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Below is a <b>dbpmda</b> session using the <i>simple</i> PMDA. A <b>.dbpmdarc</b> file is used to set the debugging option, open the PMDA and display the current status of the debugger:</p>

<pre>$ cat .dbpmdarc
debug libpmda
open dso pmda_simple.so simple_init 253
status</pre><p>When <b>dbpmda</b> is run, the commands in the <b>.dbpmdarc</b> file are executed first:</p>

<pre>$ dbpmda
.dbpmdarc&gt; debug libpmda
.dbpmdarc&gt; open dso pmda_simple.so simple_init 253
[Fri Sep 19 10:19:55] dbpmda(11651) Debug: pmdaInit: PMDA simple DSO: Metric 0.0.1(1) matched to indom 253.0(0)
[Fri Sep 19 10:19:55] dbpmda(11651) Debug: pmdaInit: PMDA simple DSO: help file $PCP_PMDAS_DIR/simple/help opened
[Fri Sep 19 10:19:55] dbpmda(11651) Info: name        = simple DSO
[Fri Sep 19 10:19:55] dbpmda(11651) Info: domain      = 253
[Fri Sep 19 10:19:55] dbpmda(11651) Info: num metrics = 4
[Fri Sep 19 10:19:55] dbpmda(11651) Info: num indom   = 1
[Fri Sep 19 10:19:55] dbpmda(11651) Info: direct map  = 1
.dbpmdarc&gt; status
Namespace:              (default)
PMDA:                   ./pmda_simple.so
Connection:             dso
DSO Interface Version:  7
PMDA PMAPI Version:     2
Debug options:          libpmda
Timer:                  off
Getdesc:                off
Getiname:               off
Dump Instance Profile state=INCLUDE, 0 profiles
.dbpmdarc&gt;</pre><p>To examine the metric and instance domain metadata, the <b>desc</b> and <b>instance</b> commands can be used. Metrics may be identified either by name, or using the numeric ``dotted'' notation to specify the domain, cluster and item fields of a PMID. Instance domains must be identified using a numeric ``dotted'' notation to specify the domain and serial fields. The syntax for most commands will be displayed if the command is given without any arguments:</p>

<pre>dbpmda&gt; desc 253.0.0
PMID: 253.0.0
    Data Type: 32-bit unsigned int  InDom: PM_INDOM_NULL 0xffffffff
    Semantics: instant  Units: none
dbpmda&gt; instance
instance indom# [ number | name | &quot;name&quot; ]
dbpmda&gt; instance 253.0
pmInDom: 253.0
[  0] inst: 0 name: &quot;red&quot;
[  1] inst: 1 name: &quot;green&quot;
[  2] inst: 2 name: &quot;blue&quot;</pre><p>To test the most important component of a PMDA, the <b>fetch</b>, it is often useful to determine the time it takes the PMDA to respond. The <b>timer</b> may be turned on before giving a <b>fetch</b>:</p>

<pre>dbpmda&gt; timer on
dbpmda&gt; fetch simple.numfetch 253.0.1
PMID(s): 253.0.0 253.0.1
pmResult dump from 0x100078e0 timestamp: 0.000000 11:00:00.000 numpmid: 2
  253.0.0 (simple.numfetch): numval: 1 valfmt: 0 vlist[]:
   value 1 1.4012985e-45 0x1
  253.0.1 (simple.color): numval: 3 valfmt: 0 vlist[]:
    inst [0 or ???] value 1 1 1.4012985e-45 0x1
    inst [1 or ???] value 101 1.4153114e-43 0x65
    inst [2 or ???] value 201 2.8166099e-43 0xc9
Timer: 0.003921 seconds
dbpmda&gt; timer off</pre><p>The integer, floating point and hex translations of the values in the <i>pmResult</i> structure are dumped if <b>getdesc</b> is set to <b>off</b> (the default). Setting <b>getdesc</b> to <b>on</b> also fetches the metric metadata (or <b>pmDesc</b>) and this would result in only integer values being dumped in the above fetch as the metric metadata describes the metric type to be 32-bit unsigned integers.</p>
<p>Similarly, the <b>getiname</b> setting controls the lookup of external instance names for metrics with an associated instance domain. When <b>off</b> (the default) the output is as above. When <b>on</b> the instance ``names'' ??? are translated into their external instance names by the PMDA and reported as below:</p>

<pre>dbpmda&gt; getiname on
dbpmda&gt; fetch simple.color
PMID(s): 253.0.1
pmResult dump from 0x100078e0 timestamp: 0.000000 11:00:00.000 numpmid: 1
  253.0.1 (simple.color): numval: 3 valfmt: 0 vlist[]:
    inst [0 or &quot;red&quot;] value 4
    inst [1 or &quot;green&quot;] value 104
    inst [2 or &quot;blue&quot;] value 204</pre><p>Because the metric metadata is required to do the instance name lookup, setting <b>getiname</b> to <b>on</b> implicitly sets <b>getdesc</b> to <b>on</b>.</p>
<p>Note that if either <b>getdesc</b> or <b>getiname</b> are set <b>on</b> then each <b>fetch</b> involves additional calls on the PMDA. For a PMDA under development this may not be a good idea, which is why both settings default to <b>off</b>.</p>
<p>The simple PMDA also supports the <b>store</b> operation which can be tested with subsequent <b>fetch</b> commands:</p>

<pre>dbpmda&gt; store simple.numfetch &quot;42&quot;
PMID: 253.0.0
Getting description...
Getting Result Structure...
253.0.0: 2 -&gt; 42
dbpmda&gt; fetch simple.numfetch
PMID(s): 253.0.0
pmResult dump from 0x100078e0 timestamp: 0.000000 11:00:00.000 numpmid: 1
  253.0.0 (simple.numfetch): numval: 1 valfmt: 0 vlist[]:
   value 43</pre><p>The value argument in the <b>store</b> command must be a string, which is enclosed in either single quotes (') or double quotes (&quot;).</p>
<p>A <b>profile</b> can be specified for each instance domain which includes all, some or no instances:</p>

<pre>dbpmda&gt; help profile
profile indom# [ all | none ]
profile indom# [ add | delete ] number
For the instance domain specified, the profile may be changed to
include 'all' instances, no instances, add an instance or delete
an instance.
dbpmda&gt; profile 253.0 none
dbpmda&gt; getdesc on
dbpmda&gt; fetch 253.0.1
PMID(s): 253.0.1
pmResult dump from 0x100078e0 timestamp: 0.000000 11:00:00.000 numpmid: 1
  253.0.1 (simple.color): No values returned!
dbpmda&gt; profile 253.0 add 2
dbpmda&gt; fetch 253.0.1
PMID(s): 253.0.1
pmResult dump from 0x100078e0 timestamp: 0.000000 11:00:00.000 numpmid: 1
  253.0.1 (simple.color): numval: 1 valfmt: 0 vlist[]:
   value 202
dbpmda&gt; profile 253.0 add 0
dbpmda&gt; fetch 253.0.1
PMID(s): 253.0.1
pmResult dump from 0x100078e0 timestamp: 0.000000 11:00:00.000 numpmid: 1
  253.0.1 (simple.color): numval: 2 valfmt: 0 vlist[]:
    inst [0 or ???] value 2
    inst [2 or ???] value 203
dbpmda&gt; status
Namespace:              (default)
PMDA:                   ./pmda_simple.so
Connection:             dso
DSO Interface Version:  7
PMDA PMAPI Version:     2
Debug options:          (none)
Timer:                  off
Getdesc:                off
Getiname:               off
Dump Instance Profile state=INCLUDE, 1 profiles
        Profile [0] indom=1061158913 [253.0] state=EXCLUDE 2 instances
                Instances: [2] [0]
dbpmda&gt; quit</pre>
<p>The <b>watch</b> command (usage: <b>watch</b> <i>filename</i> ) opens an xterm window which tails the specified log file. This window must be closed by the user when no longer required.</p>
<p>The <b>wait</b> command is equivalent to <b><a href="/docs/linux/man/1-sleep/">sleep</a></b>(1) and takes a single integer argument (wait time in seconds).</p>
<p>The introduction of dynamic subtrees in the PMNS and PMDA_INTERFACE_4 in <i>libpcp_pmda</i> has led to additional commands being supported in <b>dbpmda</b> to exercise the associated dynamic PMNS services. The examples below are based on the <i>sample</i> PMDA.</p>

<pre>$ dbpmda
dbpmda&gt; open pipe /var/lib/pcp/pmdas/sample/pmdasample -d 29
Start pmdasample PMDA: /var/lib/pcp/pmdas/sample/pmdasample -d 29
dbpmda&gt; children sample.secret
Metric: sample.secret
   non-leaf foo
       leaf bar
dbpmda&gt; traverse sample.secret.foo
Metric: sample.secret.foo
   sample.secret.foo.bar.max.redirect
   sample.secret.foo.one
   sample.secret.foo.two
   sample.secret.foo.bar.three
   sample.secret.foo.bar.four
   sample.secret.foo.bar.grunt.five
   sample.secret.foo.bar.grunt.snort.six
   sample.secret.foo.bar.grunt.snort.huff.puff.seven
dbpmda&gt; pmid sample.secret.foo.bar.four
Metric: sample.secret.foo.bar.four
   29.0.1004
dbpmda&gt; name 29.0.1006
PMID: 29.0.1006
   sample.secret.foo.bar.grunt.snort.six</pre><p>The <b>children</b> command returns the next name component for all the direct descendants of a node within a dynamic subtree of the PMNS. The related <b>traverse</b> command returns the full metric names for all leaf nodes in the PMNS below the specified non-leaf node in a dynamic subtree of the PMNS.</p>
<p>The <b>name</b> and <b>pmid</b> commands exercise the translation of metric names to PMIDs (and vice versa) for metrics within a dynamic subtree of the PMNS.</p>
<p>If the commands <b>children</b>, <b>traverse</b>, <b>pmid</b> or <b>name</b> are used with a PMDA that is <b>not</b> using PMDA_INTERFACE_4 or with performance metric names that are not part of a dynamic subtree of the PMNS, then the PMDA would be expected to return errors (PM_ERR_NAME or PM_ERR_PMID) to reflect the fact that the operation is in error (outside a dynamic subtree of the PMNS it is <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and not the PMDA that is responsible for implementing these functions).</p>
<p>Client authentication mechanisms have been incorporated into the PMCS, providing per-user (and per-connection) information that is available to PMDAs. A PMDA using PMDA_INTERFACE_6 or later in <i>libpcp_pmda</i> is able to make use of the &quot;attribute&quot; method to gain visibility into these authenticated connections, with access to information including user and group identifiers, user name, and so on. The need to exercise and debug this interface has led to a new <b>dbpmda</b> command. The following example is based on the <i>sample</i> PMDA.</p>

<pre>$ dbpmda
dbpmda&gt; open pipe pmdasample -D AUTH -l logfile
Start pmdasample PMDA: pmdasample -D AUTH -l logfile
dbpmda&gt; attr &quot;username&quot; &quot;tanya&quot;
Attribute: username=tanya
Success
dbpmda&gt; attr 11 &quot;0&quot;
Attribute: userid=0
Success
dbpmda&gt;</pre><p>The <b>attr</b> command passes connection attributes (PCP_ATTR_XXXX keys) and their values into a PMDA in much the same way that PMCD would for a client connection. <b>dbpmda</b> always passes a client context identifier of zero, and while no validity checking on values is performed only recognised attributes can be set.</p>
<p>In the example above the <i>AUTH</i> debugging option is set for the PMDA, which uses this in its attribute callback and records each attribute and value pair sent to it in its <i>logfile</i>.</p>
<p>Note that authentication checks have already been performed by PMCD by the time a PMDA is presented with these attributes, so no further verification is necessary by the PMDA.</p>
<p>The <b>debug</b> command takes one or more debug options separated by whitespace or a comma. This can be used to selectively enable debugging output from various modules of the PCP libraries that the PMDA will be linked with. If the option is prefixed by a minus ``-'' the corresponding debugging option is disabled. The options are the same debug names as reported by the <b>-l</b> option to <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) and/or their deprecated equivalent numeric values as reported by the <b>-ol</b> options to <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1). The special ``option'' <b>none</b> turns all debugging off and the special ``option'' <b>all</b> enables all the debugging options.</p> <h2>CAVEATS</h2>
<p>A value cannot be stored into metrics of type <b>PM_TYPE_AGGREGATE</b> or <b>PM_TYPE_EVENT</b>.</p>
<p><b>dbpmda</b> uses <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b>exec</b>(2) to attach to daemon PMDAs. <b>dbpmda</b> makes no attempt to detect the termination of the daemon PMDA process, so it is possible for a PMDA to exit unexpectedly without any notification. However, any further communication attempts with the PMDA will result in errors which will indicate that the PMDA is no longer responding.</p> <h2>FILES</h2>
<dl> 
<dt><i>./.dbpmdarc</i></dt> 
<dd>List of commands to do on startup.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b>exec</b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
