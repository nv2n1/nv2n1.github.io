---
title: "zonemaster-cli(1)"
name: "zonemaster-cli"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zonemaster-cli/"
description: "zonemaster-cli – run Zonemaster tests from the command line"
---

<p>zonemaster-cli – run Zonemaster tests from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>    zonemaster-cli [--help | --version | --list-tests]
    zonemaster-cli [OPTIONS] --dump-profile
    zonemaster-cli [OPTIONS] DOMAINNAME</code></pre><h2>DESCRIPTION</h2>
<p>zonemaster-cli is a command-line interface to the Zonemaster test engine. It takes instructions the user provides as command line arguments, transforms them into suitable API calls to the engine, runs the test suite and prints the resulting messages. By default, the messages will be translated by the engine's translation module, with the corresponding timestamp and logging level when printed. See the available options below.</p> <h2>OPTIONS</h2> <h3>Special Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print brief usage information and exit. (run `man zonemaster-cli` for the full manual page)</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. <p>The printed version numbers are the versions of this program as well as the ones from the underlying Zonemaster test engine.</p> </dd> 
<dt><b>--list-tests</b></dt> 
<dd>Print all test cases listed in the test modules, then exit.</dd> 
<dt><b>--dump-profile</b></dt> 
<dd>Print the effective profile used in JSON format, then exit.</dd>
</dl> <h3>Testing Options</h3>
<dl> 
<dt><b>--test</b>=EXPR</dt> 
<dd>Specify which test cases to run by setting the &quot;test_cases&quot; property in the profile. The EXPR is a flexible expression consisting of terms (individual test cases, test modules, or all) and operators (&quot;+&quot; to add, &quot;-&quot; to remove). For details, see &quot;man zonemaster-cli&quot;. <p>An EXPR starting with a term (e.g., &quot;all&quot;, &quot;nameserver01&quot;) <i>replaces</i> the current selection. An EXPR starting with an operator (&quot;+&quot; or &quot;-&quot;) <i>modifies</i> the current selection. An empty EXPR (&quot;--test=&quot;) does not modify the selection (i.e., it is a no-op).</p> <p>Multiple &quot;--test&quot; options may be specified; they are applied in the order they are given. When used together with the &quot;--profile&quot;, the profile option is applied first.</p> <p>Use &quot;--list-tests&quot; to list all test cases and test modules in the default profile.</p> <p>Examples:</p> </dd>
</dl> <dl> 
<dt>--test=<b>all</b></dt> 
<dd>selects all test cases in the default profile, i.e. overrides any custom profile.</dd> 
<dt>--test=<b>nameserver</b></dt> 
<dd>selects all test cases in the Nameserver test module in the default profile.</dd> 
<dt>--test=<b>nameserver01</b></dt> 
<dd>selects only the Nameserver01 test case.</dd> 
<dt>--test=<b>dnssec-dnssec05</b></dt> 
<dd>selects all DNSSEC test cases except DNSSEC05.</dd> 
<dt>--test=<b>all-nameserver+nameserver03</b></dt> 
<dd>selects all test cases, excludes the Nameserver test cases, and adds back Nameserver03.</dd> 
<dt>--test=<b>-dnssec</b></dt> 
<dd>removes all DNSSEC test cases from the selection.</dd> 
<dt>--test=<b>+syntax01+syntax02</b></dt> 
<dd>adds the Syntax01 and Syntax02 test cases to the selection.</dd> 
<dt>--test=</dt> 
<dd>empty value is valid, but does not change the selection of test cases Specifying &quot;--test=&quot; without an argument is a no-op. Having this possibility may come in handy when invoking zonemaster-cli from scripts.</dd>
</dl> 
<dl> 
<dt><b>--level</b>=LEVEL</dt> 
<dd>Specify the minimum level of a message to be printed. (default: NOTICE) <p>Messages with this level (or higher) will be printed. The levels are, from highest to lowest: CRITICAL, ERROR, WARNING, NOTICE, INFO, DEBUG, DEBUG2 and DEBUG3. The lowest three levels (DEBUG) add a significant amount of messages to be shown. They reveal some of the internal workings of the test engine, and are probably not useful for most users.</p> </dd> 
<dt><b>--stop-level</b>=LEVEL</dt> 
<dd>Specify the minimum severity level after which the testing suite is terminated. (default: the empty string) <p>When set to the empty string, testing is allowed to complete normally no matter what messages are emitted.</p> <p>The levels are, from highest to lowest: CRITICAL, ERROR, WARNING, NOTICE, INFO, DEBUG, DEBUG2 and DEBUG3.</p> </dd> 
<dt><b>--[no-]progress</b></dt> 
<dd>Print an activity indicator (&quot;spinner&quot;). (default: enabled if the process' standard output is a TTY) <p>Useful to know that something is happening during a run.</p> </dd> 
<dt><b>--[no-]ipv4</b>, <b>--[no-]ipv6</b></dt> 
<dd>Enable or disable queries over IPv4 or IPv6. (default: both enabled)</dd> 
<dt><b>--sourceaddr4</b>=IPADDR, <b>--sourceaddr6</b>=IPADDR</dt> 
<dd>Set IPv4 or IPv6 source address for DNS queries. <p>Setting an address not correctly configured on a local network interface fails silently.</p> </dd> 
<dt><b>--profile</b>=FILE</dt> 
<dd>Override the Zonemaster Engine default profile data with values from the given profile JSON file.</dd>
</dl> <h3>Formatting Options</h3>
<dl> 
<dt><b>--[no-]json</b></dt> 
<dd>Print results as JSON instead of human language. (default: disabled)</dd> 
<dt><b>--[no-]json-stream</b></dt> 
<dd>Stream the results as JSON. (default: disabled) <p>Useful to follow the progress in a machine-readable way.</p> </dd> 
<dt><b>--[no-]raw</b></dt> 
<dd>Print messages as raw dumps (message identifiers) instead of translating them to human language.</dd> 
<dt><b>--locale</b>=LOCALE</dt> 
<dd>Specify which locale to be used by the translation system. (default: system locale or English) <p>If not given, the translation system itself will look at environment variables to try and guess. If the requested translation does not exist, it will fall back to the local locale, and if that does not exist either, to English.</p> </dd> 
<dt><b>--[no-]time</b></dt> 
<dd>Print the timestamp for each message. (default: enabled)</dd> 
<dt><b>--[no-]show-level</b></dt> 
<dd>Print the severity level for each message. (default: enabled)</dd> 
<dt><b>--[no-]show-module</b></dt> 
<dd>Print the name of the module which produced the message. (default: disabled)</dd> 
<dt><b>--[no-]show-testcase</b></dt> 
<dd>Print the name of the test case (test case identifier) which produced the message. (default: disabled)</dd>
</dl> <h3>Summary Options</h3>
<dl> 
<dt><b>--[no-]count</b></dt> 
<dd>Print a summary, at the end of a run, of the numbers of messages for each severity level that were logged during the run, as well as a count of each message tag. (default: disabled)</dd> 
<dt><b>--[no-]nstimes</b></dt> 
<dd>Print a summary, at the end of a run, of various metrics related to the times (in milliseconds) each name server took to answer, as well as a count of the number of sent queries per name server. (default: disabled)</dd> 
<dt><b>--[no-]elapsed</b></dt> 
<dd>Print elapsed time (in seconds) at end of a run. (default: disabled)</dd>
</dl> <h3>Undelegated Test Options</h3>
<dl> 
<dt><b>--ns</b>=DOMAINNAME, <b>--ns</b>=DOMAINNAME/IPADDR</dt> 
<dd>Provide information about a nameserver, for undelegated tests. <p>The argument must be either: (i) a domain name and an IP address, separated by a single slash character (/), or (ii) only a domain name, in which case a A and AAAA records lookup for that name is done in the live global DNS tree (unless overridden by --hints) and from which the results of that lookup will be used.</p> <p>This switch can be given multiple times. As long as any of these switches are present, their aggregated content will be used as the entirety of the parent-side delegation information.</p> </dd> 
<dt><b>--ds</b>=KEYTAG,ALGORITHM,TYPE,DIGEST</dt> 
<dd>Provide a DS record for undelegated testing (that is, a test where the delegating nameserver information is given via --ns switches). <p>The four pieces of data (keytag, algorithm, type, digest) should be in the same format they would have in a zone file.</p> </dd> 
<dt><b>--hints</b>=FILE</dt> 
<dd>Name of a root hints file to override the defaults.</dd>
</dl> <h3>Cache Options</h3>
<dl> 
<dt><b>--save</b>=FILE</dt> 
<dd>Write the contents of the accumulated DNS packet cache to a file with the given name after the testing suite has finished running.</dd> 
<dt><b>--restore</b>=FILE</dt> 
<dd>Prime the DNS packet cache with the contents from the file with the given name before starting the testing suite. <p>The format of the file should be from one produced by the --save switch.</p> </dd>
</dl> <h3>Deprecated Options</h3>
<dl> 
<dt><b>--encoding</b>=ENCODING</dt> 
<dd>Deprecated: Simply remove it from your usage. It is ignored.</dd> 
<dt><b>--[no-]json-translate</b></dt> 
<dd>Deprecated since v2023.1, use --no-raw instead. <p>For streaming JSON output, include the translated message of the tag.</p> </dd>
</dl> <h3>Option Aliases</h3>
<p>These options are provided for compatibility with older scripts. The first two are aliases for &quot;--help&quot;. The rest are aliases for their namesakes spelled with dash &quot;-&quot; instead of underscore &quot;_&quot;.</p>
<dl> 
<dt><b>-?</b></dt> 
 
<dt><b>--usage</b></dt> 
 
<dt><b>--dump_profile</b></dt> 
 
<dt><b>--[no-]json_stream</b></dt> 
 
<dt><b>--[no-]json_translate</b></dt> 
 
<dt><b>--list_tests</b></dt> 
 
<dt><b>--[no-]show_level</b></dt> 
 
<dt><b>--[no-]show_module</b></dt> 
 
<dt><b>--[no-]show_testcase</b></dt> 
 
<dt><b>--stop_level</b>=LEVEL</dt> 

</dl> <h2>EXAMPLES</h2>
<pre>    zonemaster-cli zonemaster.net
    zonemaster-cli --test=delegation --level=info --no-time zonemaster.net
    zonemaster-cli --test=delegation01 --level=debug zonemaster.net
    zonemaster-cli --list-tests
</pre> <h2>PROFILES</h2>
<p>The testing and result analysis performed by Zonemaster Engine is always guided by a profile. Zonemaster Engine has a default profile with sensible defaults. Zonemaster CLI allows users to override the default profile data with values from a profile JSON file with the &quot;--profile&quot; option. For details on profiles and how they are represented in files, see Zonemaster::Engine::Profile.</p> <h2>CONFIGURATION</h2>
<p>If there is a readable file <i>/etc/zonemaster/cli.args</i> (Linux style), each line in that file will be prepended as an argument on the command line. If no <i>/etc/zonemaster/cli.args</i> is found (or is not readable) but <i>/usr/local/etc/zonemaster/cli.args</i> (FreeBSD style) is found and readable then that file will be used instead. Only one global file is loaded.</p>
<p>If there is a readable file <i>.zonemaster/cli.args</i> in the user's home directory, it will be used in the same way even when a global file has been loaded. Any argument in user's <i>cli.args</i> will override the same argument in the global config file.</p>
<p>For example, if one would like to by default run with the log level set to DEBUG and with translation to human-readable messages turned off, one could put this in the config file:</p>

<pre>   --raw
   --level=DEBUG
</pre>
<p>Only one argument per line. If the argument has a value there must be a &quot;=&quot; between argument and value. A line starting with &quot;#&quot; is a comment. Comments cannot be added on lines with arguments.</p>
<p>Any arguments actually given on the command line will override what is in any of the loaded config files.</p> <h2>SEE ALSO</h2>
<p>More complete documentation on Zonemaster and its tests can be found on &lt;https://doc.zonemaster.net&gt;.</p> <h2>AUTHOR</h2>
<p>Calle Dybedahl &lt;calle@init.se&gt; and others from the Zonemaster project</p>
