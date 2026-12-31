---

title: "pmlogconf(1)"
name: "pmlogconf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogconf/"
description: "pmlogconf – create/edit a pmlogger configuration file"
---

<p><b>pmlogconf</b> - create/edit a pmlogger configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogconf [-cqrvV?] [-d groupsdir] [-D debug] [-g grouptag] [-h host] [-s groupfile] configfile</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogconf</b> may be used to create and modify a generic configuration file for the PCP archiver, <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p>If <i>configfile</i> does not exist, <b>pmlogconf</b> will create a generic configuration file with a default set of enabled metrics and logging intervals.</p>
<p>Once created, <i>configfile</i> may be used with the <b>-c</b> option to <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) to select performance metrics and specify logging intervals for a PCP archive.</p>
<p>If <i>configfile</i> does exist, <b>pmlogconf</b> will prompt for input from the user to enable or disable groups of related performance metrics and to control the logging interval for each enabled group.</p>
<p>Group selection requires a simple <b>y</b> (yes) or <b>n</b> (no) response to the prompt <b>Log this group?</b>.</p>
<p>Other responses at this point may be used to select additional control functions as follows:</p>
<dl> 
<dt><b>m</b></dt> 
<dd>Report the names of the metrics in the current group.</dd> 
<dt><b>q</b></dt> 
<dd>Finish with group selection (quit) and make no further changes to this group or any subsequent group.</dd> 
<dt><b>/</b><i>pattern</i><b></b></dt> 
<dd>Make no change to this group but search for a group containing <i>pattern</i> in the description of the group or the names of the associated metrics.</dd>
</dl>
<p>A logging interval is specified by responding to the <b>Logging interval?</b> prompt with the keywords <b>once</b> or <b>default</b> or a valid <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) interval specification of the form ``<b>every</b> <i>N timeunits</i>'' or simply ``<i>N timeunits ''</i> (the <b>every</b> is optional) where <i>N</i> is an unsigned integer and <i>timeunits</i> is one of the keywords <b>msec</b>, <b>millisecond</b>, <b>sec</b>, <b>second</b>, <b>min</b>, <b>minute</b>, <b>hour</b> or the plural form of one of the keywords.</p>
<p>When run from automated logging setup processes, the <b>-c</b> option is used to indicate that <i>pmlogconf</i> is in auto-create mode and no interactive dialog takes place. The output <i>configfile</i> has an additional comment message and timestamp indicating this fact, so that it can be identified and subsequently updated using <b>-c</b> again. This option is not appropriate for interactive use of the tool.</p>
<p>The <b>-q</b> option suppresses the logging interval dialog and preserves the current interval from <i>configfile</i>.</p>
<p>More verbose output may be enabled with the <b>-v</b> option.</p> <h2>SETUP GROUP FILES</h2>
<p>When an initial <i>configfile</i> is created, the default specifications come from a set of group files below the <i>groupsdir</i> specified with the <b>-d</b> option (the default <i>groupsdir</i> is <b>$PCP_VAR_DIR/config/pmlogconf</b> which is most commonly correct, so the <b>-d</b> option is rarely used in practice).</p>
<p>The directory structure below <i>groupsdir</i> is arbitrary as all regular files will be found by recursive descent and considered, so add-on products and PMDA developers can easily extend the available defaults to <b>pmlogconf</b> by adding new directories and/or group files below <i>groupsdir</i>.</p>
<p>These group files are processed in the following ways:</p>
<ul> <li>When a new <i>configfile</i> is created, all group files are processed.</li> <li>Whenever <b>pmlogconf</b> is run with an existing <i>configfile</i>, <i>groupsdir</i> is traversed to see if any new groups have been defined and should be considered for inclusion in <i>configfile</i>.</li> <li>When <b>pmlogconf</b> processes a group in <i>configfile</i> that is enabled, the list of metrics associated with the group is taken from the group file (and replaces any previous list of metrics associated with this group in <i>configfile</i>).</li> <li>When either the <b>-r</b> (reprobe) or the <b>-c</b> (auto-create) command line option is specified, every group (not just newly discovered ones) is reprocessed to see if it should be considered for inclusion in <i>configfile</i>.</li> <li>If a group is found in <i>configfile</i> but the corresponding group does not exist below <i>groupsdir</i> (as would be the case when a group is made obsolete by a PCP upgrade) then the handling of the group depends on the mode in which <i>pmlogconf</i> is being run. With <b>-c</b> the corresponding group is culled from <i>configfile</i>, otherwise the corresponding group is unchanged in <i>configfile</i>. In either case a warning is issued.</li>
</ul>
<p>Each group file is structured as follows:</p>
<ul> <li>The first line must contain <b>#pmlogconf-setup 2.0</b></li> <li>Other lines beginning with <b>#</b> are treated as comments.</li> <li>Blank lines are ignored.</li> <li>One or more lines starting with the keyword <b>ident</b> are used to provide the human-readable description of the group.</li> <li>Non-blank lines beginning with white space define metrics to be associated with this group, one per line. Each metric specification follows the rules for a <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration, namely either the name of a non-leaf node in the PMNS (implying all descendent names in the PMNS), or the name of a leaf node in the PMNS optionally followed by one or more instance names enclosed by ``['' and ``]''.</li> <li>A control line starting with one of the keywords <b>probe</b> or <b>force</b> must be present.</li> <li>An optional logging interval control line begins with the keyword <b>delta</b> followed by one of the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) interval specification described above.</li> <li>An optional derived metric control lines begin with the keyword <b>define</b> and have the format:</li>
</ul>
<p><br/>
<b>define</b> <i>name</i> <i>expr</i>
<br/>
where <i>name</i> is the name of a derived metric and <i>expr</i> is a derived metric expression. Refer to <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) for the syntactic and semantic descriptions of <i>name</i> and <i>expr.</i> Once defined, <i>name</i> may be used as the <i>metric</i> in a subsequent <b>probe</b> control line, allowing the expression of more complex guards for conditional inclusion of metrics in <i>configfile</i>.</p><p>Note that <i>name</i> needs to be unique across <b>all</b> group files and not collide with an existing name in the PMNS. So some suitable naming convention may need to be adopted when the group files are created.</p> <dl> 
<dt>•</dt> 
<dd><b>probe</b> control lines have the format:</dd>
</dl>
<p><br/>
<b>probe</b> <i>metric</i> [<i>condition</i> [<i>state_rule</i>] ]
<br/>
where <i>metric</i> is the name of a PCP metric (must be a leaf node in the PMNS, no instance specification is allowed, and it must not be a derived metric, other than one mentioned in a previous <b>define</b> control line) and the optional <i>condition</i> is the keyword <b>exists</b> (true if <i>metric</i> exists, i.e. is defined in the PMNS) or the keyword <b>values</b> (true if <i>metric</i> exists in the PMNS and has one or more current values) or an expression of the form
<br/>
<i>op</i> <i>val</i> where <i>op</i> is one of the <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) operators (<b>==</b>, <b>!=</b>, <b>&gt;</b>, <b>&gt;=</b>, <b>&lt;</b>, <b>&lt;=</b>, <b>~</b> (regular expression match) or <b>!~</b> (negated regular expression match)) and <i>val</i> is a value (arbitrary sequence of characters, excluding a space) and the <i>condition</i> is true if there is some instance of <i>metric</i> that makes the expression true.</p><p>If the <i>condition</i> is missing, the default is <b>exists</b>.</p>
<p>When an explicit <i>condition</i> is provided, there may also be an optional <i>state_rule</i> of the form <br/> <b>?</b> <i>true_state</i> <b>:</b> <i>false_state</i> where <i>true_state</i> (applies if <i>condition</i> is true) and <i>false_state</i> (applies if <i>condition</i> is false) are both taken from the keywords <b>include</b> (include and enable the group and the associated metrics in <i>configfile</i>), <b>available</b> (include and disable the group in <i>configfile</i> - a user action of <b>y</b>, as described above when <i>configfile</i> already exists, is needed to enable the group and add the associated metrics into <i>configfile</i>) or <b>exclude</b> (the group is not considered for inclusion in <i>configfile</i>).</p>
<p>The default <i>state_rule</i> is <br/> <b>? available : exclude</b></p> <dl> 
<dt>•</dt> 
<dd><b>force</b> control lines begin with the keyword <b>force</b> followed by one of the states defined above, so one of the actions <b>include</b>, <b>exclude</b> or <b>available</b> is applied unconditionally to the group.</dd>
</dl>
<p>Probing is only done when a new group is being added to <i>configfile</i> or when the <b>-r</b> command line option is specified. The evaluation of the probing conditions is done by contacting <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>hostname</i> (defaults to local:).</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Enable non-interactive, auto-create mode.</dd> 
<dt><b>-d</b> <i>groupsdir</i>, <b>--groups</b>=<i>groupsdir</i></dt> 
<dd>Specify the path to the <i>groupsdir</i> directory.</dd> 
<dt><b>-g</b> <i>grouptag</i>, <b>--group</b>=<i>grouptag</i></dt> 
<dd>Query logging state for the specific logging group named <i>grouptag</i>.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Performance metrics source is <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than on the default localhost.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode, suppress logging interval dialog.</dd> 
<dt><b>-r</b>, <b>--reprobe</b></dt> 
<dd>Reconsider every group for inclusion in the <i>configfile</i>.</dd> 
<dt><b>-s</b> <i>groupfile</i>, <b>--setup</b>=<i>groupfile</i></dt> 
<dd>Report the default logging state for the one logging group in <i>groupfile</i>. This is equivalent output to that produced by the retired <b>pmlogconf-setup</b> shell script from earlier versions of PCP.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following group file demonstrates most of the supported syntactic elements.</p>

<pre>#pmlogconf-setup 2.0
ident   Example group file
ident   ... more description
delta   1 minute
probe   sample.secret.foo.one values ? include : exclude
        sample.secret.foo.one
        sample.secret.foo.bar   # non-leaf in the PMNS
        sample.colour [ red green ]</pre>
<p>In the following example (backslashes have been added for readability, the <b>define</b> clause is all on one line), the mumble metrics will be included in <i>configfile</i> if either the mumble.foo metric is known and has at least one instance (and value) or the mumble.bar metric is known and has at least one instance (and value):</p>

<pre>#pmlogconf-setup 2.0
ident   Derived metric example with alternation
define  mumble.check = \
            (defined(mumble.foo) ? count(mumble.foo) : 0) + \
            (defined(mumble.bar) ? count(mumble.bar) : 0)
probe   mumble.check &gt; 0 ? include : exclude
        mumble</pre>
<p>The following example uses a derived metric to access one particular metric instance in a <b>probe</b> control line.</p>

<pre>#pmlogconf-setup 2.0
ident   Derived metric example using a single metric instance
define  fumble_log = fumble.control[verbose_log]
probe   fumble_log &gt; 0 ? include : exclude
        fumble.detailed</pre> <h2>MIGRATION</h2>
<p>The current version of <b>pmlogconf</b> (2.0) supports a slightly different format for <i>configfile</i> compared to earlier versions. If an old version <i>configfile</i> is presented to <b>pmlogconf</b> it will be converted to the new format.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p><b>pmlogconf</b> overrides any <b>$PCP_DERIVED_CONFIG</b> environment variable to an empty string, for performance reasons and to prevent the inclusion of derived metrics in <i>configfile .</i></p>
<p><b>pmlogconf</b> honours the <b>$PMCD_WAIT_TIMEOUT</b> environment variable when probing and creating new <b>pmlogger</b> configuration files. It uses a default timeout value of 10 seconds for this, in the absence of an environment setting.</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmlogconf</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>group file operations</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>metric probe operations</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>verbose dumping of internal group data structures</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
