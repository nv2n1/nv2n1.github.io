---
title: "wirefilter(1)"
name: "wirefilter"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wirefilter/"
description: "wirefilter – Wire packet filter for Virtual Distributed Ethernet"
---

<p>wirefilter – Wire packet filter for Virtual Distributed Ethernet</p> <h2>SYNOPSIS</h2>
<p>wirefilter</p><p>[-f rcfile] [-l loss] [-l lostburst] [-d delay] [-D dup] [-b bandwidth] [-s interface_speed] [-c channel_bufsize] [-n noise_factor] [-m mtu_size] [-M mgmt socket] [-v vde_plug1:vde_plug2] [--daemon] [--pidfile pidfile_path] [--blink blink] [--blinkid blink_identifier] [-N]</p><h2>DESCRIPTION</h2>
<p>A <b>wirefilter</b> is able to emulate delays and packet loss on virtual wires. e.g.:</p>
<p><b>dpipe vde_plug /tmp/s1 = wirefilter -l 10 = vde_plug /tmp/s2</b></p>
<p>creates a wire between two vde_switches (with sockets /tmp/s1 and /tmp/s2 respectively). This cable looses 10% of the packets in each direction.</p>
<p>The same cable can be created using:</p>
<p><b>wirefilter -v /tmp/s1:/tmp/s2 -l 10</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f <i>rcfile</i></b></dt> 
<dd>use a startup configuration file. It is useful for complex defitions such as those for the Markov mode (see below). The startup configuration file has the same syntax of the management interface, in other word it is a script of management commands executed before the first packet is forwarded.</dd> 
<dt><b>-l <i>loss</i></b></dt> 
<dd>percentage of loss as a floating point number. It is possible to specify different loss percentage for the two channels: LR20.5 means 20.5% of packet flowing left to right are lost, RL10 means 10% from right to left.</dd> 
<dt><b>-L <i>lostburst</i></b></dt> 
<dd>when this is not zero, wirefilter uses the Gilbert model for bursty errors. This is the mean length of lost packet bursts. (it is a two state Markov chain: the probability to exit from the faulty state is <i>1/lostburst</i>, the probability to enter the faulty state is <i>loss/(lostburst-(1-loss))</i>. The loss rate converges to the value <i>loss</i>.</dd> 
<dt><b>-d <i>delay</i></b></dt> 
<dd>Extra delay (in milliseconds). This delay is added to the real communication delay. Packets are temporarily stored and resent after the delay. It is possible to specify different values for LR and RL like in the previous option. When the delay is specified as two numbers with a + in between, the first is the standard delay and the second is a random variation. 1000+500 means that the delay can be randomly chosen between half second and 1.5 seconds. It is possible to add 'U' or 'N' at the end. 1000+500U means that the dealys are uniformly distributed, 1000+500N means that the delays follow a Gaussian normal distribution (more than 98% of the values are inside the limits).</dd> 
<dt><b>-D <i>dup</i></b></dt> 
<dd>percentage of dup packet. It has the same syntax of -l. Do not use dup factor 100% because it means that each packet is sent infinite times.</dd> 
<dt><b>-b <i>bandwidth</i></b></dt> 
<dd>Channel bandwidth in Bytes/sec. It has the same syntax of -d. It is also possible to use suffixes K,M,G to abbreviate 2^10, 2^20, 2^30. 128K means 128KBytes/sec. 128+64K means 64i to 196KBytes/sec. Sender is not prevented from sending packets, delivery is delayed to limit the bandwidth to the desired value. (Like a bottleneck along the path) U and N after the values (e.g. 128+64KN) set the statistic distribution to use (uniform or normal).</dd> 
<dt><b>-s <i>speed</i></b></dt> 
<dd>Interface speed in Bytes/sec. It has the same syntax of -b. Input is blocked for the tramission time of the packet, thus the sender is prevented from sending too fast.</dd> 
<dt><b>-c <i>channel_bufsize</i></b></dt> 
<dd>Channel buffer size (in Bytes): maximum size of the packet queue. Exceeding packets are discarded.</dd> 
<dt><b>-n <i>noise factor</i></b></dt> 
<dd>Number of bits damaged/one megabyte.</dd> 
<dt><b>-m <i>mtu size</i></b></dt> 
<dd>Packets longer than mtu_size are discarded.</dd> 
<dt><b>-N</b></dt> 
<dd>nofifo. with -N packets can be reordered.</dd> 
<dt><b>-M <i>mgmt socket</i></b></dt> 
<dd>the unix socket where the parameters (loss percentage, delay etc) can be checked and changed runtime. unixterm(1) can be used as a remote terminal for wirefilter.</dd> 
<dt><b>-v <i>vde_plug1:vde_plug2</i></b></dt> 
<dd>If this option is used, the two local vde_plugs (vde_plug1 and vde_plug2) will be connected each other instead of stdin/stdout, using the libvdeplug libraries. This option activates an interactive management session on console (stdin/stdout).</dd> 
<dt><b>--mgmtmode <i>mode</i></b></dt> 
<dd>this option sets the access mode of the mgmt socket. The command syntax is quite simple. <b>help</b> provides the list of commands. It is possible to load a script file using the <b>load</b> management command.</dd> 
<dt><b>--daemon<b></b></b></dt> 
<dd>wirefilter becomes a daemon</dd> 
<dt><b>--pidfile <i>pathnamefP</i></b></dt> 
<dd>wirefilter saves its pid into the file.</dd> 
<dt><b>--blinkid <i>name</i></b></dt> 
<dd>This option defines the id sent for each packet to the blink server (see the --blink option below). The stardard identifier for a wirefilter is the process pid.</dd> 
<dt><b>--blink <i>socket</i></b></dt> 
<dd>wirefilter sends a log message to the specified PF_UNIX/DATAGRAM socket for each packet sent. Each packet has the format: id direction length. e.g:  <pre>6768 LR 44
6768 LR 44
6768 RL 100
6768 LR 100
6768 LR 44</pre>  </dd>
</dl> <h2>Markov mode</h2>
<p>wirefilter provides also a more complex set of parameters using a Markov chain to emulate different states of the link and the tranistions between states. Each state is represented by a node. Markov chain parameters can be set with management commands or rc files only. In fact, due to the large number of parameters the command line would have been unreadable.</p>
<dl> 
<dt><b>markov-numnodes <i>n</i></b></dt> 
<dd>defines the number of different states. All the parameters of the connection can be defined node by node. Nodes are numbered starting from zero (to n-1). e.g.:  <pre>delay 100+10N[4]
loss 10[2]</pre> <p>these command define a delay of 90-110 ms (normal distribution) for the node number 4 and a 10 loss for the node 2. It is possible to resize the Markov chain at run-time. New nodes are unreachable and do not have any edge to other states (i.e. each new node has a loopback edge to the node itself with 100% probability). When reducing the number of nodes, the weight of the edges towards deleted nodes is added to the loopback edge. When the current node of the emulation is deleted, node 0 becomes the current node. (The emulation always starts from node 0).</p> </dd> 
<dt><b>markov-time <i>ms</i></b></dt> 
<dd>time period (ms) for the markov chain computation. Each <i>ms</i> microseconds a random number generator decides which is the next state (default value=100ms).</dd> 
<dt><b>markov-name <i>n,name</i></b></dt> 
<dd>assign a name to a node of the markov chain.</dd> 
<dt><b>markov-setnode <i>n</i></b></dt> 
<dd>manually set the current node to the node <i>n</i>.</dd> 
<dt><b>setedge <i>n1,n2,w</i></b></dt> 
<dd>define an edge between <i>n1</i> and <i>n2</i>; <i>w</i> is the weight (probability percentage) of the edge. The loopback edge (from a node to itself) is always computed as 100% minus the sum of the weights of outgoing edges.</dd> 
<dt><b>showedges [ <i>n</i> ]</b></dt> 
<dd>list the edges from node <i>n</i> (or from the current node when the command has no parameters). Null weight edges are omitted.</dd> 
<dt><b>showcurrent</b></dt> 
<dd>show the current Markov state.</dd> 
<dt><b>showinfo [ <i>n</i> ]</b></dt> 
<dd>show status and information on state (node) <i>n</i>. If the parameter is omitted it shows the status and information on the current state.</dd> 
<dt><b>markov-debug [ <i>n</i> ]</b></dt> 
<dd>set the debug level for the current management connection. In the actual implementation when n is greater than zero each change of markov node causes the output of a debug trace. Debug tracing get disabled when <i>n</i> is zero or the parameter is missing.</dd>
</dl> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vdeq</b>(1). <b>dpipe</b>(1). <b>unixterm</b>(1).</p> <h2>AUTHOR</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
