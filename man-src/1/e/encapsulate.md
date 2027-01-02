---
title: "encapsulate(1)"
name: "encapsulate"
section: "1"
letter: "e"
url: "/docs/linux/man/1-encapsulate/"
description: "encapsulate – multiplex several channels over a single socket with sampling of remote process exit status, and provide conversation termination without closing the socket."
---

<p>encapsulate – multiplex several channels over a single socket with sampling of remote process exit status, and provide conversation termination without closing the socket.</p>
<p>netpipes 4.2</p>
 <h2>SYNOPSIS</h2>
<pre><code>encapsulate --fd n [ --verbose ] [ --subproc [ --infd n[=sid] ] [ --outfd n[=sid] ] [ --duplex n[=sid] ] [ --Duplex n[=sid] ] [ --DUPLEX n[=sid] ] [ --prefer-local ] [ --prefer-remote ] [ --local-only ] [ --remote-only ] ] [ --client ] [ --server ] -[#n][v][s[in][on][dn][ion][oin][l][r][L][R]] command args ...</code></pre><h2>DESCRIPTION</h2>
<p><b>encapsulate </b> implements the Session Control Protocol (SCP) in a limited manner. <b>encapsulate</b> multiplexes several virtual channels over a single socket using SCP. <b>encapsulate</b> transmits the exit status of the local program to the remote end over a reserved SCP channel and receives the remote exit status back. <b>encapsulate</b> provides conversation boundaries without closing the socket.</p>
<p>Flags may appear in any order. The first argument that isn't a flag is the command to spawn (assuming <b>--subproc</b> is specified, an error otherwise).</p>
 <h2>OPTIONS</h2>
<p><b>--fd</b> <i>n</i>, <b>-#</b><i>n</i> : specify the file descriptor of the socket we will be multiplexing subprocess channels over. This argument is required</p>
<p><b>--verbose</b>, <b>-v</b> : Print extra information (including a copyright notice) to stderr.</p>
<p><b>--subproc</b>, <b>-s</b> : spawn a subprocess. You must supply a <i>command</i> and <i>args</i>. If you omit this flag, then you must <b>not</b> supply a <i>command</i> and <i>args</i>. If you omit this flag, <b>encapsulate</b> will copy input from stdin to an outgoing channel in the SCP-muxed socket and copy to stdout from an incoming channel in the SCP-muxed socket. If you omit this flag, all of the input and output channel flags are illegal.</p>
<p><b>--infd</b> <i>n</i>, <b>-i</b><i>n</i> : specify an input channel. If there is a subprocess, it will be able to read from descriptor <i>n</i>. If there is no subprocess <b>encapsulate</b> will read from its descriptor <i>n</i> (these are opposite polarities for the SCP channel).</p>
<p><b>--outfd</b> <i>n</i>, <b>-o</b><i>n</i> : specify an output channel. If there is a subprocess, it will be able to write to descriptor <i>n</i>. If there is no subprocess <b>encapsulate</b> will write to its descriptor <i>n</i> (these are opposite polarities for the SCP channel).</p>
<p><b>--duplex</b> <i>n</i>, <b>-io</b><i>n</i> : specify a bidirectional channel. The remote <b>encapsulate</b> will send the SCP SYN packet, and the local will respond with a SYN for the same session. The subprocess will be able to read and write to file descriptor <i>n</i>. The subprocess should use the <b>sockdown</b>(1) program if it must close one direction while leaving the other direction open.</p>
<p><b>--Duplex</b> <i>n</i>, <b>-d</b><i>n</i> : specify a bidirectional channel. The <b>--client</b> end of the <b>encapsulate</b> connection sends the SCP SYN packet and <b>--server</b> responds with a SYN for the same session. The subprocess will be able to read and write to file descriptor <i>n</i>. The subprocess should use the <b>sockdown</b>(1) program if it must close one direction while leaving the other direction open.</p>
<p><b>--DUPLEX</b> <i>n</i>, <b>-oi</b><i>n</i> : specify a bidirectional channel. The local <b>encapsulate</b> will send the SCP SYN packet, and the remote will respond with a SYN for the same session. The subprocess will be able to read and write to file descriptor <i>n</i>. The subprocess should use the <b>sockdown</b>(1) program if it must close one direction while leaving the other direction open.</p>
<p>All of the long forms of the bidirectional channel have an optional <b>=</b><i>sid</i> component that can be used to specify the SCP Session ID. This is not very useful when connecting encapsulate to another instance of itself, but could be handy when connecting to another piece of software that implements SCP.</p>
<p><b>--prefer-local</b>, <b>-l</b> : if both the remote and local subprocesses exit with non-zero (erroneous) codes, <b>encapsulate</b> will exit with the same code as the local subprocess. <b>This is the</b> <b>default.</b></p>
<p><b>--prefer-remote</b>, <b>-r</b> : if both the remote and local subprocesses exit with non-zero (erroneous) codes, <b>encapsulate</b> will exit with the same code as the remote subprocess.</p>
<p><b>--local-only</b>, <b>-L</b> : <b>encapsulate</b> exits with the local status and ignores the remote status.</p>
<p><b>--remote-only</b>, <b>-R</b> : <b>encapsulate</b> exits with the remote status and ignores the local status.</p>
 <h2>SESSION IDs AND SUBPROCESS CHANNELS</h2>
<p>When specifying channels for the subprocess, the order of the flags is very important. Every flag to the local <b>encapsulate</b> must have a corresponding flag on the remote <b>encapsulate</b> that is in the exact same position (in the list of channels). The descriptor numbers need not correspond, but the position and type of each channel must.</p>
<p>A lamentably complicating factor is that the data flow implied by <b>--infd</b> and <b>--outfd</b> are different when you specify a subprocess.</p>

<table> <tr> <td>Local</td> <td>Remote</td> </tr> <tr> <td><b>--infd</b> w/subproc</td> <td><b>--outfd</b> w/subproc</td> </tr> <tr> <td><b>--infd</b> w/subproc</td> <td><b>--infd</b></td> </tr> <tr> <td><b>--infd</b></td> <td><b>--infd</b> w/subproc</td> </tr> <tr> <td><b>--infd</b></td> <td><b>--outfd</b></td> </tr> <tr> <td><b>--outfd</b> w/subproc</td> <td><b>--infd</b> w/subproc</td> </tr> <tr> <td><b>--outfd</b> w/subproc</td> <td><b>--outfd</b></td> </tr> <tr> <td><b>--outfd</b></td> <td><b>--outfd</b> w/subproc</td> </tr> <tr> <td><b>--outfd</b></td> <td><b>--infd</b></td> </tr> <tr> <td><b>--duplex</b></td> <td><b>--DUPLEX</b></td> </tr> <tr> <td><b>--Duplex</b></td> <td><b>--Duplex</b></td> </tr> <tr> <td><b>--DUPLEX</b></td> <td><b>--duplex</b></td> </tr>
</table>
<p>RIGHT:</p>

<pre>l$ encapsulate --infd 0 --duplex 5
r$ encapsulate --outfd 1 --DUPLEX 5</pre>
<p>WRONG:</p>

<pre>l$ encapsulate --infd 0 --duplex 5
r$ encapsulate --outfd 1 --duplex 5</pre>
<p><b>--duplex</b> must have a corresponding <b>--DUPLEX</b> on the remote end.</p>

<pre>l$ encapsulate --infd 0 --duplex 5
r$ encapsulate --DUPLEX 5 --outfd 1</pre>
<p><b>--infd</b> must have a corresponding <b>--outfd</b> on the remote end. It's out of order and the channels will be allocated incorrectly leading to protocol errors.</p>
<p>If you understand the source code for <b>encapsulate</b>, you can violate these guidelines, but it is unnecessary, error-prone, and ill-advised; besides, you don't really understand the source code. Don't do it.</p>
 <h2>CLIENT -VS- SERVER</h2>
<p>The SCP has an implicit polarity. One end is the server and the other end is the client. You can specify which end is which using <b>--client</b> and <b>--server</b>. If you do not specify one, then <b>encapsulate</b> will compare the addresses of both ends of the socket (specified with <b>--fd</b>) and use a deterministic algorithm to pick one to be the server and one to be the client. If the remote address of the socket does not correspond to the remote <b>encapsulate</b> (e.g. the packets are being forwarded through a plugged gateway, the addresses are being masqueraded, or are otherwise percieved inconsistently by the two ends) then this algorithm has a good chance of &quot;failing&quot; and assigning both to be server or both to be client.</p>
<p>The only time you should ever let <b>encapsulate</b> choose between client and server is in interactive situations. It is very likely that a software system built around <b>encapsulate</b> will be reused in a situation where the automatic polarity assignment fails.</p>
 <h2>EXAMPLES</h2>
<p>Here's a simple file transfer daemon:</p>

<pre>server$ faucet 3001 --once --fd3 \
     sh -c 'while ~/src/netpipes4.0/encapsulate --fd 3 -so5i4 \
                sh -c &quot;fname=`cat 0&lt;&amp;4`; echo \$fname; cat &lt; \$fname 1&gt;&amp;5&quot;; \
                do true; done'
client$ hose server 3001 --retry 10 --delay 1 --fd3 \
        sh -c 'while read fname; do \
                ~/src/netpipes4.0/encapsulate --fd 3 -si4o5 \
                        sh -c &quot;echo $fname 1&gt;&amp;5; exec 5&gt;&amp;-; cat 0&lt;&amp;4&quot; \
                || break; done'</pre>
<p>Just type the name of the file you want to retrieve into the hose and press return. It will be dumped to stdout. Repeat until enlightened or bored.</p>
 <h2>TROUBLESHOOTING</h2>
<p>Did you specify <b>--client</b> and <b>--server</b> properly? One side should be server, the other side should be client. If you specify them both as server or both as client, you have made a mistake. Do not rely on the automatic polarity detection. While it is theoretically a very good algorithm, it is fooled very easily.</p>
<p>Do all of your channel assignments (<b>--infd</b> et al) match up? If you get these wrong, <b>encapsulate</b> will freak out and drip spooge all over your shoes.</p>
<p>For deadlock avoidance, make sure you are closing channels when you don't need them anymore. Use the &gt;&amp;- redirection operator in sh or bash. Make sure you close it in all of the background processes as well.</p>
<p>Unable to read stdin from a process that has been backgrounded with &amp; ? Bash closes file descriptor 0 for any subprocess that is backgrounded (e.g. (command&amp;) ). You can get around this by copying 0 onto another descriptor, and then copying it back within the backgrounded process.</p>

<pre>( ( cat 0&lt;&amp;3 ) &amp; ) 3&lt;&amp;0</pre>
 <h2>SEE ALSO</h2>
<p>netpipes (1), http://sunsite.unc.edu/ses/scp.html</p>
<p>The Session Control Protocol document on SunSite was a draft. There is a more recent one that doesn't specify header compression (which I don't use anyway). It may eventually become an RFC. Then again, encapsulate may be the only program which ever implements SCP.</p>
 <h2>BUGS</h2>
<p><b>encapsulate</b> is not hard to deadlock. Until I add unbounded buffering inside encapsulate, avoid constructing deadlock-vulnerable systems.</p>
<p>The <b>encapsulate</b> included with netpipes 4.0 totally failed to handle the case where no subprocess was specified. No error message would be issued, and the program would do absolutely nothing. The 4.1 version should work.</p>
<p><b>encapsulate</b> has no other known bugs. I'm sure there are unknown ones because this software is not yet mature; in fact, it's totally wet behind the ears. Break it and send me the pieces.</p>
<p>Well, the command-line argument style is inconsistent with faucet &amp; hose. I'll be updating faucet &amp; hose.</p>
<p>The Linux kernel from the beginning of time up through version 2.0.29 has a problem with sockets being shut down &quot;too fast&quot;. This results in loss of data at the end of a stream and an &quot;Error: connection reset by peer&quot; during reads. 2.0.30 supposedly fixes this. This state machine flaw is very likely present in many other OSes, because the strange conditions that exercise it are almost nonexistent in normal applications, but happen all the time in some applications of the NetPipes package. <b>encapsulate</b> can be used to work around this bug in some cases because encapsulate does not perform a shutdown on the network socket ever (it doesn't even do a &quot;close&quot;).</p>
 <h2>CREDITS</h2>
<p>Hi Mom! Hi Dad!</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-98 Robert Forsman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
 <h2>AUTHOR</h2>
<p>Robert Forsman <br/> thoth@purplefrog.com <br/> Purple Frog Software <br/> http://web.purplefrog.com/~thoth/</p>
