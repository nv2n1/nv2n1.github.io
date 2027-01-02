---
title: "tlog-play(8)"
name: "tlog-play"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tlog-play/"
description: "tlog-play – play back terminal I/O recorded by tlog-rec(8)"
---

<p>tlog-play – play back terminal I/O recorded by tlog-rec(8)</p>
 <h2>SYNOPSIS</h2>
<pre><code>tlog-play [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Tlog-play</b> is a playback program for terminal I/O recorded with tlog-rec(8). It reproduces the recording on the terminal it's run under, and can't change its size, so the playback terminal size needs to match the recorded terminal size for proper playback.</p>
<p><b>Tlog-play</b> loads its parameters from the system-wide configuration file /etc/tlog/tlog-play.conf, which can be overridden with command-line options described below.</p>
 <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output a command-line usage message and exit.    </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version information and exit.    </dd> 
<dt><b>--configuration</b></dt> 
<dd>Output program configuration in JSON and exit.    </dd> 
<dt><b>-s, --speed=NUMBER</b></dt> 
<dd>Set playback speed multiplier to NUMBER. <p>NUMBER is a floating-point number to multiply playback speed by. Can be adjusted during playback.</p> <p>Value minimum: 0</p> </dd> 
<dt><b>-f, --follow</b></dt> 
<dd>Wait for and play back new messages. <p>If specified, when the end of the recorded session is reached, wait for new messages to be added and play them back when they appear.</p>  </dd> 
<dt><b>-g, --goto=STRING</b></dt> 
<dd>Fast-forward to STRING time (start/end/HH:MM:SS.sss). <p>STRING is a logical location, or a time to which recording should be fast-forwarded. Can be a &quot;start&quot;, or an &quot;end&quot; string, or a timestamp formatted as HH:MM:SS.sss, where any part can be omitted to mean zero.</p>  </dd> 
<dt><b>-p, --paused</b></dt> 
<dd>Start playback paused. <p>If specified, playback is started in a paused state.</p>  </dd> 
<dt><b>-r, --reader=STRING</b></dt> 
<dd>Use STRING log reader (file/journal/es, default file). <p>STRING is the type of &quot;log reader&quot; to use for retrieving log messages. The chosen reader needs to be configured using its own dedicated parameters.</p> <p>Value should be one of: &quot;file&quot;, &quot;journal&quot;, &quot;es&quot;</p> </dd> 
<dt><b>--persist</b></dt> 
<dd>Ignore quit key and signals from keyboard. <p>If specified, ignore any keyboard-generated signals and the quit key.</p>  </dd> 
<dt><b>--lax</b></dt> 
<dd>Ignore missing (dropped) log messages. <p>If specified, ignore missing (dropped, or lost) log messages. Otherwise report an error and abort when a message is missing.</p>  </dd>
</dl> <h3>File reader options</h3>
<dl> 
<dt><b>-i, --file-path=FILE</b></dt> 
<dd>Read log from FILE file. <p>FILE is the path to the file the &quot;file&quot; reader should read logs from.</p>  </dd> 
<dt><b>-m, --file-match=STRING</b></dt> 
<dd>Playback explicit recording id specified in STRING. <p>STRING is the recording id of the recording the &quot;file&quot; reader should seek to for playback.</p>  </dd>
</dl> <h3>Elasticsearch reader options</h3>
<dl> 
<dt><b>--es-baseurl=STRING</b></dt> 
<dd>Elasticsearch URL without query or fragment parts. <p>STRING is the base URL to request Elasticsearch through. Should not contain query (?...) or fragment (#...) parts.</p>  </dd> 
<dt><b>--es-query=STRING</b></dt> 
<dd>Elasticsearch query. <p>STRING is the query string to send to Elasticsearch</p>  </dd> 
<dt><b>--es-verbose</b></dt> 
<dd>Enable verbose output on Elasticsearch HTTP client. <p>If specified, enable verbose output on Elasticsearch HTTP client.</p>  </dd>
</dl> <h3>Systemd journal reader options</h3>
<dl> 
<dt><b>-S, --journal-since=SECONDS</b></dt> 
<dd>Start searching journal at SECONDS since epoch. <p>SECONDS is the number of seconds since epoch to seek to before searching for the first matching log entry.</p> <p>Value minimum: 0</p> </dd> 
<dt><b>-U, --journal-until=SECONDS</b></dt> 
<dd>Stop searching journal at SECONDS since epoch. <p>SECONDS is the number of seconds since epoch at which searching for log entries should stop.</p> <p>Value minimum: 0</p> </dd> 
<dt><b>-M, --journal-match=STRING</b></dt> 
<dd>Add STRING to journal match symbol list. <p>Each STRING specifies a journal match symbol: either a name-value pair, according to <a href="/docs/linux/man/3-sd_journal_add_match/">sd_journal_add_match</a>(3), or an &quot;OR&quot; or &quot;AND&quot; string signifying disjunction or conjunction, as with <a href="/docs/linux/man/3-sd_journal_add_disjunction/">sd_journal_add_disjunction</a>(3) and <a href="/docs/linux/man/3-sd_journal_add_conjunction/">sd_journal_add_conjunction</a>(3)</p>  </dd> 
<dt><b>-N, --journal-namespace=STRING</b></dt> 
<dd>Search for the records in STRING namespace only. <p>STRING is the Specifies a specific journal namespace to use.</p>    </dd>
</dl> <h2>CONTROLS</h2>
<p>Playback can be controlled using the following keys:</p>

<dl> 
<dt><b>SPACE, p</b></dt> 
<dd>Pause/resume playback.  </dd> 
<dt><b>}</b></dt> 
<dd>Double the playback speed. Maximum is 16x.  </dd> 
<dt><b>{</b></dt> 
<dd>Halve the playback speed. Minimum is 1/16x.  </dd> 
<dt><b>BACKSPACE</b></dt> 
<dd>Reset playback to normal, 1x speed.  </dd> 
<dt><b>.</b></dt> 
<dd>Output the next packet immediately, without delay, regardless if paused or not. Press when paused to step through recording. Press once to skip a long pause. Hold to skip through recording at constant speed (the keyboard repeat rate).  </dd> 
<dt><b>G</b></dt> 
<dd>Fast-forward the recording to the end, or to specified time. Works while playing and on pause. The time can be specified by typing in a timestamp before pressing 'G'. The timestamp should follow the format of the -g/--goto option value, but without the fractions of a second. The command has no effect, if the specified time location has already been reached. <p>E.g. pressing just 'G' would fast-forward to the end, which is useful with following enabled. Pressing '3', '0', 'G' (typing &quot;30G&quot;) would fast-forward to 30 seconds from the start of the recording. Typing &quot;30:00G&quot; would fast-forward to 30 minutes, and so would &quot;30:G&quot;, and &quot;1800G&quot;. Typing &quot;2::G&quot; would fast-forward to two hours into the recording, the same as &quot;120:G&quot; and &quot;7200G&quot;.</p>  </dd> 
<dt><b>q</b></dt> 
<dd>Stop playing and quit.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/tlog/tlog-play.conf</dt> 
<dd>The system-wide configuration file  </dd>
</dl> <h2>BUGS</h2>
<p>Recordings can include control sequences attempting to communicate with the terminal, and the playback terminal would dutifully reply to them. Tlog-play tries to filter these responses out, but since it's not a full terminal emulator itself, and since there's a great variety of such control sequences, it can sometimes fail, and interpret some of these as playback control keys described above, with corresponding effects.</p>
<p>This is going to be fixed in future releases, possibly by embedding a proper terminal emulator in tlog-play. For now, most recordings would reproduce correctly, but some might exhibit erratic behavior, and it is possible to e.g. make a recording which would skip (hide) a part of itself on playback. However, there are other, easier ways to hide actions on a terminal, of course.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>Play back contents of a file written with tlog-rec's &quot;file&quot; writer:</dt> 
<dd><b>tlog-play -r file --file-path=recording.log</b>  </dd> 
<dt>Play back a recording from Journal:</dt> 
<dd><b>tlog-play -r journal -M TLOG_REC=6071524bb44d403991a00413ab7c8596-53bd-378c5d9</b>  </dd> 
<dt>Play back a recording from Elasticsearch:</dt> 
<dd><b>tlog-play -r es --es-baseurl=http://localhost:9200/tlog/tlog/_search --es-query=session:121</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>tlog-play.conf(5), tlog-rec(8)</p>
 <h2>AUTHOR</h2>
<p>Nikolai Kondrashov &lt;spbnick@gmail.com&gt;</p>
