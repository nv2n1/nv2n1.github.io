---

title: "qslog(1)"
name: "qslog"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qslog/"
description: "qslog – collects request statistics from access log data."
---

<p>qslog – collects request statistics from access log data.</p> <h2>SYNOPSIS</h2>
<pre><code>qslog -f &lt;format_string&gt; -o &lt;out_file&gt; [-p[c|u[c]] [-v]] [-x [&lt;num&gt;]] [-u &lt;name&gt;] [-m] [-c &lt;path&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>qslog is a real time access log analyzer. It collects the data from stdin. The output is written to the specified file every minute and includes the following entries: <br/> - requests per second (r/s) <br/> - number of requests within measured time (req) <br/> - bytes sent to the client per second (b/s) <br/> - bytes received from the client per second (ib/s) <br/> - response status codes within the last minute (1xx,2xx,3xx,4xx,5xx) <br/> - average response duration (av) <br/> - average response duration in milliseconds (avms) <br/> - distribution of response durations in seconds within the last minute (&lt;1s,1s,2s,3s,4s,5s,&gt;5s) <br/> - distribution of response durations faster than a second within the last minute (0-49ms,50-99ms,100-499ms,500-999ms) <br/> - number of established (new) connections within the measured time (esco) <br/> - average system load (sl) <br/> - free memory (m) (not available for all platforms) <br/> - number of client ip addresses seen withn the last 600 seconds (ip) <br/> - number of different users seen withn the last 600 seconds (usr) <br/> - number of events identified by the 'E' format character <br/> - number of mod_qos events within the last minute (qV=create session, qv=VIP IP,qS=session pass, qD=access denied, qK=connection closed, qT=dynamic keep-alive, qL=request/response slow down, qs=serialized request, qA=connection abort, qU=new user tracking cookie)</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f &lt;format_string&gt;</dt> 
<dd>Defines the log data format and the positions of data elements processed by this utility. See to the 'LogFormat' directive of the httpd.conf file to see the format definitions of the servers access log data. <br/> qslog knows the following elements: <br/> I defines the client ip address (%h) <br/> R defines the request line (%r) <br/> S defines HTTP response status code (%s) <br/> B defines the transferred bytes (%b or %O) <br/> i defines the received bytes (%I) <br/> D defines the request duration in microseconds (%D) <br/> t defines the request duration in milliseconds (may be used instead of D) <br/> T defines the request duration in seconds (may be used instead of D or t) (%T) <br/> k defines the number of keepalive requests on the connection (%k) <br/> U defines the user tracking id (%{mod_qos_user_id}e) <br/> Q defines the mod_qos_ev event message (%{mod_qos_ev}e) <br/> C defines the element for the detailed log (-c option), e.g. &quot;%U&quot; <br/> s arbitrary counter to add up (sum within a minute) <br/> a arbitrary counter to build an average from (average per request) <br/> A arbitrary counter to build an average from (average per request) <br/> M arbitrary counter to measure the maximum value reached (peak) <br/> E comma separated list of event strings <br/> c content type (%{content-type}o), available in -pc mode only <br/> m request method (GET/POST) (%m), available in -pc mode only <br/> . defines an element to ignore (unknown string)  </dd> 
<dt>-o &lt;out_file&gt;</dt> 
<dd>Specifies the file to store the output to. stdout is used if this option is not defined.</dd> 
<dt>-p</dt> 
<dd>Used for post processing when reading the log data from a file (cat/pipe). qslog is started using it's offline mode (extracting the time stamps from the log lines) in order to process existing log files. The option &quot;-pc&quot; may be used alternatively if you want to gather request information per client (identified by IP address (I) or user tracking id (U) showing how many request each client has performed within the captured period of time). &quot;-pc&quot; supports the format characters IURSBTtDkMEcm. The option &quot;-pu&quot; collects statistics on a per URL level (supports format characters RSTtD). &quot;-puc&quot; is very similar to &quot;-pu&quot; but cuts the end (handler) of each URL.</dd> 
<dt>-v</dt> 
<dd>Verbose mode.</dd> 
<dt>-x [&lt;num&gt;]</dt> 
<dd>Rotates the output file once a day (move). You may specify the number of rotated files to keep. Default are 14.</dd> 
<dt>-u &lt;name&gt;</dt> 
<dd>Becomes another user, e.g. www-data.</dd> 
<dt>-m</dt> 
<dd>Calculates free system memory every minute.</dd> 
<dt>-c &lt;path&gt;</dt> 
<dd>Enables the collection of log statistics for different request types. 'path' specifies the necessary rule file. Each rule consists of a rule identifier and a regular expression to identify a request seprarated by a colon, e.g., 01:^(/a)|(/c). The regular expressions are matched against the log data element which has been identified by the 'C' format character.</dd>
</dl> <h2>VARIABLES</h2>
<p>The following environment variables are known to qslog:</p>
<dl> 
<dt>QSEVENTPATH=&lt;path&gt;</dt> 
<dd>Defines a file containing a comma or new line separated list of known event strings expected within the log filed identified by the 'E' format character.</dd> 
<dt>QSCOUNTERPATH=&lt;path&gt;</dt> 
<dd>Defines a file containing a by new line separated list of rules which reflect possible QS_ClientEventLimitCount directive settings (for simulation purpose / -pc option). The 'E' format character defines the event string in the log to match (literal string) the 'event1' and 'event2' event names against. <p>Rule syntax: &lt;name&gt;:&lt;event1&gt;-&lt;n&gt;*&lt;event2&gt;/&lt;duration&gt;=&lt;limit&gt; <br/> 'name' defines the name you have given to the rule entry and is logged along with with the number of times the 'limit' has been reached within the 'duration'. <br/> 'event1' defines the variable name (if found in 'E') to increment the counter. <br/> 'event2' defines the variable name (if found in 'E') to decrement the counter (and the parameter 'n' defines by how much). <br/> 'duration' defines the measure interval (in seconds) used for the QS_ClientEventLimitCount directive. <br/> 'limit' defines the threshold (number) defined for the QS_ClientEventLimitCount directive.</p> <p>Note: If the 'name' parameter is prefixed by 'STATUS', the rule is applied against the HTTP status code 'S' and the 'event1' string shall contain a list of relevant status codes separated by an underscore (while 'event2' is ignored).</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>Configuration using pipped logging:</p>
<p> <br/> CustomLog &quot;|/usr/bin/qslog -f ISBDQ -x -o /var/log/apache/stat.csv&quot; &quot;%h %&gt;s %b %D %{mod_qos_ev}e&quot;</p>
<p>Post processing:</p>
<p> <br/> LogFormat &quot;%t %h \&quot;%r\&quot; %&gt;s %b \&quot;%{User-Agent}i\&quot; %T&quot; <br/> cat access.log | qslog -f ..IRSB.T -o stat.csv -p</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-qsgeo/">qsgeo</a>(1), qsre(1), qsrespeed(1)</p> <h2>AUTHOR</h2>
<p>Pascal Buchbinder, http://mod-qos.sourceforge.net/</p>
