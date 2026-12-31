---

title: "condor_status(1)"
name: "condor_status"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_status/"
description: "Display status of the HTCondor pool"
---

<p>condor_status – HTCondor Manual</p>
<p>Display status of the HTCondor pool</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_status [-debug ] [help options ] [query options ] [display options ] [custom options ] [name ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_status</i> is a versatile tool that may be used to monitor and query the HTCondor pool. The <i>condor_status</i> tool can be used to query resource information, submitter information, and daemon master information. The specific query sent and the resulting information display is controlled by the query options supplied. Queries and display formats can also be customized.</p>
<p>The options that may be supplied to <i>condor_status</i> belong to five groups:</p> <ul> <li><b>Help options</b> provide information about the <i>condor_status</i> tool.</li> <li><b>Query options</b> control the content and presentation of status information.</li> <li><b>Display options</b> control the display of the queried information.</li> <li><b>Custom options</b> allow the user to customize query and display information.</li> <li><b>Host options</b> specify specific machines to be queried</li>
</ul><p>At any time, only one <i>help option</i>, one <i>query option</i> and one <i>display</i> <i>option</i> may be specified. Any number of <i>custom options</i> and <i>host</i> <i>options</i> may be specified.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-help</b></dt> 
<dd>(Help option) Display usage information.</dd> 
<dt><b>-diagnose</b></dt> 
<dd>(Help option) Print out ClassAd query without performing the query.</dd> 
<dt><b>-absent</b></dt> 
<dd>(Query option) Query for and display only absent resources.</dd> 
<dt><b>-ads</b> <i>filename</i></dt> 
<dd>(Query option) Read the set of ClassAds in the file specified by <i>filename</i>, instead of querying the <i>condor_collector</i>.</dd> 
<dt><b>-annex</b> <i>name</i></dt> 
<dd>(Query option) Query for and display only resources in the named annex.</dd> 
<dt><b>-any</b></dt> 
<dd>(Query option) Query all ClassAds and display their type, target type, and name.</dd> 
<dt><b>-avail</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds and identify resources which are available.</dd> 
<dt><b>-claimed</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds and print information about claimed resources.</dd> 
<dt><b>-cod</b></dt> 
<dd>(Query option) Display only machine ClassAds that have COD claims. Information displayed includes the claim ID, the owner of the claim, and the state of the COD claim.</dd> 
<dt><b>-collector</b></dt> 
<dd>(Query option) Query <i>condor_collector</i> ClassAds and display attributes.</dd> 
<dt><b>-defrag</b></dt> 
<dd>(Query option) Query <i>condor_defrag</i> ClassAds.</dd> 
<dt><b>-direct</b> <i>hostname</i></dt> 
<dd>(Query option) Go directly to the given host name to get the ClassAds to display. By default, returns the <i>condor_startd</i> ClassAd. If <b>-schedd</b> is also given, return the <i>condor_schedd</i> ClassAd on that host.</dd> 
<dt><b>-grid</b></dt> 
<dd>(Query option) Query grid resource ClassAds.</dd> 
<dt><b>-java</b></dt> 
<dd>(Query option) Display only Java-capable resources.</dd> 
<dt><b>-license</b></dt> 
<dd>(Query option) Display license attributes.</dd> 
<dt><b>-master</b></dt> 
<dd>(Query option) Query <i>condor_master</i> ClassAds and display daemon master attributes.</dd> 
<dt><b>-negotiator</b></dt> 
<dd>(Query option) Query <i>condor_negotiator</i> ClassAds and display attributes.</dd> 
<dt><b>-pool</b> <i>centralmanagerhostname[:portnumber]</i></dt> 
<dd>(Query option) Query the specified central manager using an optional port number. <i>condor_status</i> queries the machine specified by the configuration variable COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt; by default.</dd> 
<dt><b>-run</b></dt> 
<dd>(Query option) Display information about machines currently running jobs.</dd> 
<dt><b>-schedd</b></dt> 
<dd>(Query option) Query <i>condor_schedd</i> ClassAds and display attributes.</dd> 
<dt><b>-server</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds and display resource attributes.</dd> 
<dt><b>-startd</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds.</dd> 
<dt><b>-state</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds and display resource state information.</dd> 
<dt><b>-broken</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds of broken slots or broken machines and display a reason. Use with <b>-startd</b> to see broken machines.</dd> 
<dt><b>-healthy[:verbose]</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds of unhealthy slots or broken machines and display a health factor and the failed health expressions. Use with <b>-slot</b> to see health factor and reason per slot. If <b>:verbose</b> is added, then all machines or slots are printed. Otherwise slots or machines that have full health and are not broken are counted but not printed.</dd> 
<dt><b>-lvm</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds of slots current enforced disk usage. Ues with <b>-startd</b> to see which <i>condor_startd</i>s are enforcing disk usage.</dd> 
<dt><b>-snapshot</b> <i>[details]</i></dt> 
<dd>(Query option) Can only be used if the <b>-direct</b> option has been specified. Requests a full snapshot of the internal state, also including <i>Machine.Extras</i> from cron jobs or resource monitors.</dd> 
<dt><b>-statistics</b> <i>WhichStatistics</i></dt> 
<dd>(Query option) Can only be used if the <b>-direct</b> option has been specified. Identifies which Statistics attributes to include in the ClassAd. <i>WhichStatistics</i> is specified using the same syntax as defined for STATISTICS_TO_PUBLISH &lt;href=&quot;../admin-manual/configuration/global.html#STATISTICS_TO_PUBLISH&quot;&gt;.</dd> 
<dt><b>-storage</b></dt> 
<dd>(Query option) Display attributes of machines with network storage resources.</dd> 
<dt><b>-submitters</b></dt> 
<dd>(Query option) Query ClassAds sent by submitters and display important submitter attributes.</dd> 
<dt><b>-subsystem</b> <i>type</i></dt> 
<dd>(Query option) If <i>type</i> is one of <i>collector</i>, <i>negotiator</i>, <i>master</i>, <i>schedd</i>, or <i>startd</i>, then behavior is the same as the query option without the <b>-subsystem</b> option. For example, <b>-subsystem</b> <i>collector</i> is the same as <b>-collector</b>. A value of <i>type</i> of <i>CkptServer</i>, <i>Machine</i>, <i>DaemonMaster</i>, or <i>Scheduler</i> targets that type of ClassAd.</dd> 
<dt><b>-vm</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds, and display only VM-enabled machines. Information displayed includes the machine name, the virtual machine software version, the state of machine, the virtual machine memory, and the type of networking.</dd> 
<dt><b>-offline</b></dt> 
<dd>(Query option) Query <i>condor_startd</i> ClassAds, and display, for each machine with at least one offline universe, which universes are offline for it.</dd> 
<dt><b>-attributes</b> <i>Attr1[,Attr2 ...]</i></dt> 
<dd>(Display option) Explicitly list the attributes in a comma separated list which should be displayed when using the <b>-xml</b>, <b>-json</b> or <b>-long</b> options. Limiting the number of attributes increases the efficiency of the query.</dd> 
<dt><b>-expert</b></dt> 
<dd>(Display option) Display shortened error messages.</dd> 
<dt><b>-long</b></dt> 
<dd>(Display option) Display entire ClassAds. Implies that totals will not be displayed.</dd> 
<dt><b>-limit</b> num</dt> 
<dd>(Query option) At most <i>num</i> results should be displayed.</dd> 
<dt><b>-sort</b> <i>expr</i></dt> 
<dd>(Display option) Change the display order to be based on ascending values of an evaluated expression given by <i>expr</i>. Evaluated expressions of a string type are in a case insensitive alphabetical order. If multiple <b>-sort</b> arguments appear on the command line, the primary sort will be on the leftmost one within the command line, and it is numbered 0. A secondary sort will be based on the second expression, and it is numbered 1. For informational or debugging purposes, the ClassAd output to be displayed will appear as if the ClassAd had two additional attributes. <b>CondorStatusSortKeyExpr&lt;N&gt;</b> is the expression, where <b>&lt;N&gt;</b> is replaced by the number of the sort. <b>CondorStatusSortKey&lt;N&gt;</b> gives the result of evaluating the sort expression that is numbered <b>&lt;N&gt;</b>.</dd> 
<dt><b>-totals</b></dt> 
<dd>(Display option) Display totals only.</dd> 
<dt><b>-xml</b></dt> 
<dd>(Display option) Display entire ClassAds, in XML format. The XML format is fully defined in the reference manual, obtained from the ClassAds web page, with a link at &lt;http://htcondor.org/classad/classad.html&gt;.</dd> 
<dt><b>-json</b></dt> 
<dd>(Display option) Display entire ClassAds in JSON format.</dd> 
<dt><b>-constraint</b> <i>const</i></dt> 
<dd>(Custom option) Add constraint expression.</dd> 
<dt><b>-compact</b></dt> 
<dd>(Custom option) Show compact form, with a single line per machine using information from the partitionable slot. Some information will be incorrect if the machine has static slots.</dd> 
<dt><b>-autoformat[:jlhVrTY,tng]</b> <i>attr1 [attr2 ...]</i> or <b>-af[:jlhVrTY,tng]</b> <i>attr1 [attr2 ...]</i></dt> 
<dd>(Output option) Display attribute(s) or expression(s) formatted in a default way according to attribute types. This option takes an arbitrary number of attribute names as arguments, and prints out their values, with a space between each value and a newline character after the last value. It is like the <b>-format</b> option without format strings. This output option does not work in conjunction with the <b>-run</b> option. <p>It is assumed that no attribute names begin with a dash character, so that the next word that begins with dash is the start of the next option. The <b>autoformat</b> option may be followed by a colon character and formatting qualifiers to deviate the output formatting from the default:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Qualifier</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">j</td> <td>Print the job ID as the first field</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">l</td> <td>Label each field</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">h</td> <td>Print column headings before the first line of output</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">V</td> <td>Use %V rather than %v for formatting (string values are quoted)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">r</td> <td>Print &quot;raw&quot;, or unevaluated values</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">T</td> <td>Use %T formatting. Use for elapsed time values in seconds</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Y</td> <td>Use %Y formatting. Use for unix timestamp values</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">,</td> <td>Add a comma character after each field</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">t</td> <td>Add a tab character before each field instead of the default space character</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">n</td> <td>Add a newline character after each field</td> </tr> <tr> <td style="border-right-style: solid;">g</td> <td>Add a newline character between ClassAds, and suppress spaces before each field</td> </tr> </table> <p>Use <b>-af:h</b> to get tabular values with headings.</p> <p>Use <b>-af:lrng</b> to get -long equivalent format.</p> <p>The newline and comma characters may not be used together. The <b>l</b> and <b>h</b> characters may not be used together.</p> </dd> 
<dt><b>-aaf[:VrTY]</b> <i>attr1 [attr2 ...]</i></dt> 
<dd>(output option) Like <b>-autoformat</b>, but instead of replacing the standard output columns, appends the specified attribute(s) as additional columns after whatever standard format or <b>-print-format* file is in</b> <b>effect.</b> <b>Accepts the **-autoformat</b> V, r, T or Y format qualifiers which will affect only the appended columns. This option allows adding extra information to the default <i>condor_status</i> output without losing the standard columns. Appended columns will use the column separator and row terminator characters from the format that is appended to.</dd> 
<dt><b>-format</b> <i>fmt attr</i></dt> 
<dd>(Custom option) Display attribute or expression <i>attr</i> in format <i>fmt</i>. To display the attribute or expression the format must contain a single <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style conversion specifier. Attributes must be from the resource ClassAd. Expressions are ClassAd expressions and may refer to attributes in the resource ClassAd. If the attribute is not present in a given ClassAd and cannot be parsed as an expression, then the format option will be silently skipped. The conversion specifier must match the type of the attribute or expression: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Specifier</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%s</td> <td>Suitable for strings such as <b>Name</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%d</td> <td>Suitable for integers such as <b>LastHeardFrom</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%f</td> <td>Suitable for floating point numbers such as LoadAvg &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#LoadAvg&quot;&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%v</td> <td>Identifies the type of the attribute, and then prints the value in an appropriate format</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%V</td> <td>Identifies the type of the attribute, and then prints the value in an appropriate format as it would appear in the <b>-long</b> format. As an example, strings used with %V will have quote marks</td> </tr> <tr> <td style="border-right-style: solid;">%r</td> <td>Prints the unevaluated, or raw values</td> </tr> </table> <p>An incorrect format will result in undefined behavior. Do not use more than one conversion specifier in a given format. More than one conversion specifier will result in undefined behavior. To output multiple attributes repeat the <b>-format</b> option once for each desired attribute. Like <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style formats, one may include other text that will be reproduced directly. A format without any conversion specifiers may be specified, but an attribute is still required. Include a backslash followed by an 'n' to specify a line break.</p> </dd> 
<dt><b>-print-format</b> <i>file</i></dt> 
<dd>Read output formatting information from the given custom print format file. see /classads/print-formats for more information about custom print format files.</dd> 
<dt><b>-target</b> <i>filename</i></dt> 
<dd>(Custom option) Where evaluation requires a target ClassAd to evaluate against, file <i>filename</i> contains the target ClassAd.</dd> 
<dt><b>-merge</b> <i>filename</i></dt> 
<dd>(Custom option) Ads will be read from <i>filename</i>, which may be <b>-</b> to indicate standard in, and compared to the ads selected by the query specified by the remainder of the command line. Ads will be considered the same if their sort keys match; sort keys may be specified with [<b>-sort</b> <i>&lt;key&gt;</i>]. This option will cause up to three tables to print, in the following order, depending on where a given ad appeared: first, the ads which appeared in the query but not in <i>filename</i>; second, the ads which appeared in both the query and in <i>filename</i>; third, the ads which appeared in <i>filename</i> but not in the query. <p>By default, banners will label each table. If <b>-xml</b> is also given, the same banners will separate three valid XML documents, one for each table. If <b>-json</b> is also given, a single JSON object will be produced, with the usual JSON output for each table labeled as an element in the object.</p> <p>The <b>-annex</b> option changes this default so that the banners are not printed and the tables are formatted differently. In this case, the ads in <i>filename</i> are expected to have different contents from the ads in the query, so many others will behave strangely.</p> </dd>
</dl>
<h2>GENERAL REMARKS</h2> <ul> <li>The default output from <i>condor_status</i> is formatted to be human readable, not script readable. In an effort to make the output fit within 80 characters, values in some fields might be truncated. Furthermore, the HTCondor Project can (and does) change the formatting of this default output as we see fit. Therefore, any script that is attempting to parse data from <i>condor_status</i> is strongly encouraged to use the <b>-format</b> option (described above).</li> <li>The information obtained from <i>condor_startd</i> and <i>condor_schedd</i> daemons may sometimes appear to be inconsistent. This is normal since <i>condor_startd</i> and <i>condor_schedd</i> daemons update the HTCondor manager at different rates, and since there is a delay as information propagates through the network and the system.</li> <li>Note that the <b>ActivityTime</b> in the <b>Idle</b> state is not the amount of time that the machine has been idle. See the section on <i>condor_startd</i> states in the Administrator's Manual for more information (/admin-manual/installation-startup-shutdown-reconfiguration).</li> <li>When using <i>condor_status</i> on a pool with SMP machines, you can either provide the host name, in which case you will get back information about all slots that are represented on that host, or you can list specific slots by name. See the examples below for details.</li> <li>If you specify host names, without domains, HTCondor will automatically try to resolve those host names into fully qualified host names for you. This also works when specifying specific nodes of an SMP machine. In this case, everything after the &quot;@&quot; sign is treated as a host name and that is what is resolved.</li> <li>You can use the <b>-direct</b> option in conjunction with almost any other set of options. However, at this time, not all daemons will respond to direct queries for its ad(s). The <i>condor_startd</i> will respond to requests for Startd ads. The <i>condor_schedd</i> will respond to requests for Schedd and Submitter ads. So the only options currently not supported with <b>-direct</b> are <b>-master</b> and <b>-collector</b>. Most other options use startd ads for their information, so they work seamlessly with <b>-direct</b>. The only other restriction on <b>-direct</b> is that you may only use 1 <b>-direct</b> option at a time. If you want to query information directly from multiple hosts, you must run <i>condor_status</i> multiple times.</li> <li>Unless you use the local host name with <b>-direct</b>, <i>condor_status</i> will still have to contact a collector to find the address where the specified daemon is listening. So, using a <b>-pool</b> option in conjunction with <b>-direct</b> just tells <i>condor_status</i> which collector to query to find the address of the daemon you want. The information actually displayed will still be retrieved directly from the daemon you specified as the argument to <b>-direct</b>. Do not use <b>-direct</b> to query the Collector ad, just use <b>-pool</b> and <b>-collector</b>.</li>
</ul><h2>EXAMPLES</h2>
<p>Example 1 To view information from all nodes of an SMP machine, use only the host name. For example, if you had a 4-CPU machine, named <b>vulture.cs.wisc.edu</b>, you might see</p> 
<pre>$ condor_status vulture
Name               OpSys      Arch   State     Activity LoadAv Mem   ActvtyTime
slot1@vulture.cs.w LINUX      INTEL  Claimed   Busy     1.050   512  0+01:47:42
slot2@vulture.cs.w LINUX      INTEL  Claimed   Busy     1.000   512  0+01:48:19
slot3@vulture.cs.w LINUX      INTEL  Unclaimed Idle     0.070   512  1+11:05:32
slot4@vulture.cs.w LINUX      INTEL  Unclaimed Idle     0.000   512  1+11:05:34
                     Total Owner Claimed Unclaimed Matched Preempting Backfill
         INTEL/LINUX     4     0       2         2       0          0        0
               Total     4     0       2         2       0          0        0
</pre>
<p>Example 2 To view information from a specific nodes of an SMP machine, specify the node directly. You do this by providing the name of the slot. This has the form <b>slot#@hostname</b>. For example:</p> 
<pre>$ condor_status slot3@vulture
Name               OpSys      Arch   State     Activity LoadAv Mem   ActvtyTime
slot3@vulture.cs.w LINUX      INTEL  Unclaimed Idle     0.070   512  1+11:10:32
                     Total Owner Claimed Unclaimed Matched Preempting Backfill
         INTEL/LINUX     1     0       0         1       0          0        0
               Total     1     0       0         1       0          0        0
</pre>
<p>Example 3 The <b>-compact</b> option gives a one line summary of each machine using information from the partitionable slot. If the normal output is this</p> 
<pre>$ condor_status vulture
Name               OpSys      Arch   State     Activity LoadAv Mem   ActvtyTime
slot1@vulture.cs.w LINUX      X86_64 Unclaimed Idle      0.000  679  1+03:18:58
slot1_1@vulture.cs LINUX      X86_64 Claimed   Busy      1.160 1152  0+03:21:02
slot1_2@vulture.cs LINUX      X86_64 Claimed   Busy      1.150 2560  0+10:20:50
slot1_3@vulture.cs LINUX      X86_64 Claimed   Busy      1.160 2816  0+01:32:08
slot1_4@vulture.cs LINUX      X86_64 Claimed   Busy      0.000 5081  0+00:00:00
                     Machines Owner Claimed Unclaimed Matched Preempting  Drain
        X86_64/LINUX        5     0       4         1       0          0      0
               Total        5     0       4         1       0          0      0
</pre>
<p>For the same machine in the same state the <b>-compact</b> option will show this</p> 
<pre>$ condor_status -compact vulture
Machine            Platform    Slots Cpus Gpus  TotalGb FreCpu  FreeGb  CpuLoad ST Jobs/Min MaxSlotGb
vulture.cs.wisc.ed x64/CentOS7     4    8    2       12      0     .66      .98 Cb      .25      4.96
                     Machines Owner Claimed Unclaimed Matched Preempting  Drain
        X86_64/CentOS7      4     0       4         1       0          0      0
               Total        4     0       4         1       0          0      0
</pre>
<p>The <b>Slots</b> column shows that 4 slots have been carved out of the partitionable slot, leaving 0 cpus and .66 Gigabytes of memory free. Static slots will not be counted in the <b>Slots</b> column.</p>
<p>The <b>ST</b> column shows the consensus state of the dynamic slots using a two character code. The first character is the State, the second is the activity. If there is not a consensus for either the state or activity, then # will be shown. The example shows Cb for Claimed/Busy since all of the dynamic slots are in that state. If one of the dynamic slots were Idle, then C# would be shown.</p>
<p>The <b>Jobs/Min</b> shows the recent job start rate for the machine. A large number here is normal for a machine that just came online, but if this number stays above 1 for more than a minute, that can be an indication of a machine is acting as a black hole for jobs, starting them quickly and then failing them just as quickly.</p>
<p>The <b>MaxSlotGb</b> column shows the memory allocated to the largest slot in Gigabytes, If the memory allocated for the largest slot cannot be determined, * will be displayed. Static slots are not counted in the <b>MaxSlotGb</b> column.</p>
<p>Constraint option examples</p>
<p>The Unix command to use the constraint option to see all machines with the OpSys &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#OpSys&quot;&gt; of <b>&quot;LINUX&quot;</b>:</p> 
<pre>$ condor_status -constraint OpSys==\&quot;LINUX\&quot;
</pre>
<p>Note that quotation marks must be escaped with the backslash characters for most shells.</p>
<p>The Windows command to do the same thing:</p> 
<pre>&gt; condor_status -constraint &quot; OpSys==&quot;&quot;LINUX&quot;&quot; &quot;
</pre>
<p>Note that quotation marks are used to delimit the single argument which is the expression, and the quotation marks that identify the string must be escaped by using a set of two double quote marks without any intervening spaces.</p>
<p>To see all machines that are currently in the Idle state, the Unix command is</p> 
<pre>$ condor_status -constraint State==\&quot;Idle\&quot;
</pre>
<p>To see all machines that are bench marked to have a MIPS rating of more than 750, the Unix command is</p> 
<pre>$ condor_status -constraint 'Mips&gt;750'
</pre>
<p>-cod option example</p>
<p>The <b>-cod</b> option displays the status of COD claims within a given HTCondor pool.</p> 
<pre>$ condor_status -cod
Name        ID   ClaimState TimeInState RemoteUser JobId Keyword
astro.cs.wi COD1 Idle        0+00:00:04 wright
chopin.cs.w COD1 Running     0+00:02:05 wright     3.0   fractgen
chopin.cs.w COD2 Suspended   0+00:10:21 wright     4.0   fractgen
               Total  Idle  Running  Suspended  Vacating  Killing
 INTEL/LINUX       3     1        1          1         0        0
       Total       3     1        1          1         0        0
</pre>
<p>-format option example To display the name and memory attributes of each job ClassAd in a format that is easily parsable by other tools:</p> 
<pre>$ condor_status -format &quot;%s &quot; Name -format &quot;%d\n&quot; Memory
</pre>
<p>To do the same with the <b>autoformat</b> option, run</p> 
<pre>$ condor_status -autoformat Name Memory
</pre>
<p>To see current disk usage of all slots enforcing disk limits run</p> 
<pre>$ condor_status -lvm
NAME                       PROVISION ALLOCATED   USAGE
slot1_1@ep1.chtc.wisc.edu  thick        2.0 MB   1.81%
slot1_2@ep1.chtc.wisc.edu  thick       10.0 GB  74.54%
slot1_8@ep2.chtc.wisc.edu  thin       600.0 MB  18.84%
</pre>
<p>To see which <i>condor_startd</i>s are enforcing disk limits run</p> 
<pre>$ condor_status -lvm -startd
HOST              DEVICE              PROVISION     DISK  LOOPBACK
ep1.chtc.wisc.edu htc_vg              thick      100.0 GB    false
ep2.chtc.wisc.edu htc_vg/htc_thinpool thin       100.0 GB    false
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_status</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
