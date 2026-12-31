---

title: "httping(1)"
name: "httping"
section: "1"
letter: "h"
url: "/docs/linux/man/1-httping/"
description: "httping – measure the latency and throughput of a webserver"
---

<p>httping – measure the latency and throughput of a webserver</p> <h2>SYNOPSIS</h2>
<p>httping [options]</p><p>options: [-g url] [-h hostname] [-p portnumber] [-x proxyhost:port] [-c count] [-i interval] [-t timeout] [-s] [-G] [-b] [-L xferlimit] [-X] [-l] [-z] [-f] [-m] [-o rc,...] [-e string] [-I useragent string] [-R referer string] [-r] [-n warn,crit] [-N mode] [-q] [-V]</p><h2>DESCRIPTION</h2>
<p>The program <b>httping</b> lets you measure the latency of a webserver. Since version 1.0.6 also the throughput can be measured.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-5</b></dt> 
<dd>The proxy server selected is a SOCKS5 server.</dd> 
<dt><b>-6</b></dt> 
<dd>Enable IPv6 mode. Default is IPv4.</dd> 
<dt><b>-a</b></dt> 
<dd>Audible ping</dd> 
<dt><b>-b</b></dt> 
<dd>Use this switch together with '-G'. When this option is used, the transferspeed (in KB/s) is shown.</dd> 
<dt><b>-B</b></dt> 
<dd>Use this switch together with '-G'. Ask the HTTP server to compress the returned data: this will reduce the influence of the bandwidth of your connection while increasing the influence of the processorpower of the HTTP server.</dd> 
<dt><b>-c count</b></dt> 
<dd>How many probes to send before exiting.</dd> 
<dt><b>-D</b></dt> 
<dd>Do not draw graphs in ncurses mode (-K).</dd> 
<dt><b>-e str</b></dt> 
<dd>When the status-code differs from the ones selected with '-o', the given string is displayed.</dd> 
<dt><b>-E</b></dt> 
<dd>Retrieve proxy settings from environment variables ('http_proxy' and 'https_proxy').</dd> 
<dt><b>-F</b></dt> 
<dd>Attempt TCP Fast Open while trying to connect to a server (for Linux, version 3.7 onwards of the kernel)</dd> 
<dt><b>-f</b></dt> 
<dd>Flood ping: do not sit idle between each ping but ping as fast as the computer and network allow you to.</dd> 
<dt><b>-G</b></dt> 
<dd>Do a GET request instead of a HEAD request: this means that also the complete page/file must be transferred. Note that in this case you're no longer measuring the latency!</dd> 
<dt><b>-g url</b></dt> 
<dd>This selects the url to probe. E.g.: http://localhost/</dd> 
<dt><b>-h hostname</b></dt> 
<dd>Instead of '-g' one can also set a hostname to probe with -h: -h localhost</dd> 
<dt><b>-I str</b></dt> 
<dd>UserAgent-string to send to the webserver (instead of 'HTTPing &lt;version&gt;').</dd> 
<dt><b>-i interval</b></dt> 
<dd>How many seconds to sleep between every probe sent.</dd> 
<dt><b>-K</b></dt> 
<dd>Enable ncurses user interface.</dd> 
<dt><b>-L x</b></dt> 
<dd>Use this switch together with '-G'. Limit the amount of data transferred to 'x'. Note that this only affects the content of the page/file and not the headerdata.</dd> 
<dt><b>-l</b></dt> 
<dd>Connect using SSL: for this to work you need to give a 'https'-url or a 443 portnumber.</dd> 
<dt><b>-m</b></dt> 
<dd>Show machine readable output (also check '-o' and '-e').</dd> 
<dt><b>-N x</b></dt> 
<dd>Switches HTTPing to Nagios-plugin mode 2: return 0 when everything is fine, 'x' when anything fails. E.g.: 1 =&gt; Nagios warning state, 2 =&gt; Nagios critical state.</dd> 
<dt><b>-n warn,crit</b></dt> 
<dd>Switches HTTPing to Nagios-plugin mode 1: return exitcode '1' when the average response time is bigger then 'warn', return exitcode '2' when the the average response time is bigger then 'crit'. In all other cases return exitcode '0'.</dd> 
<dt><b>-o x,x,...</b></dt> 
<dd>This selects the HTTP status-codes which are regarded as an OK-state (only with '-m').</dd> 
<dt><b>-p portnumber</b></dt> 
<dd>-p can be used together with -h. -p selects the portnumber to probe.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet, only return an exit-code.</dd> 
<dt><b>-R str</b></dt> 
<dd>Referer-string to send to the webserver.</dd> 
<dt><b>-Q</b></dt> 
<dd>Use a persistent connection, i.e. reuse the same TCP connection for multiple HTTP requests. Usually possible when 'Connection: Keep-Alive' is sent by server. Adds a 'C' to the output if httping had to reconnect.</dd> 
<dt><b>-r</b></dt> 
<dd>Only resolve the hostname once: this takes the resolving out of the loop so that the latency of the DNS is not measured. Also useful when you want to measure only 1 webserver while the DNS returns a different ip-address for each resolve ('roundrobin').</dd> 
<dt><b>-S</b></dt> 
<dd>Split measured latency in time to connect and time to exchange a request with the HTTP server. Split are returned in the following order: Resolve, Connect, Send, Receive, Disconnect.</dd> 
<dt><b>-s</b></dt> 
<dd>When a successfull transaction was done, show the HTTP statuscode (200, 404, etc.).</dd> 
<dt><b>-T x</b></dt> 
<dd>Read the password for website authentication from file 'x' (instead of entering it on the command line).</dd> 
<dt><b>-t timeout</b></dt> 
<dd>How long to wait for answer from the other side.</dd> 
<dt><b>-U</b></dt> 
<dd>Enable authentication against website. Set username with -U, set password with -P (or -T to read the password from a file).</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity mode. To show standard deviation and dates in output.</dd> 
<dt><b>-W</b></dt> 
<dd>Do not abort program if resolving fails.</dd> 
<dt><b>-X</b></dt> 
<dd>Use this switch together with '-G'. For each &quot;ping&quot; show the amount of data transferred (excluding the headers).</dd> 
<dt><b>-x proxyhost[:port]</b></dt> 
<dd>Probe using a proxyserver. Note that you're also measuring the latency of the proxyserver!</dd> 
<dt><b>-Y</b></dt> 
<dd>Enable colors</dd> 
<dt><b>-z</b></dt> 
<dd>When connecting using SSL, display the fingerprint of the X509 certificate(s) of the peer.</dd> 
<dt><b>--abbreviate</b></dt> 
<dd>Abbreviate values bigger than thousand, million, billion, etc.</dd> 
<dt><b>--adaptive-interval or --ai</b></dt> 
<dd>(Try to) ping on the same interval. E.g. if interval is set to 1.0 seconds and ping a ping t[n] occurs at 500s with duration 250ms, then the next ping (t[n+1]) will happen at 501 seconds and not at 501.25 seconds. Of course when the ping duration is &gt; bigger than the interval, a ping will be &quot;skipped&quot; (not literally: the sequence number will continue) and t[n+1] will then be e.g. 502s instead of the expected 501s. This is useful for example in the ncurses output mode where an fft is calculated over the ping times.</dd> 
<dt><b>--aggregates x[,y[,z[,etc.]]]</b></dt> 
<dd>Show aggregates every x[/y[/z[/etc]]] seconds.</dd> 
<dt><b>--divert-connect x</b></dt> 
<dd>Ignore the hostname in the URL and connect to 'x' instead. The given URL will be requested at 'x'.</dd> 
<dt><b>--draw-phase</b></dt> 
<dd>Not only draw the magnitude of the fourier transform, draw the phase as well.</dd> 
<dt><b>--graph-limit x</b></dt> 
<dd>If values measured are bigger than x, then they're limitted to x.</dd> 
<dt><b>--header x</b></dt> 
<dd>Add an additional request-header 'x'.</dd> 
<dt><b>--keep-cookies</b></dt> 
<dd>When the server sends a cookie, it will be returned in the next request.</dd> 
<dt><b>--max-mtu x</b></dt> 
<dd>Maximum MTU to use. Cannot be larger than network interface MTU.</dd> 
<dt><b>--median</b></dt> 
<dd>Calculate median.</dd> 
<dt><b>--no-host-header</b></dt> 
<dd>Do not put a &quot;Host:&quot;-header in the request header.</dd> 
<dt><b>--no-tcp-nodelay</b></dt> 
<dd>Do not disable &quot;tcp delay&quot; (Naggle).</dd> 
<dt><b>--priority x</b></dt> 
<dd>Set priority of packets.</dd> 
<dt><b>--tos x</b></dt> 
<dd>Set type of service.</dd> 
<dt><b>--proxy-user x</b></dt> 
<dd>Use username 'x' to authenticate against proxy (http/socks5) server (optional).</dd> 
<dt><b>--proxy-password x</b></dt> 
<dd>Use password 'x' to authenticate against proxy (http/socks5) server (optional).</dd> 
<dt><b>--proxy-password-file x</b></dt> 
<dd>Read password from file 'x' to authenticate against proxy (http/socks5) server (optional).</dd> 
<dt><b>--recv-buffer x</b></dt> 
<dd>Set the size of the receive buffer (in bytes).</dd> 
<dt><b>--slow-log x</b></dt> 
<dd>When the duration is x or more, show ping line in the slow log window (the middle window).</dd> 
<dt><b>--threshold-red x</b></dt> 
<dd>If the measured threshold is higher than x (and -Y is given), then the shown value is colored red. If you also use --threshold-yellow, then this value must be bigger.</dd> 
<dt><b>--threshold-yellow x</b></dt> 
<dd>If the measured threshold is higher than x (and -Y is given), then the shown value is colored yellow.</dd> 
<dt><b>--threshold-show x</b></dt> 
<dd>If the measured threshold is higher than x, then the result is shown (default is show always). The value x is in ms.</dd> 
<dt><b>--timestamp or --ts</b></dt> 
<dd>Put a timestamp before the result-lines. Use -v to also show a date.</dd> 
<dt><b>--tx-buffer x</b></dt> 
<dd>Set the size of the transmit buffer (in bytes).</dd> 
<dt><b>-V</b></dt> 
<dd>Show the version and exit.  </dd>
</dl> <h2>OUTPUT</h2>
<p>In split mode (-S) something like &quot;time=0.08+24.09+23.17+15.64+0.02=62.98 ms&quot; is shown. The first value is the time it took to resolve the hostname (or 'n/a' if it did not resolve in this iteration, e.g. in &quot;resolve once&quot; (-r) mode), then the time it took to connect (or -1 for example in persistent connection (-Q, HTTP v1.1), after that the time it took to put the request on the wire, then the time it took for the HTTP server to process the request and send it back and lastly the time it took to close the connection.</p>
 <h2>GRAPH</h2>
<p>The graph in the ncurses uses colors to encode a meaning. Green: value is less than 1 block. Red: the value did not fit in the graph. Blue: the value was limitted by --graph-limit. Cyan: no measurement for that point in time.</p>
 <h2>KEYS</h2>
<p>Press &lt;CTRL&gt; + &lt;c&gt; to exit the program. It will display a summary of what was measured. In the ncurses gui, press &lt;CTRL&gt; + &lt;l&gt; to forcibly redraw the screen. Press 'H' to halt the graphs (and again to continue). Press 'q' to stop the program (&lt;CTRL&gt; + &lt;c&gt; will work too).</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>httping -g http://localhost/</b></dt> 
<dd>Ping the webserver on host 'localhost'.</dd> 
<dt><b>httping -h localhost -p 1000</b></dt> 
<dd>Ping the webserver on host 'localhost' and portnumber 1000.</dd> 
<dt><b>httping -l -g https://localhost/</b></dt> 
<dd>Ping the webserver on host 'localhost' using an SSL connection.</dd> 
<dt><b>httping -g http://localhost/ -U username -P password</b></dt> 
<dd>Ping the webserver on host 'localhost' using the Basic HTTP Authentication.</dd>
</dl> <h2>BUGS</h2>
<p>None. This program is totally bug-free.</p>
 <h2>SEE ALSO</h2>
<p><b>http://www.vanheusden.com/httping/</b></p>
 <h2>NOTES</h2>
<p>This page describes <b>httping</b> as found in the httping-2.3 package; other versions may differ slightly. Please mail corrections and additions to mail@vanheusden.com. Report bugs in the program to mail@vanheusden.com.</p>
