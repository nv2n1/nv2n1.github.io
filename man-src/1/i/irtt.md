---
title: "irtt(1)"
name: "irtt"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irtt/"
description: "irtt – Isochronous Round-Trip Time"
---

<p>irtt – Isochronous Round-Trip Time</p> <h2>SYNOPSIS</h2>
<p>irtt command [args]</p><p>irtt help command</p><h2>DESCRIPTION</h2>
<p>IRTT measures round-trip time and other latency related metrics using UDP packets sent on a fixed period, and produces both text and JSON output.</p> <h2>COMMANDS</h2>
<dl> 
<dt><i>client</i></dt> 
<dd>runs the client</dd> 
<dt><i>server</i></dt> 
<dd>runs the server</dd> 
<dt><i>bench</i></dt> 
<dd>runs HMAC and fill benchmarks</dd> 
<dt><i>clock</i></dt> 
<dd>runs wall vs monotonic clock test</dd> 
<dt><i>sleep</i></dt> 
<dd>runs sleep accuracy test</dd> 
<dt><i>version</i></dt> 
<dd>shows the version</dd>
</dl> <h2>EXAMPLES</h2>
<p>After installing IRTT, start a server:</p>
<dl> 
 
<dd> <pre>$ irtt server
IRTT server starting...
[ListenerStart] starting IPv6 listener on [::]:2112
[ListenerStart] starting IPv4 listener on 0.0.0.0:2112
    </pre> </dd>
</dl>
<p>While that’s running, run a client. If no options are supplied, it will send a request once per second, like ping. Here we simulate a one minute G.711 VoIP conversation by using an interval of 20ms and randomly filled payloads of 172 bytes:</p>
<dl> 
 
<dd> <pre>$ irtt client -i 20ms -l 172 -d 1m --fill=rand --sfill=rand -q 192.168.100.10
[Connecting] connecting to 192.168.100.10
[Connected] connected to 192.168.100.10:2112
                         Min     Mean   Median      Max  Stddev
                         ---     ----   ------      ---  ------
                RTT  11.93ms  20.88ms   19.2ms  80.49ms  7.02ms
         send delay   4.99ms  12.21ms  10.83ms  50.45ms  5.73ms
      receive delay   6.38ms   8.66ms   7.86ms  69.11ms  2.89ms
                                                               
      IPDV (jitter)    782ns   4.53ms   3.39ms  64.66ms   4.2ms
          send IPDV    256ns   3.99ms   2.98ms  35.28ms  3.69ms
       receive IPDV    896ns   1.78ms    966µs  62.28ms  2.86ms
                                                               
     send call time   56.5µs   82.8µs           18.99ms   348µs
        timer error       0s   21.7µs           19.05ms   356µs
  server proc. time   23.9µs   26.9µs             141µs  11.2µs
                duration: 1m0s (wait 241.5ms)
   packets sent/received: 2996/2979 (0.57% loss)
 server packets received: 2980/2996 (0.53%/0.03% loss up/down)
     bytes sent/received: 515312/512388
       send/receive rate: 68.7 Kbps / 68.4 Kbps
           packet length: 172 bytes
             timer stats: 4/3000 (0.13%) missed, 0.11% error
    </pre> </dd>
</dl>
<p>In the results above, the client and server are located at two different sites, around 50km from one another, each of which connects to the Internet via point-to-point WiFi. The client is 3km NLOS through trees located near its transmitter, which is likely the reason for the higher upstream packet loss, mean send delay and IPDV.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Windows is unable to set DSCP values for IPv6.</dd> 
<dt>•</dt> 
<dd>Windows is unable to set the source IP address, so --set-src-ip may not be used on the server.</dd>
</dl> <h2>LIMITATIONS</h2> <p>“It is the limitations of software that give it life.”</p>
<dl> 
 
<dd> <pre>-Me, justifying my limitations
    </pre> </dd>
</dl> <h3>Isochronous (fixed period) send schedule</h3>
<p>Currently, IRTT only sends packets on a fixed period, foregoing the ability to simulate arbitrary traffic. Accepting this limitation offers some benefits:</p>
<dl> 
<dt>•</dt> 
<dd>It’s easy to implement</dd> 
<dt>•</dt> 
<dd>It’s easy to calculate how many packets and how much data will be sent in a given time</dd> 
<dt>•</dt> 
<dd>It simplifies timer error compensation</dd>
</dl>
<p>Also, isochronous packets are commonly seen in VoIP, games and some streaming media, so it already simulates an array of common types of traffic.</p> <h3>Fixed packet lengths for a given test</h3>
<p>Packet lengths are fixed for the duration of the test. While this may not be an accurate simulation of some types of traffic, it means that IPDV measurements are accurate, where they wouldn’t be in any other case.</p> <h3>Stateful protocol</h3>
<p>There are numerous benefits to stateless protocols, particularly for developers and data centers, including simplified server design, horizontal scalabity, and easily implemented zero-downtime restarts. However, in this case, a stateful protocol provides important benefits to the user, including:</p>
<dl> 
<dt>•</dt> 
<dd>Smaller packet sizes (a design goal) as context does not need to be included in every request</dd> 
<dt>•</dt> 
<dd>More accurate measurement of upstream vs downstream packet loss (this gets worse in a stateless protocol as RTT approaches the test duration, complicating interplanetary tests!)</dd> 
<dt>•</dt> 
<dd>More accurate rate and test duration limiting on the server</dd>
</dl> <h3>In-memory results storage</h3>
<p>Results for each round-trip are stored in memory as the test is being run. Each result takes 72 bytes in memory (8 64-bit timestamps and a 64-bit server received packet window), so this limits the effective duration of the test, especially at very small send intervals. However, the advantages are:</p>
<dl> 
<dt>•</dt> 
<dd>It’s easier to perform statistical analysis (like calculation of the median) on fixed arrays than on running data values</dd> 
<dt>•</dt> 
<dd>We don’t need to either send client timestamps to the server, or maintain a local running window of sent packet info, because they’re all in memory, no matter when server replies come back</dd> 
<dt>•</dt> 
<dd>Not accessing the disk during the test to write test output prevents inadvertently affecting the results</dd> 
<dt>•</dt> 
<dd>It simplifies the API</dd>
</dl>
<p>As a consequence of storing results in memory, packet sequence numbers are fixed at 32-bits. If all 2^32 sequence numbers were used, the results would require over 300 Gb of virtual memory to record while the test is running. That is why 64-bit sequence numbers are currently unnecessary.</p> <h3>64-bit received window</h3>
<p>In order to determine per-packet differentiation between upstream and downstream loss, a 64-bit “received window” may be returned with each packet that contains the receipt status of the previous 64 packets. This can be enabled using --stats=window/both with the irtt client. Its limited width and simple bitmap format lead to some caveats:</p>
<dl> 
<dt>•</dt> 
<dd>Per-packet differentiation is not available (for any intervening packets) if greater than 64 packets are lost in succession. These packets will be marked with the generic Lost.</dd> 
<dt>•</dt> 
<dd>While any packet marked LostDown is guaranteed to be marked properly, there is no confirmation of receipt of the receive window from the client to the server, so packets may sometimes be erroneously marked LostUp, for example, if they arrive late to the server and slide out of the received window before they can be confirmed to the client, or if the received window is lost on its way to the client and not amended by a later packet’s received window.</dd>
</dl>
<p>There are many ways that this simple approach could be improved, such as by:</p>
<dl> 
<dt>•</dt> 
<dd>Allowing a wider window</dd> 
<dt>•</dt> 
<dd>Encoding receipt seqnos in a more intelligent way to allow a wider seqno range</dd> 
<dt>•</dt> 
<dd>Sending confirmation of window receipt from the client to the server and re-sending unreceived windows</dd>
</dl>
<p>However, the current strategy means that a good approximation of per-packet loss results can be obtained with only 8 additional bytes in each packet. It also requires very little computational time on the server, and almost all computation on the client occurs during results generation, after the test is complete. It isn’t as accurate with late (out-of-order) upstream packets or with long sequences of lost packets, but high loss or high numbers of late packets typically indicate more severe network conditions that should be corrected first anyway, perhaps before per-packet results matter. Note that in case of very high packet loss, the <b>total</b> number of packets received by the server but not returned to the client (which can be obtained using --stats=count) will still be correct, which will still provide an accurate <b>average</b> loss percentage in each direction over the course of the test.</p> <h3>Use of Go</h3>
<p>IRTT is written in Go. That carries with it:</p>
<dl> 
<dt>•</dt> 
<dd>Non-negligible system call overhead</dd> 
<dt>•</dt> 
<dd>A larger executable size than with C</dd> 
<dt>•</dt> 
<dd>Somewhat slower execution speed than C (although not that much slower (https://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=go&amp;lang2=gcc))</dd>
</dl>
<p>However, Go also has characteristics that make it a good fit for this application:</p>
<dl> 
<dt>•</dt> 
<dd>Go’s target is network and server applications, with a focus on simplicity, reliability and efficiency, which is appropriate for IRTT</dd> 
<dt>•</dt> 
<dd>Memory footprint tends to be significantly lower than with some interpreted languages</dd> 
<dt>•</dt> 
<dd>It’s easy to support a broad array of hardware and OS combinations</dd>
</dl> <h2>SEE ALSO</h2>
<p>irtt-client(1), irtt-server(1)</p>
<p>IRTT GitHub repository (https://github.com/heistp/irtt/)</p> <h2>AUTHOR</h2>
<p>Pete Heist &lt;pete@heistp.net&gt;</p>
<p>Many thanks to both Toke Høiland-Jørgensen and Dave Täht from the Bufferbloat project (https://www.bufferbloat.net/) for their valuable advice. Any problems in design or implementation are entirely my own.</p> <h2>HISTORY</h2>
<p>IRTT was originally written to improve the latency and packet loss measurements for the excellent Flent (https://flent.org) tool. Flent was developed by and for the Bufferbloat (https://www.bufferbloat.net/projects/) project, which aims to reduce “chaotic and laggy network performance,” making this project valuable to anyone who values their time and sanity while using the Internet.</p>
