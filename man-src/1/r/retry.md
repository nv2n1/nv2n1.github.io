---
title: "retry(1)"
name: "retry"
section: "1"
letter: "r"
url: "/docs/linux/man/1-retry/"
description: "retry – Repeat command until a criteria is met, usually success."
---

<p><b>retry </b>- Repeat command until a criteria is met, usually success. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>retry [-v] [-h] [-u until] [-w while] command ...</code></pre><h2>DESCRIPTION</h2>
<p>The tool repeats the given <i>command</i> <i>until</i> the <i>command</i> is successful, backing off with a configurable delay between each attempt.</p>
<p>Retry captures stdin into memory as the data is passed to the repeated <i>command</i>, and this captured stdin is then replayed should the <i>command</i> be repeated. This makes it possible to embed the <b>retry</b> tool into shell pipelines.</p>
<p>Retry captures stdout into memory, and if the <i>command</i> was successful stdout is passed on to stdout as normal, <i>while</i> if the <i>command</i> was repeated stdout is passed to stderr instead. This ensures that output is passed to stdout once and once only.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-d</b> seconds, <b>--delay</b>=seconds</b></dt> 
<dd>The number of seconds to back off after each attempt. Multiple comma separated delays allow subsequent delays to be different, with the last delay repeated.</dd> 
<dt><b><b>-j</b> seconds, <b>--jitter</b>=seconds</b></dt> 
<dd>The number of seconds of jitter to add to each delay attempt. A random number of nanoseconds between zero and this number will be added to the delay.</dd> 
<dt><b><b>-m</b> message, <b>--message</b>=message</b></dt> 
<dd>A message to include in the notification when repeat has backed off. Defaults to the <i>command</i> name.</dd> 
<dt><b><b>-t</b> times, <b>--times</b>=times</b></dt> 
<dd>Total number of times to try the <i>command</i>. By default we try forever.</dd> 
<dt><b><b>-u</b> criteria, --<i>until</i>=criteria</b></dt> 
<dd>Keep repeating the <i>command</i> <i>until</i> any one of the comma separated criteria is met. Options include 'success', 'true', 'fail', ’false', an integer or a range of integers. Default is 'success'.</dd> 
<dt><b><b>-w</b> criteria, --<i>while</i>=criteria</b></dt> 
<dd>Keep repeating the <i>command</i> <i>while</i> any one of the comma separated criteria is met. Options include 'success', 'true', 'fail', ’false', an integer or a range of integers.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Display this help message.</dd> 
<dt><b><b>-v</b>, <b>--version</b></b></dt> 
<dd>Display the version number.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>retry</b> tool returns the return code from the <i>command</i> being executed, once the criteria is reached.</p>
<p>If the <i>command</i> was interrupted with a signal, the return code is the signal number plus 128.</p>
<p>If the <i>command</i> could not be executed, or if the options are invalid, the status 1 is returned.</p> <h2>EXAMPLES</h2>
<p>In this basic example, we repeat the <i>command</i> forever.</p>

<pre>        ~$ retry --until=success -- false
        retry: 'false' returned 1, backing off for 10 seconds and trying again...
        retry: 'false' returned 1, backing off for 10 seconds and trying again...
        retry: 'false' returned 1, backing off for 10 seconds and trying again...</pre> <h3>^C</h3>
<p>In this more complex example, each invocation of curl is retried <i>until</i> curl succeeds, at which point stdout is passed once and once only to the next element in the pipeline.</p>

<pre>        ~$ retry -- curl --fail http://localhost/entities | \ 
        jq ... | \ 
        retry -- curl --fail -X POST http://localhost/resource | \ 
        logger -t resource-init
</pre><p>In this example, we stagger each delay exponentially <i>until</i> 64 seconds, which is then repeated <i>until</i> interrupted.</p>
<pre>        ~$ retry --until=success --delay &quot;1,2,4,8,16,32,64&quot; -- false
        retry: false returned 1, backing off for 1 second and trying again...
        retry: false returned 1, backing off for 2 seconds and trying again...
        retry: false returned 1, backing off for 4 seconds and trying again...
        retry: false returned 1, backing off for 8 seconds and trying again...
        retry: false returned 1, backing off for 16 seconds and trying again...
        retry: false returned 1, backing off for 32 seconds and trying again...
        retry: false returned 1, backing off for 64 seconds and trying again...
        retry: false returned 1, backing off for 64 seconds and trying again...
        retry: false returned 1, backing off for 64 seconds and trying again...</pre> <h3>^C</h3>
<p>In this example, we try three times before giving up.</p>

<pre>        ~$ retry --times=3 -- false
        retry: false returned 1, backing off for 10 seconds and trying again...
        retry: false returned 1, backing off for 10 seconds and trying again...
        retry: false returned 1, giving up.
</pre> <h2>AUTHOR</h2>
<p>Graham Leggett &lt;minfrin@sharp.fm&gt;</p>
