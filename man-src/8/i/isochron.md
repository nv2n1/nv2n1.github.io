---
title: "isochron(8)"
name: "isochron"
section: "8"
letter: "i"
url: "/docs/linux/man/8-isochron/"
description: "isochron – Time sensitive network testing tool"
---

<p>isochron – Time sensitive network testing tool</p> <h2>SYNOPSIS</h2>
<p>isochron VERB [OPTIONS]</p><p>VERB := { daemon | orchestrate | send | rcv | report }</p><h2>DESCRIPTION</h2>
<p>The isochron is a Linux user space application for testing timing characteristics of endpoints and bridges in Ethernet networks.</p>
<p>The tool works by sending network packets between one instance of the program (the sender) and another (the receiver) and taking timestamps at various points along the way. The receiver has a second network socket through which it transmits its collected timestamps back towards the sender. The sender aggregates all timestamps and optionally records them to a file which can be queried at a later time.</p>
<p>Timestamps are taken in 4 different time bases which must be in sync with one another:</p>
<dl> 
<dt>•</dt> 
<dd>Software timestamping using the sender’s system clock</dd> 
<dt>•</dt> 
<dd>Hardware timestamping inside the sender’s NIC</dd> 
<dt>•</dt> 
<dd>Hardware timestamping inside the receiver’s NIC</dd> 
<dt>•</dt> 
<dd>Software timestamping using the receiver’s system clock</dd>
</dl>
<p>To ensure that direct comparison between timestamps from different time bases is possible, the program monitors the synchronization status of external programs like ptp4l (which synchronizes a local NIC to a remote NIC) and phc2sys (which synchronizes the system clock to a local NIC) from the linuxptp project.</p>
<p>Isochron (isochronous traffic == running at equal intervals) is intended to be used in conjunction with Time Sensitive Networking equipment as defined by IEEE 802.1 and IEEE 802.3. The measurements can be used for profiling the software latency of the endpoints or the forwarding latency of switches.</p>
<p>The isochron program, in both the sender and the receiver role, requires a network card with the ability to perform hardware timestamping of any packet, since the isochron test packets are not PTP event messages.</p>
<p>If used in a time sensitive network, isochron expects to be the exclusive owner of a traffic class, and it must be informed of that that traffic class’ time slot length and offset within the global schedule.</p>
<p>Below is an example where isochron uses priority 5, ptp4l uses priority 7, these two traffic classes have media reservations using a time-aware shaper, and the other applications are classified as best-effort and go towards their own time slot.</p>
<dl> 
 
<dd> <pre> base-time                         base-time + cycle-time
|---------------------------------|---------------------------------|
Ethernet media reservation:
|xxxxxxxxxxxxxxxxxxxxxxx|---------|xxxxxxxxxxxxxxxxxxxxxxx|---------| tc012346
 &lt;---------------------&gt;           &lt;---------------------&gt;
 best effort                       best effort
|-----------------------|xxxx|----|-----------------------|xxxx|----| tc5
                         &lt;--&gt;                              &lt;--&gt;
                       isochron                          isochron
|----------------------------|xxxx|----------------------------|xxxx| tc7
                              &lt;--&gt;                              &lt;--&gt;
                              ptp4l                             ptp4l
    </pre> </dd>
</dl>
<p>Focusing on a single time slot (isochron’s traffic class 5), the diagram below overlaps a few timelines in order to detail how isochron interprets the command line arguments and how the time is spent:</p>
<dl> 
 
<dd> <pre>cycle (N - 1)                     cycle N               cycle (N + 1)
base-time - cycle-time            base-time    base-time + cycle-time
|                                 |                                 |
| Media reservation               |                                 |
| for isochron                    |                                 |
v                                 v                                 v
|-----------------------|xxxx|----|-----------------------|xxxx|----|--&gt;
|                window T0   T1   |                window T2   T3   |
|                 size  &lt;----&gt;    |                 size  &lt;----&gt;    |
|                                 |                                 |
| The shift time specifies        |                                 |
| the offset of the time slot     |         shift-time (H)          |
| from the beginning of the cycle |----------------------&gt;|         |
|                                 |                       |         |
|-----------------------|xxxx|----|-----------------------|xxxx|----|--&gt;
|                                 |                                 |
| The advance time specifies      |                                 |
| how much in advance of the      |       advance-time (A)          |
| deadline to wake up        |&lt;---------------------------|         |
|                            |    |                       |         |
|-----------------------|xxxx|----|-----------------------|xxxx|----|--&gt;
|                                 |                                 |
| isochron schedules a wakeup     |                                 |
| at application base time b and  |                                 |
| actually wakes up at time w     |                                 |
|                                 |                                 |
|----------------------------|xxxxxxx|------------------------------|--&gt;
|                            b    |  w                              |
|                                 |                                 |
| The time spent by isochron from |                                 |
| wakeup until it enqueues a      |                                 |
| packet is negligible and not    |                                 |
| measured. The next timestamp    |                                 |
| is the pre-qdisc software       |                                 |
| TX timestamp (s).               |                                 |
|                                 |                                 |
|---------------------------------|--|xxxxx|------------------------|--&gt;
|                                 |  w     s                        |
| isochron requests the NIC       |                                 |
| driver to take a software TX    |                                 |
| timestamp (t).                  |                                 |
|                                 |                                 |
|---------------------------------|--------|xxxxx|------------------|--&gt;
|                                 |        s     t                  |
| isochron requests the NIC       |                                 |
| driver to take a hardware TX    |                                 |
| timestamp (T).                  |                                 |
| There are multiple cases.       |                                 |
|                                 |                                 |
| If no TSN qdisc is used, the    |                                 |
| packet is transmitted right     |                                 |
| away, earlier than the          |                                 |
| scheduled TX time if all        |                                 |
| is well.                        |                                 |
|                                 |                       T2   T3   |
|---------------------------------|-----------------------|xxxx|----|--&gt;
|---------------------------------|--------------|xxxxx|------------|--&gt;
|                                 |              t     T            |
| If tc-taprio is used, the       |                                 |
| packet is transmitted as soon   |                                 |
| as the MAC gate opens (which    |                                 |
| may be a few hundred ns later   |                                 |
| than the scheduled TX time).    |                                 |
|                                 |                       T2   T3   |
|---------------------------------|-----------------------|xxxx|----|--&gt;
|---------------------------------|--------------|xxxxxxxxx|--------|--&gt;
|                                 |              t         T ~= S   |
| If tc-etf is used, the          |                                 |
| packet is transmitted according |                                 |
| to the specified SO_TXTIME cmsg |                                 |
| cmsg, and there is no MAC gate  |                                 |
| open/close event per se.        |                                 |
|                                 |                                 |
|---------------------------------|--------------|xxxxxxxxx|--------|--&gt;
|                                 |              t         T ~= S   |
T0, T2: MAC gate open events for cyclic scheduled traffic
T1, T3: MAC gate close events
    </pre> </dd>
</dl>
<p>When a regular qdisc is used, the deadline which needs to be satisfied by isochron is (T &lt; S).</p>
<p>When the tc-taprio qdisc is used, the deadline is (t &lt; T2).</p>
<p>When the tc-etf qdisc is used, the deadline is (s + delta &lt; S), where delta is the “fudge factor” of the tc-etf qdisc.</p> <h2>BUGS</h2>
<p>Versions starting with 0.x should be expected to be unstable, and not necessarily maintain binary compatibility on the network (between sender and receiver) or on the filesystem (the format of the report file). When using an unstable version, it is expected that the producer and the consumer of the data are running the same version of isochron.</p> <h2>AUTHOR</h2>
<p>isochron was written by Vladimir Oltean <a href="mailto:vladimir.oltean@nxp.com">vladimir.oltean@nxp.com</a></p> <h2>SEE ALSO</h2>
<p>isochron-daemon(8) isochron-orchestrate(1) isochron-send(8) isochron-rcv(8) isochron-report(1) taprio(8) etf(8)</p> <h2>COMMENTS</h2>
<p>This man page was written using <a href="http://pandoc.org/">pandoc</a> by the same author.</p>
