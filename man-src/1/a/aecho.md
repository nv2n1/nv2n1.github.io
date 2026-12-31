---

title: "aecho(1)"
name: "aecho"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aecho/"
description: "aecho – send AppleTalk Echo Protocol packets to network hosts"
---

<p>aecho - send AppleTalk Echo Protocol packets to network hosts</p> <h2>Synopsis</h2>
<pre><code>aecho [-c count] [address | nbpname]</code></pre><h2>Description</h2>
<p><b>aecho</b> repeatedly sends an Apple Echo Protocol (AEP) packet to the host specified by the given AppleTalk <i>address</i> or <i>nbpname</i> and reports whether a reply was received. Requests are sent at the rate of one per second.</p>
<p><i>address</i> is parsed by <b><a href="/docs/linux/man/3-atalk_aton/">atalk_aton</a></b>(3). <i>nbpname</i> is parsed by <b><a href="/docs/linux/man/3-nbp_name/">nbp_name</a></b>(3). The nbp type defaults to `<i>Workstation</i>’.</p>
<p>When <b>aecho</b> is terminated, it reports the number of packets sent, the number of responses received, and the percentage of packets lost. If any responses were received, the minimum, average, and maximum round trip times are reported.</p> <h2>Examples</h2>
<p>Check to see if a particular host is up and responding to AEP packets:</p>
<dl> 
 
<dd> <pre>example% aecho bloodsport
11 bytes from 8195.13: aep_seq=0. time=10. ms
11 bytes from 8195.13: aep_seq=1. time=10. ms
11 bytes from 8195.13: aep_seq=2. time=10. ms
11 bytes from 8195.13: aep_seq=3. time=10. ms
11 bytes from 8195.13: aep_seq=4. time=10. ms
11 bytes from 8195.13: aep_seq=5. time=9. ms
^C
----8195.13 AEP Statistics----
6 packets sent, 6 packets received, 0% packet loss
round-trip (ms)  min/avg/max = 9/9/10
</pre> </dd>
</dl> <h2>Options</h2>
<p><b>-c</b> <i>count</i></p> <p>Stop after <i>count</i> packets.</p> <h2>See Also</h2>
<p>ping(1), <a href="/docs/linux/man/3-atalk_aton/">atalk_aton</a>(3), <a href="/docs/linux/man/3-nbp_name/">nbp_name</a>(3), aep(4), <a href="/docs/linux/man/8-atalkd/">atalkd</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
