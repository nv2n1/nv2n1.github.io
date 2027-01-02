---
title: "tlog-rec.conf(5)"
name: "tlog-rec-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tlog-rec-conf/"
description: "tlog-rec.conf – tlog-rec configuration file"
---

<p>tlog-rec.conf – tlog-rec configuration file</p>
 <h2>DESCRIPTION</h2>
<p><b>tlog-rec.conf</b> is a JSON-format configuration file for <b>tlog-rec</b> program. Contrary to the strict JSON specification, both C and C++ style comments are allowed in the file.</p>
<p>The file must contain a single JSON object with the objects and fields described below. Almost all of them are optional and assume a default value. However, those that do require a value can still be omitted and specified to <b>tlog-rec</b> in other ways: through environment variables or command line.</p>
 <h2>OBJECTS AND FIELDS</h2> <h3>Root object</h3>
<dl> 
<dt>latency (integer)</dt> 
<dd>The number of seconds to cache captured data for before logging. The encoded data which does not reach payload size stays in memory and is not logged until this number of seconds elapses. <p>Minimum: 1 <br/> Default: 10</p> </dd> 
<dt>payload (integer)</dt> 
<dd>The maximum encoded data (payload) size per message, bytes. As soon as payload exceeds this number of bytes, it is formatted into a message and logged. <p>Minimum: 32 <br/> Default: 2048</p> </dd> 
<dt>log (object)</dt> 
<dd>Logged data set object, see below.</dd> 
<dt>limit (object)</dt> 
<dd>Logging limit object, see below.</dd> 
<dt>file (object)</dt> 
<dd>File writer object, see below.</dd> 
<dt>syslog (object)</dt> 
<dd>Syslog writer object, see below.</dd> 
<dt>journal (object)</dt> 
<dd>Journal writer object, see below.</dd> 
<dt>writer (string)</dt> 
<dd>The type of &quot;log writer&quot; to use for logging. The writer needs to be configured using its dedicated parameters. <p>One of: &quot;journal&quot;, &quot;syslog&quot;, &quot;file&quot; <br/> Default: &quot;file&quot;</p> </dd>
</dl> <h3>log - Logged data set object</h3>
<dl> 
<dt>input (boolean)</dt> 
<dd>If true, user input is logged. <p>Default: false</p> </dd> 
<dt>output (boolean)</dt> 
<dd>If true, terminal output is logged. <p>Default: true</p> </dd> 
<dt>window (boolean)</dt> 
<dd>If true, terminal window size changes are logged. <p>Default: true</p> </dd>
</dl> <h3>limit - Logging limit object</h3>
<dl> 
<dt>rate (integer)</dt> 
<dd>The maximum rate messages could be logged at, bytes/sec. <p>Minimum: 0 <br/> Default: 16384</p> </dd> 
<dt>burst (integer)</dt> 
<dd>The number of bytes by which logged messages are allowed to exceed the rate limit momentarily, i.e. &quot;burstiness&quot;. <p>Minimum: 0 <br/> Default: 32768</p> </dd> 
<dt>action (string)</dt> 
<dd>The logging limit action. If set to &quot;pass&quot; no logging limits will be applied. If set to &quot;delay&quot;, logging will be throttled. If set to &quot;drop&quot;, messages exceeding limits will be dropped. <p>One of: &quot;pass&quot;, &quot;delay&quot;, &quot;drop&quot; <br/> Default: &quot;pass&quot;</p> </dd>
</dl> <h3>file - File writer object</h3>
<dl> 
<dt>path (string)</dt> 
<dd>The &quot;file&quot; writer log file path. <p>No default.</p> </dd>
</dl> <h3>syslog - Syslog writer object</h3>
<dl> 
<dt>facility (string)</dt> 
<dd>The syslog facility &quot;syslog&quot; writer should use for messages. <p>One of: &quot;auth&quot;, &quot;authpriv&quot;, &quot;cron&quot;, &quot;daemon&quot;, &quot;ftp&quot;, &quot;kern&quot;, &quot;local0&quot;, &quot;local1&quot;, &quot;local2&quot;, &quot;local3&quot;, &quot;local4&quot;, &quot;local5&quot;, &quot;local6&quot;, &quot;local7&quot;, &quot;lpr&quot;, &quot;mail&quot;, &quot;news&quot;, &quot;syslog&quot;, &quot;user&quot;, &quot;uucp&quot; <br/> Default: &quot;authpriv&quot;</p> </dd> 
<dt>priority (string)</dt> 
<dd>The syslog priority &quot;syslog&quot; writer should use for messages. <p>One of: &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot;, &quot;debug&quot; <br/> Default: &quot;info&quot;</p> </dd>
</dl> <h3>journal - Journal writer object</h3>
<dl> 
<dt>priority (string)</dt> 
<dd>The syslog-style priority &quot;journal&quot; writer should use for messages. <p>One of: &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot;, &quot;debug&quot; <br/> Default: &quot;info&quot;</p> </dd> 
<dt>augment (boolean)</dt> 
<dd>If true, the &quot;journal&quot; writer copies the following JSON fields to Journal fields: user -&gt; TLOG_USER, session -&gt; TLOG_SESSION, rec -&gt; TLOG_REC, and id -&gt; TLOG_ID. <p>Default: true</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>A configuration specifying only a reduced latency:</dt> 
<dd> <pre>{
    &quot;latency&quot;: 3
}</pre>  </dd> 
<dt>A configuration enabling logging user input:</dt> 
<dd> <pre>{
    &quot;log&quot;: {
        &quot;input&quot;: true
    }
}</pre>  </dd> 
<dt>A configuration specifying logging to a file:</dt> 
<dd> <pre>{
    &quot;writer&quot;: &quot;file&quot;
    &quot;file&quot; : {
        &quot;path&quot;: &quot;/var/log/tlog-rec.log&quot;
    }
}</pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>tlog-rec(8), http://json.org/</p>
 <h2>AUTHOR</h2>
<p>Nikolai Kondrashov &lt;spbnick@gmail.com&gt;</p>
