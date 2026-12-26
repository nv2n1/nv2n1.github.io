---

title: "varnish-cli(7)"
name: "varnish-cli"
section: "7"
letter: "v"
url: "/docs/linux/man/7-varnish-cli/"
description: "varnish-cli – Varnish Command Line Interface"
---

<p>varnish-cli - Varnish Command Line Interface</p> <h2>DESCRIPTION</h2>
<p>Varnish has a command line interface (CLI) which can control and change most of the operational parameters and the configuration of Varnish, without interrupting the running service.</p>
<p>The CLI can be used for the following tasks:</p> <dl> 
<dt><b>configuration</b></dt> 
<dd>You can upload, change and delete VCL files from the CLI.</dd> 
<dt><b>parameters</b></dt> 
<dd>You can inspect and change the various parameters Varnish has available through the CLI. The individual parameters are documented in the <a href="/docs/linux/man/1-varnishd/">varnishd</a>(1) man page.</dd> 
<dt><b>bans</b></dt> 
<dd>Bans are filters that are applied to keep Varnish from serving stale content. When you issue a ban Varnish will not serve any <i>banned</i> object from cache, but rather re-fetch it from its backend servers.</dd> 
<dt><b>process management</b></dt> 
<dd>You can stop and start the cache (child) process though the CLI. You can also retrieve the latest stack trace if the child process has crashed.</dd>
</dl><p>If you invoke <a href="/docs/linux/man/1-varnishd/">varnishd</a>(1) with -T, -M or -d the CLI will be available. In debug mode (-d) the CLI will be in the foreground, with -T you can connect to it with varnishadm or telnet and with -M varnishd will connect back to a listening service <i>pushing</i> the CLI to that service. Please see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> for details.</p> <h3>Syntax</h3>
<p>The Varnish CLI is similar to another command line interface, the Bourne Shell. Commands are usually terminated with a newline, and they may take arguments. The command and its arguments are <i>tokenized</i> before parsing, and as such arguments containing spaces must be enclosed in double quotes.</p>
<p>It means that command parsing of</p> 
<pre>help banner
</pre>
<p>is equivalent to</p> 
<pre>&quot;help&quot; banner
</pre>
<p>because the double quotes only indicate the boundaries of the <b>help</b> token.</p>
<p>Within double quotes you can escape characters with \ (backslash). The \n, \r, and \t get translated to newlines, carriage returns, an tabs. Double quotes and backslashes themselves can be escaped with \&quot; and \\ respectively.</p>
<p>To enter characters in octals use the \nnn syntax. Hexadecimals can be entered with the \xnn syntax.</p>
<p>Commands may not end with a newline when a shell-style <i>here document</i> (here-document or heredoc) is used. The format of a here document is:</p> 
<pre>&lt;&lt; word
     here document
word
</pre>
<p><i>word</i> can be any continuous string chosen to make sure it doesn't appear naturally in the following <i>here document</i>. Traditionally EOF or END is used.</p> <h3>Quoting pitfalls</h3>
<p>Integrating with the Varnish CLI can be sometimes surprising when quoting is involved. For instance in Bourne Shell the delimiter used with here documents may or may not be separated by spaces from the <b>&lt;&lt;</b> token:</p> 
<pre>cat &lt;&lt;EOF
hello
world
EOF
hello
world
</pre>
<p>With the Varnish CLI, the <b>&lt;&lt;</b> and <b>EOF</b> tokens must be separated by at least one blank:</p> 
<pre>vcl.inline boot &lt;&lt;EOF
106 258
Message from VCC-compiler:
VCL version declaration missing
Update your VCL to Version 4 syntax, and add
        vcl 4.0;
on the first line of the VCL files.
('&lt;vcl.inline&gt;' Line 1 Pos 1)
&lt;&lt;EOF
##---
Running VCC-compiler failed, exited with 2
VCL compilation failed
</pre>
<p>With the missing space, the here document can be added and the actual VCL can be loaded:</p> 
<pre>vcl.inline test &lt;&lt; EOF
vcl 4.0;
backend be {
        .host = &quot;localhost&quot;;
}
EOF
200 14
VCL compiled.
</pre>
<p>A big difference with a shell here document is the handling of the <b>&lt;&lt;</b> token. Just like command names can be quoted, the here document token keeps its meaning, even quoted:</p> 
<pre>vcl.inline test &quot;&lt;&lt;&quot; EOF
vcl 4.0;
backend be {
        .host = &quot;localhost&quot;;
}
EOF
200 14
VCL compiled.
</pre>
<p>When using a front-end to the Varnish-CLI like <b>varnishadm</b>, one must take into account the double expansion happening. First in the shell launching the <b>varnishadm</b> command and then in the Varnish CLI itself. When a command's parameter require spaces, you need to ensure that the Varnish CLI will see the double quotes:</p> 
<pre>varnishadm param.set cc_command '&quot;my alternate cc command&quot;'
Change will take effect when VCL script is reloaded
</pre>
<p>Otherwise if you don't quote the quotes, you may get a seemingly unrelated error message:</p> 
<pre>varnishadm param.set cc_command &quot;my alternate cc command&quot;
Unknown request.
Type 'help' for more info.
Too many parameters
Command failed with error code 105
</pre>
<p>If you are quoting with a here document, you must wrap it inside a shell multi-line argument:</p> 
<pre>varnishadm vcl.inline test '&lt;&lt; EOF
vcl 4.0;
backend be {
        .host = &quot;localhost&quot;;
}
EOF'
VCL compiled.
</pre>
<p>Another difference with a shell here document is that only one here document can be used on a single command line. For example, it is possible to do this in a shell script:</p> 
<pre>#!/bin/sh
cat &lt;&lt; EOF1 ; cat &lt;&lt; EOF2
hello
EOF1
world
EOF2
</pre>
<p>The expected output is:</p> 
<pre>hello
world
</pre>
<p>With the Varnish CLI, only the last parameter may use the here document form, which greatly restricts the number of commands that can effectively use them. Trying to use multiple here documents only takes the last one into account.</p>
<p>For example:</p> 
<pre>command argument &lt;&lt; EOF1 &lt;&lt; EOF2
heredoc1
EOF1
heredoc2
EOF2
</pre>
<p>This conceptually results in the following command line:</p> <ul> <li><b>&quot;command&quot;</b></li> <li><b>&quot;argument&quot;</b></li> <li><b>&quot;&lt;&lt;&quot;</b></li> <li><b>&quot;EOF1&quot;</b></li> <li><b>&quot;heredoc1\nEOF1\nheredoc2\n&quot;</b></li>
</ul><p>Other pitfalls include variable expansion of the shell invoking <b>varnishadm</b> but this is not directly related to the Varnish CLI. If you get the quoting right you should be fine even with complex commands.</p> <h3>JSON</h3>
<p>A number of commands with informational responses support a <b>-j</b> parameter for JSON output, as specified below. The top-level structure of the JSON response is an array with these first three elements:</p> <ul> <li>A version number for the JSON format (integer)</li> <li>An array of strings that comprise the CLI command just received</li> <li>The time at which the response was generated, as a Unix epoch time in seconds with millisecond precision (floating point)</li>
</ul><p>The remaining elements of the array form the data that are specific to the CLI command, and their structure and content depend on the command.</p>
<p>For example, the response to <b>status -j</b> just contains a string in the top-level array indicating the state of the child process (<b>&quot;running&quot;</b>, <b>&quot;stopped&quot;</b> and so forth):</p> 
<pre>[ 2, [&quot;status&quot;, &quot;-j&quot;], 1538031732.632, &quot;running&quot;
]
</pre>
<p>The JSON responses to other commands may have longer lists of elements, which may have simple data types or form structured objects.</p>
<p>JSON output is only returned if command execution was successful. The output for an error response is always the same as it would have been for the command without the <b>-j</b> parameter.</p> <h3>Commands</h3> <h3>auth &lt;response&gt;</h3> <p>Authenticate.</p><h3>backend.list [-j] [-p] [&lt;backend_pattern&gt;]</h3> <p>List backends.</p><p><b>-p</b> also shows probe status.</p>
<p><b>-j</b> specifies JSON output.</p>
<p>Unless <b>-j</b> is specified for JSON output, the output format is five columns of dynamic width, separated by white space with the fields:</p> <ul> <li>Backend name</li> <li>Admin: How health state is determined:</li>
</ul> <ul> <li><b>healthy</b>: Set <b>healthy</b> through <b>backend.set_health</b>.</li> <li><b>sick</b>: Set <b>sick</b> through <b>backend.set_health</b>.</li> <li><b>probe</b>: Health state determined by a probe or some other dynamic mechanism.</li> <li><b>deleted</b>: Backend has been deleted, but not yet cleaned up.</li>
</ul>
<p>Admin has precedence over Health</p>
<ul> <li>Probe <b>X/Y</b>: <i>X</i> out of <i>Y</i> checks have succeeded <p><i>X</i> and <i>Y</i> are backend specific and may represent probe checks, other backends or any other metric.</p> <p>If there is no probe or the director does not provide details on probe check results, <b>0/0</b> is output.</p> </li> <li>Health: Probe health state</li>
</ul> <ul> <li><b>healthy</b></li> <li><b>sick</b></li>
</ul>
<p>If there is no probe, <b>healthy</b> is output.</p>
<dl> 
<dt>•</dt> 
<dd>Last change: Timestamp when the health state last changed.</dd>
</dl>
<p>The health state reported here is generic. A backend's health may also depend on the context it is being used in (e.g. the object's hash), so the actual health state as visible from VCL (e.g. using <b>std.healthy()</b>) may differ.</p>
<p>For <b>-j</b>, the object members should be self explanatory, matching the fields described above. <b>probe_message</b> has the format <b>[X, Y, &quot;state&quot;]</b> as described above for Probe. JSON Probe details (<b>-j -p</b> arguments) are director specific.</p>
<h3>backend.set_health &lt;backend_pattern&gt; [auto|healthy|sick]</h3> <p>Set health status of backend(s) matching &lt;backend_pattern&gt;.</p>
<ul> <li>With <b>auto</b>, the health status is determined by a probe or some other dynamic mechanism, if any</li> <li><b>healthy</b> sets the backend as usable</li> <li><b>sick</b> sets the backend as unusable</li>
</ul>
<h3>ban &lt;field&gt; &lt;operator&gt; &lt;arg&gt; [&amp;&amp; &lt;field&gt; &lt;oper&gt; &lt;arg&gt; ...]</h3> <p>Mark obsolete all objects where all the conditions match.</p><p>See <i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)_ban</i> for details</p>
<h3>ban.list [-j]</h3> <p>List the active bans.</p><p>Unless <b>-j</b> is specified for JSON output, the output format is:</p> <ul> <li>Time the ban was issued.</li> <li>Objects referencing this ban.</li> <li><b>C</b> if ban is completed = no further testing against it.</li> <li>if <b>lurker</b> debugging is enabled:</li>
</ul> <ul> <li><b>R</b> for req.* tests</li> <li><b>O</b> for obj.* tests</li> <li>Pointer to ban object</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Ban specification</dd>
</dl>
<p>Durations of ban specifications get normalized, for example &quot;7d&quot; gets changed into &quot;1w&quot;.</p>
<h3>banner</h3> <p>Print welcome banner.</p><h3>help [-j|&lt;command&gt;]</h3> <p>Show command/protocol help.</p><p><b>-j</b> specifies JSON output.</p>
<h3>panic.clear [-z]</h3> <p>Clear the last panic, if any, -z will clear related varnishstat counter(s)</p><h3>panic.show [-j]</h3> <p>Return the last panic, if any.</p><p><b>-j</b> specifies JSON output -- the panic message is returned as an unstructured JSON string.</p>
<h3>param.reset [-j] &lt;param&gt;</h3> <p>Reset parameter to default value.</p><p>The JSON output is the same as <b>param.show -j &lt;param&gt;</b> and contains the updated value as it would be represented by a subsequent execution of <b>param.show</b>.</p>
<h3>param.set [-j] &lt;param&gt; &lt;value&gt;</h3> <p>Set parameter value.</p><p>The JSON output is the same as <b>param.show -j &lt;param&gt;</b> and contains the updated value as it would be represented by a subsequent execution of <b>param.show</b>.</p>
<p>This can be useful to later verify that a parameter value didn't change and to use the value from the JSON output to reset the parameter to the desired value.</p>
<h3>param.show [-l|-j] [&lt;param&gt;|changed]</h3> <p>Show parameters and their values.</p><p>The long form with <b>-l</b> shows additional information, including documentation and minimum, maximum and default values, if defined for the parameter. JSON output is specified with <b>-j</b>, in which the information for the long form is included; only one of <b>-l</b> or <b>-j</b> is permitted. If a parameter is specified with <b>&lt;param&gt;</b>, show only that parameter. If <b>changed</b> is specified, show only those parameters whose values differ from their defaults.</p>
<h3>pid [-j]</h3> <p>Show the pid of the master process, and the worker if it's running.</p><p><b>-j</b> specifies JSON output.</p>
<h3>ping [-j] [&lt;timestamp&gt;]</h3> <p>Keep connection alive.</p><p>The response is formatted as JSON if <b>-j</b> is specified.</p>
<h3>quit</h3> <p>Close connection.</p><h3>start</h3> <p>Start the Varnish cache process.</p><h3>status [-j]</h3> <p>Check status of Varnish cache process.</p><p><b>-j</b> specifies JSON output.</p>
<h3>stop</h3> <p>Stop the Varnish cache process.</p><h3>storage.list [-j]</h3> <p>List storage devices.</p><p><b>-j</b> specifies JSON output.</p>
<h3>vcl.deps [-j]</h3> <p>List all loaded configuration and their dependencies.</p><p>Unless <b>-j</b> is specified for JSON output, the output format is up to two columns of dynamic width separated by white space with the fields:</p> <ul> <li>VCL: a VCL program</li> <li>Dependency: another VCL program it depends on</li>
</ul>
<p>Only direct dependencies are listed, and VCLs with multiple dependencies are listed multiple times.</p>
<h3>vcl.discard &lt;name_pattern&gt;...</h3> <p>Unload the named configurations (when possible).</p><p>Unload the named configurations and labels matching at least one name pattern. All matching configurations and labels are discarded in the correct order with respect to potential dependencies. If one configuration or label could not be discarded because one of its dependencies would remain, nothing is discarded. Each individual name pattern must match at least one named configuration or label.</p>
<h3>vcl.inline &lt;configname&gt; &lt;quoted_VCLstring&gt; [auto|cold|warm]</h3> <p>Compile and load the VCL data under the name provided.</p><p>Multi-line VCL can be input using the here document <i>ref_syntax</i>.</p>
<h3>vcl.label &lt;label&gt; &lt;configname&gt;</h3> <p>Apply label to configuration.</p><p>A VCL label is like a UNIX symbolic link, a name without substance, which points to another VCL.</p>
<p>Labels are mandatory whenever one VCL references another.</p>
<h3>vcl.list [-j]</h3> <p>List all loaded configuration.</p><p>Unless <b>-j</b> is specified for JSON output, the output format is five or seven columns of dynamic width, separated by white space with the fields:</p> <ul> <li>status: active, available or discarded</li> <li>state: label, cold, warm, or auto</li> <li>temperature: init, cold, warm, busy or cooling</li> <li>busy: number of references to this vcl (integer)</li> <li>name: the name given to this vcl or label</li> <li>[ <b>&lt;-</b> | <b>-&gt;</b> ] and label info last two fields)</li>
</ul> <ul> <li><b>-&gt;</b> &lt;vcl&gt; : label &quot;points to&quot; the named &lt;vcl&gt;</li> <li><b>&lt;-</b> (&lt;n&gt; label[s]): the vcl has &lt;n&gt; label(s)</li>
</ul>
<h3>vcl.load &lt;configname&gt; &lt;filename&gt; [auto|cold|warm]</h3> <p>Compile and load the VCL file under the name provided.</p><h3>vcl.show [-v] [&lt;configname&gt;]</h3> <p>Display the source code for the specified configuration.</p><h3>vcl.state &lt;configname&gt; auto|cold|warm</h3> <p>Force the state of the named configuration.</p><h3>vcl.symtab</h3> <p>Dump the VCL symbol-tables.</p><h3>vcl.use &lt;configname|label&gt;</h3> <p>Switch to the named configuration immediately.</p><h3>Backend Pattern</h3>
<p>A backend pattern can be a backend name or a combination of a VCL name and backend name in &quot;VCL.backend&quot; format. If the VCL name is omitted, the active VCL is assumed. Partial matching on the backend and VCL names is supported using shell-style wildcards, e.g. asterisk (*).</p>
<p>Examples:</p> 
<pre>backend.list def*
backend.list b*.def*
backend.set_health default sick
backend.set_health def* healthy
backend.set_health * auto
</pre>
<h3>Ban Expressions</h3>
<p>A ban expression consists of one or more conditions. A condition consists of a field, an operator, and an argument. Conditions can be ANDed together with &quot;&amp;&amp;&quot;.</p>
<p>A field can be any of the variables from VCL, for instance req.url, req.http.host or obj.http.set-cookie.</p>
<p>Operators are &quot;==&quot; for direct comparison, &quot;~&quot; for a regular expression match, and &quot;&gt;&quot; or &quot;&lt;&quot; for size comparisons. Prepending an operator with &quot;!&quot; negates the expression.</p>
<p>The argument could be a quoted string, a regexp, or an integer. Integers can have &quot;KB&quot;, &quot;MB&quot;, &quot;GB&quot; or &quot;TB&quot; appended for size related fields.</p> <h3>VCL Temperature</h3>
<p>A VCL program goes through several states related to the different commands: it can be loaded, used, and later discarded. You can load several VCL programs and switch at any time from one to another. There is only one active VCL, but the previous active VCL will be maintained active until all its transactions are over.</p>
<p>Over time, if you often refresh your VCL and keep the previous versions around, resource consumption will increase, you can't escape that. However, most of the time you want to pay the price only for the active VCL and keep older VCLs in case you'd need to rollback to a previous version.</p>
<p>The VCL temperature allows you to minimize the footprint of inactive VCLs. Once a VCL becomes cold, Varnish will release all the resources that can be be later reacquired. You can manually set the temperature of a VCL or let varnish automatically handle it.</p> <h2>EXAMPLES</h2>
<p>Load a multi-line VCL using shell-style <i>here document</i>:</p> 
<pre>vcl.inline example &lt;&lt; EOF
vcl 4.0;
backend www {
    .host = &quot;127.0.0.1&quot;;
    .port = &quot;8080&quot;;
}
EOF
</pre>
<p>Ban all requests where req.url exactly matches the string /news:</p> 
<pre>ban req.url == &quot;/news&quot;
</pre>
<p>Ban all documents where the serving host is &quot;example.com&quot; or &quot;www.example.com&quot;, and where the Set-Cookie header received from the backend contains &quot;USERID=1663&quot;:</p> 
<pre>ban req.http.host ~ &quot;^(?i)(www\\.)?example\\.com$&quot; &amp;&amp; obj.http.set-cookie ~ &quot;USERID=1663&quot;
</pre>
<h2>AUTHORS</h2>
<p>This manual page was originally written by Per Buer and later modified by Federico G. Schwindt, Dridi Boukelmoune, Lasse Karstensen and Poul-Henning Kamp.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishadm/">varnishadm</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li> <li>For API use of the CLI: The Reference Manual.</li>
</ul>
