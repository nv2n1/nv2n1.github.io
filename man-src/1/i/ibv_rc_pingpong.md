---

title: "ibv_rc_pingpong(1)"
name: "ibv_rc_pingpong"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibv_rc_pingpong/"
description: "ibv_rc_pingpong – simple InfiniBand RC transport test"
---

<p>ibv_rc_pingpong – simple InfiniBand RC transport test</p>
 <h2>SYNOPSIS</h2>
<p>ibv_rc_pingpong [-p port] [-d device] [-i ib port] [-s size] [-m size] [-r rx depth] [-n iters] [-l sl] [-e] [-g gid index] [-o] [-P] [-t] [-c] [-j] [-N] [-U] HOSTNAME</p><p>ibv_rc_pingpong [-p port] [-d device] [-i ib port] [-s size] [-m size] [-r rx depth] [-n iters] [-l sl] [-e] [-g gid index] [-o] [-P] [-t] [-c] [-j] [-N] [-U]</p><h2>DESCRIPTION</h2>
<p>Run a simple ping-pong test over InfiniBand via the reliable connected (RC) transport.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--port</b>=<i>PORT</i></dt> 
<dd>use TCP port <i>PORT</i> for initial synchronization (default 18515)</dd> 
<dt><b>-d</b>, <b>--ib-dev</b>=<i>DEVICE</i></dt> 
<dd>use IB device <i>DEVICE</i> (default first device found)</dd> 
<dt><b>-i</b>, <b>--ib-port</b>=<i>PORT</i></dt> 
<dd>use IB port <i>PORT</i> (default port 1)</dd> 
<dt><b>-s</b>, <b>--size</b>=<i>SIZE</i></dt> 
<dd>ping-pong messages of size <i>SIZE</i> (default 4096)</dd> 
<dt><b>-m</b>, <b>--mtu</b>=<i>SIZE</i></dt> 
<dd>path MTU <i>SIZE</i> (default 1024)</dd> 
<dt><b>-r</b>, <b>--rx-depth</b>=<i>DEPTH</i></dt> 
<dd>post <i>DEPTH</i> receives at a time (default 1000)</dd> 
<dt><b>-n</b>, <b>--iters</b>=<i>ITERS</i></dt> 
<dd>perform <i>ITERS</i> message exchanges (default 1000)</dd> 
<dt><b>-l</b>, <b>--sl</b>=<i>SL</i></dt> 
<dd>use <i>SL</i> as the service level value of the QP (default 0)</dd> 
<dt><b>-e</b>, <b>--events</b></dt> 
<dd>sleep while waiting for work completion events (default is to poll for completions)</dd> 
<dt><b>-g</b>, <b>--gid-idx</b>=<i>GIDINDEX</i></dt> 
<dd>local port <i>GIDINDEX</i></dd> 
<dt><b>-o</b>, <b>--odp</b></dt> 
<dd>use on demand paging</dd> 
<dt><b>-P</b>, <b>--prefetch=</b></dt> 
<dd>prefetch an ODP MR</dd> 
<dt><b>-t</b>, <b>--ts</b></dt> 
<dd>get CQE with timestamp</dd> 
<dt><b>-c</b>, <b>--chk</b></dt> 
<dd>validate received buffer</dd> 
<dt><b>-j</b>, <b>--dm</b></dt> 
<dd>use device memory</dd> 
<dt><b>-N</b>, <b>--new_send</b></dt> 
<dd>use new post send WR API</dd> 
<dt><b>-U</b>, <b>--allow-cc-unprotected</b></dt> 
<dd>allow allocation of unprotected/shared memory on CoCo guests  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ibv_uc_pingpong/">ibv_uc_pingpong</a></b>(1), <b><a href="/docs/linux/man/1-ibv_ud_pingpong/">ibv_ud_pingpong</a></b>(1), <b><a href="/docs/linux/man/1-ibv_srq_pingpong/">ibv_srq_pingpong</a></b>(1), <b><a href="/docs/linux/man/1-ibv_xsrq_pingpong/">ibv_xsrq_pingpong</a></b>(1)</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Roland Dreier</dt> 
<dd>&lt;<i>rolandd@cisco.com</i>&gt;  </dd>
</dl> <h2>BUGS</h2>
<p>The network synchronization between client and server instances is weak, and does not prevent incompatible options from being used on the two instances. The method used for retrieving work completions is not strictly correct, and race conditions may cause failures on some systems.</p>
