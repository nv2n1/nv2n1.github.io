---

title: "qslog(1)"
name: "qslog"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qslog/"
description: "qslog - collects request statistics from access log data."
---

qslog - collects request statistics from access log data. 

<h2>SYNOPSIS</h2>

 qslog -f &lt;format_string&gt; -o &lt;out_file&gt; [-p[c|u[c]] [-v]] [-x [&lt;num&gt;]] [-u &lt;name&gt;] [-m] [-c &lt;path&gt;]

<h2>DESCRIPTION</h2>

 qslog is a real time access log analyzer. It collects the data from stdin. The output is written to the specified file every minute and includes the following entries: 
&nbsp;&nbsp;- requests per second&nbsp;(r/s) 
&nbsp;&nbsp;- number of requests within measured time&nbsp;(req) 
&nbsp;&nbsp;- bytes sent to the client per second&nbsp;(b/s) 
&nbsp;&nbsp;- bytes received from the client per second&nbsp;(ib/s) 
&nbsp;&nbsp;- repsonse status codes within the last minute&nbsp;(1xx,2xx,3xx,4xx,5xx) 
&nbsp;&nbsp;- average response duration&nbsp;(av) 
&nbsp;&nbsp;- average response duration in milliseconds&nbsp;(avms) 
&nbsp;&nbsp;- distribution of response durations within the last minute (&lt;1s,1s,2s,3s,4s,5s,&gt;5) 
&nbsp;&nbsp;- number of established&nbsp;(new)&nbsp;connections within the measured time&nbsp;(esco) 
&nbsp;&nbsp;- average system load&nbsp;(sl) 
&nbsp;&nbsp;- free memory&nbsp;(m)&nbsp;(not available for all platforms) 
&nbsp;&nbsp;- number of client ip addresses seen withn the last 600 seconds&nbsp;(ip) 
&nbsp;&nbsp;- number of different users seen withn the last 600 seconds&nbsp;(usr) 
&nbsp;&nbsp;- number of events identified by the&nbsp;'E'&nbsp;format character 
&nbsp;&nbsp;- number of mod_qos events within the last minute&nbsp;(qV=create session, qS=session pass, qD=access denied, qK=connection closed, qT=dynamic keep-alive, qL=request/response slow down, qs=serialized request)

<h2>OPTIONS</h2>

<dl>
<dt>-f &lt;format_string&gt;
</dt><dd> Defines the log data format and the positions of data elements processed by this utility. See to the 'LogFormat' directive of the httpd.conf file to see the format defintions of the servers access log data. 
&nbsp;&nbsp;qslog knows the following elements: 
&nbsp;&nbsp;I defines the client ip address&nbsp;(%h) 
&nbsp;&nbsp;R defines the request line&nbsp;(%r) 
&nbsp;&nbsp;S defines HTTP response status code&nbsp;(%s) 
&nbsp;&nbsp;B defines the transferred bytes&nbsp;(%b or&nbsp;%O) 
&nbsp;&nbsp;i defines the received bytes&nbsp;(%I) 
&nbsp;&nbsp;T defines the request duration&nbsp;(%T) 
&nbsp;&nbsp;t defines the request duration in milliseconds&nbsp;(may be used instead of T) 
&nbsp;&nbsp;D defines the request duration in microseconds&nbsp;(may be used instead of T)&nbsp;(%D) 
&nbsp;&nbsp;k defines the number of keepalive requests on the connection&nbsp;(%k) 
&nbsp;&nbsp;U defines the user tracking id&nbsp;(%{mod_qos_user_id}e) 
&nbsp;&nbsp;Q defines the mod_qos_ev event message&nbsp;(%{mod_qos_ev}e) 
&nbsp;&nbsp;C defines the element for the detailed log&nbsp;(-c option), e.g.&nbsp;&quot;%U&quot; 
&nbsp;&nbsp;s arbitrary counter to add up&nbsp;(sum within a minute) 
&nbsp;&nbsp;a arbitrary counter to build an average from&nbsp;(average per request) 
&nbsp;&nbsp;A arbitrary counter to build an average from&nbsp;(average per request) 
&nbsp;&nbsp;E comma separated list of event strings 
&nbsp;&nbsp;c content type&nbsp;(%{content-type}o), available in -pc mode only 
&nbsp;&nbsp;m request method&nbsp;(GET/POST)&nbsp;(%m), available in -pc mode only 
&nbsp;&nbsp;. defines an element to ignore&nbsp;(unknown string) 
</dd><dt>-o &lt;out_file&gt;
</dt><dd> Specifies the file to store the output to. stdout is used if this option is not defined.
</dd><dt>-p
</dt><dd> Used for post processing when reading the log data from a file (cat/pipe). qslog is started using it's offline mode (extracting the time stamps from the log lines) in order to process existing log files. The option &quot;-pc&quot; may be used alternatively if you want to gather request information per client (identified by IP address (I) or user tracking id (U) showing how many request each client has performed within the captured period of time). &quot;-pc&quot; supports the format characters IURSBTtDkEcm. The option &quot;-pu&quot; collects statistics on a per URL level (supports format characters RSTtD). &quot;-puc&quot; is very similar to &quot;-pu&quot; but cuts the end (handler) of each URL.
</dd><dt>-v
</dt><dd> Verbose mode.
</dd><dt>-x [&lt;num&gt;]
</dt><dd> Rotates the output file once a day (move). You may specify the number of rotated files to keep. Default are 14.
</dd><dt>-u &lt;name&gt;
</dt><dd> Becomes another user, e.g. www-data.
</dd><dt>-m
</dt><dd> Calculates free system memory every minute.
</dd><dt>-c &lt;path&gt;
</dt><dd> Enables the collection of log statitics for different request types. 'path' specifies the necessary rule file. Each rule consists of a rule identifier and a regular expression to identify a request seprarated by a colon, e.g., 01:^(/a)|(/c). The regular expressions are matched against the log data element which has been identified by the 'C' format character.</dd></dl>

<h2>EXAMPLE</h2>

 Configuration using pipped logging: 

 
&nbsp;&nbsp;CustomLog&nbsp;&quot;|/bin/qslog -f ISBTQ -x -o&nbsp;/var/logs/stat.csv&quot;&nbsp;&quot;%h&nbsp;%&gt;s&nbsp;%b&nbsp;%T&nbsp;%{mod_qos_ev}e&quot; 

 Post processing: 

 
&nbsp;&nbsp;LogFormat&nbsp;&quot;%t&nbsp;%h&nbsp;\&quot;%r\&quot;&nbsp;%&gt;s&nbsp;%b&nbsp;\&quot;%{User-Agent}i\&quot;&nbsp;%T&quot; 
&nbsp;&nbsp;cat access_log |&nbsp;/bin/qslog -f ..IRSB.T -o&nbsp;/var/logs/stat.csv -p 

<h2>SEE ALSO</h2>

 <a HREF="/docs/linux/man/1-qsexec/">qsexec</a>(1), <a HREF="/docs/linux/man/1-qsfilter2/">qsfilter2</a>(1), <a HREF="/docs/linux/man/1-qsgeo/">qsgeo</a>(1), <a HREF="/docs/linux/man/1-qsgrep/">qsgrep</a>(1), <a HREF="/docs/linux/man/1-qshead/">qshead</a>(1), <a HREF="/docs/linux/man/1-qslogger/">qslogger</a>(1), <a HREF="/docs/linux/man/1-qspng/">qspng</a>(1), <a HREF="/docs/linux/man/1-qsrotate/">qsrotate</a>(1), <a HREF="/docs/linux/man/1-qssign/">qssign</a>(1), <a HREF="/docs/linux/man/1-qstail/">qstail</a>(1)

<h2>AUTHOR</h2>

 Pascal Buchbinder, <a rel="nofollow" HREF="http://opensource.adnovum.ch/mod_qos/">http://opensource.adnovum.ch/mod_qos/</a>
