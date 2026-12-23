---

title: "halog(1)"
name: "halog"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halog/"
description: "halog – HAProxy log statistics reporter"
---

<p>halog – HAProxy log statistics reporter</p> <h2>SYNOPSIS</h2>
<pre><code>halog [-h|--help]
  
  halog [options] &lt;LOGFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>halog</b> reads HAProxy log data from stdin and extracts and displays lines matching user-specified criteria.</p> <h2>OPTIONS</h2> <h3>Input filters (several filters may be combined)</h3>
<dl> 
<dt><b>-H</b></dt> 
<dd>Only match lines containing HTTP logs (ignore TCP)</dd> 
<dt><b>-E</b></dt> 
<dd>Only match lines without any error (no 5xx status)</dd> 
<dt><b>-e</b></dt> 
<dd>Only match lines with errors (status 5xx or negative)</dd> 
<dt><b>-rt</b>|<b>-RT</b> &lt;time&gt;</dt> 
<dd>Only match response times larger|smaller than &lt;time&gt;</dd> 
<dt><b>-Q</b>|<b>-QS</b></dt> 
<dd>Only match queued requests (any queue|server queue)</dd> 
<dt><b>-tcn</b>|<b>-TCN</b> &lt;code&gt;</dt> 
<dd>Only match requests with/without termination code &lt;code&gt;</dd> 
<dt><b>-hs</b>|<b>-HS</b> &lt;[min][:][max]&gt;</dt> 
<dd>Only match requests with HTTP status codes within/not within min..max. Any of them may be omitted. Exact code is checked for if no ':' is specified.</dd>
</dl> <h3>Modifiers</h3>
<dl> 
<dt><b>-v</b></dt> 
<dd>Invert the input filtering condition</dd> 
<dt><b>-q</b></dt> 
<dd>Don't report errors/warnings</dd> 
<dt><b>-m</b> &lt;lines&gt;</dt> 
<dd>Limit output to the first &lt;lines&gt; lines</dd>
</dl> <h3>Output filters - only one may be used at a time</h3>
<dl> 
<dt><b>-c</b></dt> 
<dd>Only report the number of lines that would have been printed</dd> 
<dt><b>-pct</b></dt> 
<dd>Output connect and response times percentiles</dd> 
<dt><b>-st</b></dt> 
<dd>Output number of requests per HTTP status code</dd> 
<dt><b>-cc</b></dt> 
<dd>Output number of requests per cookie code (2 chars)</dd> 
<dt><b>-tc</b></dt> 
<dd>Output number of requests per termination code (2 chars)</dd> 
<dt><b>-srv</b></dt> 
<dd>Output statistics per server (time, requests, errors)</dd> 
<dt><b>-u</b>*</dt> 
<dd>Output statistics per URL (time, requests, errors) <br/> Additional characters indicate the output sorting key:</dd>
</dl> <dl> 
<dt><b>-u</b></dt> 
<dd>URL</dd> 
<dt><b>-uc</b></dt> 
<dd>Request count</dd> 
<dt><b>-ue</b></dt> 
<dd>Error count</dd> 
<dt><b>-ua</b></dt> 
<dd>Average response time</dd> 
<dt><b>-ut</b></dt> 
<dd>Average total time</dd> 
<dt><b>-uao</b>, <b>-uto</b></dt> 
<dd>Average times computed on valid ('OK') requests</dd> 
<dt><b>-uba</b></dt> 
<dd>Average bytes returned</dd> 
<dt><b>-ubt</b></dt> 
<dd>Total bytes returned</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-haproxy/">haproxy</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>halog</b> was written by Willy Tarreau &lt;w@1wt.eu&gt; and is part of <b><a href="/docs/linux/man/1-haproxy/">haproxy</a></b>(1).</p>
<p>This manual page was written by Apollon Oikonomopoulos &lt;apoikos@gmail.com&gt; for the Debian project (but may be used by others).</p>
