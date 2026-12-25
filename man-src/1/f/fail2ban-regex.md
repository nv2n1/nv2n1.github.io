---

title: "fail2ban-regex(1)"
name: "fail2ban-regex"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fail2ban-regex/"
description: "fail2ban-regex – test Fail2ban \"failregex\" option"
---

<p>fail2ban-regex – test Fail2ban &quot;failregex&quot; option</p> <h2>SYNOPSIS</h2>
<pre><code>fail2ban-regex [OPTIONS] &lt;LOG&gt;
    &lt;REGEX&gt; [IGNOREREGEX]</code></pre><h2>DESCRIPTION</h2>
<p>Fail2Ban reads log file that contains password failure report and bans the corresponding IP addresses using firewall rules.</p>
<p>This tools can test regular expressions for &quot;fail2ban&quot;.</p> <h3>LOG:</h3>
<dl> 
<dt>string</dt> 
<dd>a string representing a log line</dd> 
<dt>filename</dt> 
<dd>path to a log file (<i>/var/log/auth.log</i>)</dd> 
<dt>systemd-journal</dt> 
<dd>search systemd journal (systemd-python required), optionally with backend parameters, see `man jail.conf` for usage and examples (systemd-journal[journalflags=1]).</dd>
</dl> <h3>REGEX:</h3>
<dl> 
<dt>string</dt> 
<dd>a string representing a 'failregex'</dd> 
<dt>filter</dt> 
<dd>name of filter, optionally with options (sshd[mode=aggressive])</dd> 
<dt>filename</dt> 
<dd>path to a filter file (filter.d/sshd.conf)</dd>
</dl> <h3>IGNOREREGEX:</h3>
<dl> 
<dt>string</dt> 
<dd>a string representing an 'ignoreregex'</dd> 
<dt>filename</dt> 
<dd>path to a filter file (filter.d/sshd.conf)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> CONFIG, <b>--config</b>=<i>CONFIG</i></dt> 
<dd>set alternate config directory</dd> 
<dt><b>-d</b> DATEPATTERN, <b>--datepattern</b>=<i>DATEPATTERN</i></dt> 
<dd>set custom pattern used to match date/times</dd> 
<dt><b>--timezone</b>=<i>TIMEZONE</i>, <b>--TZ</b>=<i>TIMEZONE</i></dt> 
<dd>set time-zone used by convert time format</dd> 
<dt><b>-e</b> ENCODING, <b>--encoding</b>=<i>ENCODING</i></dt> 
<dd>File encoding. Default: system locale</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Raw hosts, don't resolve dns</dd> 
<dt><b>--usedns</b>=<i>USEDNS</i></dt> 
<dd>DNS specified replacement of tags &lt;HOST&gt; in regexp ('yes' - matches all form of hosts, 'no' - IP addresses only)</dd> 
<dt><b>-L</b> MAXLINES, <b>--maxlines</b>=<i>MAXLINES</i></dt> 
<dd>maxlines for multi-line regex.</dd> 
<dt><b>-m</b> JOURNALMATCH, <b>--journalmatch</b>=<i>JOURNALMATCH</i></dt> 
<dd>journalctl style matches overriding filter file. &quot;systemd-journal&quot; only</dd> 
<dt><b>-l</b> LOG_LEVEL, <b>--log-level</b>=<i>LOG_LEVEL</i></dt> 
<dd>Log level for the Fail2Ban logger to use</dd> 
<dt><b>-V</b></dt> 
<dd>get version in machine-readable short format</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity</dd> 
<dt><b>--verbosity</b>=<i>VERBOSE</i></dt> 
<dd>Set numerical level of verbosity (0..4)</dd> 
<dt><b>--verbose-date</b>, <b>--VD</b></dt> 
<dd>Verbose date patterns/regex in output</dd> 
<dt><b>-D</b>, <b>--debuggex</b></dt> 
<dd>Produce debuggex.com urls for debugging there</dd> 
<dt><b>--no-check-all</b></dt> 
<dd>Disable check for all regex's</dd> 
<dt><b>-o</b> OUT, <b>--out</b>=<i>OUT</i></dt> 
<dd>Set token to print failure information only (row, id, ip, msg, host, ip4, ip6, dns, matches, ...)</dd> 
<dt><b>--print-no-missed</b></dt> 
<dd>Do not print any missed lines</dd> 
<dt><b>--print-no-ignored</b></dt> 
<dd>Do not print any ignored lines</dd> 
<dt><b>--print-all-matched</b></dt> 
<dd>Print all matched lines</dd> 
<dt><b>--print-all-missed</b></dt> 
<dd>Print all missed lines, no matter how many</dd> 
<dt><b>--print-all-ignored</b></dt> 
<dd>Print all ignored lines, no matter how many</dd> 
<dt><b>-t</b>, <b>--log-traceback</b></dt> 
<dd>Enrich log-messages with compressed tracebacks</dd> 
<dt><b>--full-traceback</b></dt> 
<dd>Either to make the tracebacks full, not compressed (as by default)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Cyril Jaquier &lt;cyril.jaquier@fail2ban.org&gt;. Many contributions by Yaroslav O. Halchenko, Steven Hiscocks, Sergey G. Brester (sebres).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/fail2ban/fail2ban/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2008 Cyril Jaquier, 2008- Fail2Ban Contributors <br/> Copyright of modifications held by their respective authors. Licensed under the GNU General Public License v2 (GPL).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fail2ban-client/">fail2ban-client</a>(1) <a href="/docs/linux/man/1-fail2ban-server/">fail2ban-server</a>(1) <a href="/docs/linux/man/5-jail-conf/">jail.conf</a>(5)</p>
