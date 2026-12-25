---

title: "fail2ban-testcases(1)"
name: "fail2ban-testcases"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fail2ban-testcases/"
description: "fail2ban-testcases – run Fail2Ban unit-tests"
---

<p>fail2ban-testcases – run Fail2Ban unit-tests</p> <h2>SYNOPSIS</h2>
<pre><code>fail2ban-testcases [OPTIONS] [regexps]</code></pre><h2>DESCRIPTION</h2>
<p>Script to run Fail2Ban tests battery</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b> LOG_LEVEL, <b>--log-level</b>=<i>LOG_LEVEL</i></dt> 
<dd>Log level for the logger to use during running tests</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity</dd> 
<dt><b>--verbosity</b>=<i>VERBOSITY</i></dt> 
<dd>Set numerical level of verbosity (0..4)</dd> 
<dt><b>--log-direct</b></dt> 
<dd>Prevent lazy logging inside tests</dd> 
<dt><b>-n</b>, <b>--no-network</b></dt> 
<dd>Do not run tests that require the network</dd> 
<dt><b>-m</b>, <b>--memory-db</b></dt> 
<dd>Run database tests using memory instead of file</dd> 
<dt><b>-f</b>, <b>--fast</b></dt> 
<dd>Try to increase speed of the tests, decreasing of wait intervals, memory database</dd> 
<dt><b>-i</b>, <b>--ignore</b></dt> 
<dd>negate [regexps] filter to ignore tests matched specified regexps</dd> 
<dt><b>-t</b>, <b>--log-traceback</b></dt> 
<dd>Enrich log-messages with compressed tracebacks</dd> 
<dt><b>--full-traceback</b></dt> 
<dd>Either to make the tracebacks full, not compressed (as by default)</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fail2ban-client/">fail2ban-client</a>(1) <a href="/docs/linux/man/1-fail2ban-server/">fail2ban-server</a>(1) <a href="/docs/linux/man/1-fail2ban-regex/">fail2ban-regex</a>(1)</p>
