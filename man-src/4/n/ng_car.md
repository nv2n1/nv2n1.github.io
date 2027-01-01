---
title: "ng_car(4)"
name: "ng_car"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_car/"
description: "ng_car – Committed Access Rate netgraph node type"
---

<p><code>ng_car</code> – Committed Access Rate netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_car.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>car</code> node type limits traffic flowing through it using:</p>

<ul> <li>Single rate three color marker as described in RFC 2697,</li> <li>Two rate three color marker as described in RFC 2698,</li> <li>RED-like rate limit algorithm used by Cisco,</li> <li>Traffic shaping with RED.</li>
</ul> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>upper</var></dt> 
<dd>Hook leading to upper layer protocols.</dd> 
<dt><var>lower</var></dt> 
<dd>Hook leading to lower layer protocols.</dd>
</dl>
<p>Traffic flowing from <var>upper</var> to <var>lower</var> is considered <b>downstream</b> traffic. Traffic flowing from <var>lower</var> to <var>upper</var> is considered <b>upstream</b> traffic.</p> <h2>MODES OF OPERATION</h2>
<p>Each hook can operate in one of the following modes:</p>
<dl> 
<dt><code>NG_CAR_SINGLE_RATE</code></dt> 
<dd>Single rate three color marker as described in RFC 2697. Committed burst packets are counted as green, extended burst packets are counted as yellow and exceeding packets are counted as red. Committed burst getting refilled with CIR (Committed Information Rate) speed. When it is full, exceeded burst getting refilled.</dd> 
<dt><code>NG_CAR_DOUBLE_RATE</code></dt> 
<dd>Two rate three color marker as described in RFC 2698. Committed burst packets are counted as green, peak burst packets are counted as yellow and exceeding packets are counted as red. Committed burst getting refilled with CIR speed. Peak burst getting refilled with PIR (Peak Information Rate) speed at the same time.</dd> 
<dt><code>NG_CAR_RED</code></dt> 
<dd>Similar to <code>NG_CAR_SINGLE_RATE</code>, but with different understanding of extended burst. When normal burst exceeded and extended burst is used, packets are counted red with probability equal to part of extended burst consumed. Extended burst getting refilled first. When it is full, committed burst getting refilled. This behavior is similar to RED active queue management algorithm. <p>This algorithm is more polite to the TCP traffic than NG_CAR_SINGLE_RATE.</p> </dd> 
<dt><code>NG_CAR_SHAPE</code></dt> 
<dd>Committed burst packets are counted as green, exceeding packets are delayed by queue with RED management and counted as yellow. Packets dropped by queue counted as red. Queue parameters are hardcoded: length 99 packets, min_th 8 packets, max_p 100%. <p>Traffic shaping is much more polite to the TCP traffic than rate limit on links with bandwidth * delay product less than 6-8 TCP segments, but it consumes additional system resources for queue processing.</p> </dd>
</dl><p>By default, all information rates are measured in bits per second and bursts are measured in bytes. But when NG_CAR_COUNT_PACKETS option is enabled, rates are measured in packets per second and bursts are in packets.</p><h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages and the following specific messages.</p>
<dl> 
<dt><code>NGM_CAR_SET_CONF</code> (<code>setconf</code>)</dt> 
<dd>Set node configuration to the specified at <var>struct ng_car_bulkconf</var></dd> 
<dt><code>NGM_CAR_GET_CONF</code> (<code>getconf</code>)</dt> 
<dd>Return current node configuration as <var>struct ng_car_bulkconf</var> <pre>struct ng_car_hookconf {
	uint64_t cbs;		/* Committed burst size (bytes) */
	uint64_t ebs;		/* Exceeded/Peak burst size (bytes) */
	uint64_t cir;		/* Committed information rate (bits/s) */
	uint64_t pir;		/* Peak information rate (bits/s) */
	uint8_t  green_action;	/* Action for green packets */
	uint8_t  yellow_action;	/* Action for yellow packets */
	uint8_t  red_action;	/* Action for red packets */
	uint8_t  mode;		/* single/double rate, ... */
	uint8_t  opt;		/* color-aware or color-blind */
};

/* possible actions (..._action) */
enum {
    NG_CAR_ACTION_FORWARD = 1,
    NG_CAR_ACTION_DROP
};

/* operation modes (mode) */
enum {
    NG_CAR_SINGLE_RATE = 0,
    NG_CAR_DOUBLE_RATE,
    NG_CAR_RED,
    NG_CAR_SHAPE
};

/* mode options (opt) */
#define NG_CAR_COUNT_PACKETS	2

struct ng_car_bulkconf {
	struct ng_car_hookconf upstream;
	struct ng_car_hookconf downstream;
};</pre> </dd> 
<dt><code>NGM_CAR_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>Return node statistics as <var>struct ng_car_bulkstats</var> <pre>struct ng_car_hookstats {
	uint64_t passed_pkts;	/* Counter for passed packets */
	uint64_t droped_pkts;	/* Counter for dropped packets */
	uint64_t green_pkts;	/* Counter for green packets */
	uint64_t yellow_pkts;	/* Counter for yellow packets */
	uint64_t red_pkts;	/* Counter for red packets */
	uint64_t errors;	/* Counter for operation errors */
};

struct ng_car_bulkstats {
	struct ng_car_hookstats upstream;
	struct ng_car_hookstats downstream;
};</pre> </dd> 
<dt><code>NGM_CAR_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>Clear node statistics.</dd> 
<dt><code>NGM_CAR_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>Atomically return and clear node statistics.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>EXAMPLES</h2>
<p>Limit outgoing data rate over fxp0 Ethernet interface to 20Mbit/s and incoming packet rate to 5000pps.</p> <pre>/usr/sbin/ngctl -f- &lt;&lt;-SEQ
	mkpeer fxp0: car lower lower
	name fxp0:lower fxp0_car
	connect fxp0: fxp0_car: upper upper
	msg fxp0_car: setconf { downstream={ cir=20000000 cbs=2500000 ebs=2500000 greenAction=1 yellowAction=1 redAction=2 mode=2 } upstream={ cir=5000 cbs=100 ebs=100 greenAction=1 yellowAction=1 redAction=2 mode=2 opt=2 } }
SEQ</pre> <h2>SEE ALSO</h2>
<p>netgraph(4), ngctl(8)</p>
<p><cite>J. Heinanen, A Single Rate Three Color Marker, RFC 2697.</cite></p>
<p><cite>J. Heinanen, A Two Rate Three Color Marker, RFC 2698.</cite></p> <h2>AUTHORS</h2>
<p>Nuno Antunes &lt;<a href="mailto:nuno.antunes@gmail.com">nuno.antunes@gmail.com</a>&gt; <br/> Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>At this moment only DROP and FORWARD actions are implemented.</p>
