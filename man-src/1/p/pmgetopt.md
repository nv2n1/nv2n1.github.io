---

title: "pmgetopt(1)"
name: "pmgetopt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmgetopt/"
description: "pmgetopt – Performance Co-Pilot shell script option parser"
---

<p><b>pmgetopt</b> - Performance Co-Pilot shell script option parser</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmgetopt [-u?] [-c file] [-D debug] [-p name] [--] [parameters]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmgetopt</b> is used to perform command line option parsing for shell scripts used in the Performance Co-Pilot (PCP toolkit). It is also used to generate usage messages for those scripts.</p>
<p>The parameters given to <b>pmgetopt</b> take two forms: initially, options specific to <b>pmgetopt</b> itself are passed in, and terminated using the -- mechanism. Thereafter, all of the parameters passed into the shell script should be passed (usually this is simply the &quot;$@&quot; variable).</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c</b>=<i>file</i>, <b>--config</b>=<i>file</i></dt> 
<dd>A configuration <i>file</i> in the format described below is passed to <b>pmconfig</b> using this option. If this option is omitted, then <b>pmconfig</b> will read its configuration from the standard input stream.</dd> 
<dt><b>-p</b>=<i>name</i>, <b>--progname</b>=<i>name</i></dt> 
<dd>When parsing the calling shell scripts parameters, error and usage messages will contain the given program <i>name</i> rather than referring to <b>pmgetopt</b> itself as the source of the error.</dd> 
<dt><b>-u</b>, <b>--usage</b></dt> 
<dd>A usage message appropriate for the calling shell script to present as its own can be generated using the option.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display the usage message for <b>pmgetopt</b> itself and exit.</dd>
</dl>
<p><b>pmgetopt</b> parses the given parameters, and produces output in a format suitable for sourcing in the calling shell script. When both short and long forms of an argument are allowed by the specification, <b>pmgetopt</b> will always indicate the short form for simpler shell processing. If arguments are presented that do not match the configuration, a request for a usage message (-?) will be generated for the calling script to respond to. Any non-option parameters will be echoed back to the calling script preceded by the double-hyphen delimiter. Thus a script should stop handling options when this delimiter is detected, and begin the handling of any non-option arguments.</p>
<p>Unlike with the shell built-in <i>getopt</i> command, variables like $OPTARG are not set and the calling script will typically employ use of the shell built-in <i>eval</i>, <i>set</i> and positional <i>shift</i> commands to ensure option processing occurs correctly.</p> <h2>CONFIGURATION</h2>
<p>The configuration format used by <b>pmgetopt</b> is intended to closely reflect the usage message which would be generated in the presence of invalid arguments (or the <b>-?</b>, <b>--help</b> option).</p>
<p>There are primarily two types of configuration line - commands and options. Commands allow metadata to be passed into the option processing process, and options are the allowable command line options that the shell script will accept. Command lines are preceded by the hash character, whereas option lines will always begin with a hyphen (either single or double). Any other line in the configuration, which may include usage headers or descriptive text, has no impact on the option parsing and will be copied unmodified into the usage message.</p>
<p>The set of commands is: <i>getopt</i> (provide short-argument option specification manually, if not present this will be generated from the options presented), <i>usage</i> (provide short one-line summary used at the head of the usage message, which will be prefixed by the <i>progname</i> before reporting), and <i>end</i> which informs <b>pmgetopt</b> to stop processing further commands and options - any subsequent text encountered will be simply appended to the usage message.</p>
<p>A short-hand notation exists for each of the standard PCP options, as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). If any of these options (e.g <b>--host</b>) appears as a single word on any line, it will be transformed into the appropriate option for the shell script, including all metadata about that option (whether it accepts an argument, both short and long option forms, and so on).</p>
<p>Use of the equals symbol (&quot;=&quot;) indicates the presence of a required argument to any option, for both short and long forms. Any non-standard option must be accompanied by a non-empty description of that argument.</p> <h2>EXAMPLES</h2>
<p>As an example, the following is a valid configuration: <br/>
</p>

<pre># Usage: [options] node...
Options:
    --archive
    -d, --delay            pause between updates for archive replay
    --host
    --interval
    -i=INST, --insts=INST  comma-separated metrics instance list
    -r                     output raw counters (no rate conversion)
    --width=N              set the width of each column of output
    --timezone
    --help</pre>

<p>This configuration will produce the following usage message, when run as shown. <br/>
</p>

<pre>$ pmgetopt --usage --progname=clusterstat -- &quot;$@&quot;
Usage: clusterstat [options] node...
Options:
  -a FILE, --archive=FILE
                        metrics source is a PCP archive
  -d, --delay           pause between updates for archive replay
  -h HOST, --host=HOST  metrics source is PMCD on host
  -t DELTA, --interval=DELTA
                        sampling interval
  -i INST, --insts=INST comma-separated metrics instance list
  -r                    output raw counters (no rate conversion)
  --width=N             set the width of each column of output
  -Z TZ, --timezone=TZ  set reporting timezone
  -?, --help            show this usage message and exit</pre>

<p>Several examples of <b>pmgetopt</b> use form part of the PCP toolkit, in particular the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogmv/">pmlogmv</a></b>(1) scripts provide good reference examples.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-pmlogmv/">pmlogmv</a></b>(1), <b>pmgetopt_r</b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
