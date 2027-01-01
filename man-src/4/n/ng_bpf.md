---
title: "ng_bpf(4)"
name: "ng_bpf"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_bpf/"
description: "ng_bpf – Berkeley packet filter netgraph node type"
---

<p><code>ng_bpf</code> – Berkeley packet filter netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;net/bpf.h&gt;
#include &lt;netgraph.h&gt;
#include &lt;netgraph/ng_bpf.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bpf</code> node type allows Berkeley Packet Filter (see bpf(4)) filters to be applied to data travelling through a Netgraph network. Each node allows an arbitrary number of connections to arbitrarily named hooks. With each hook is associated a bpf(4) filter program which is applied to incoming data only, a destination hook for matching packets, a destination hook for non-matching packets, and various statistics counters.</p>
<p>A bpf(4) program returns an unsigned integer, which is normally interpreted as the length of the prefix of the packet to return. In the context of this node type, returning zero is considered a non-match, in which case the entire packet is delivered out the non-match destination hook. Returning a value greater than zero causes the packet to be truncated to that length and delivered out the match destination hook. Either or both destination hooks may be the empty string, or may not exist, in which case the packet is dropped.</p>
<p>New hooks are initially configured to drop all packets. A new filter program may be installed using the <code>NGM_BPF_SET_PROGRAM</code> control message.</p> <h2>HOOKS</h2>
<p>This node type supports any number of hooks having arbitrary names.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_BPF_SET_PROGRAM</code> (<code>setprogram</code>)</dt> 
<dd>This command sets the filter program that will be applied to incoming data on a hook. The following structure must be supplied as an argument: <pre>struct ng_bpf_hookprog {
  char            thisHook[NG_HOOKSIZ];     /* name of hook */
  char            ifMatch[NG_HOOKSIZ];      /* match dest hook */
  char            ifNotMatch[NG_HOOKSIZ];   /* !match dest hook */
  int32_t         bpf_prog_len;             /* #insns in program */
  struct bpf_insn bpf_prog[];               /* bpf program */
};</pre> <p>The hook to be updated is specified in <code>thisHook</code>. The BPF program is the sequence of instructions in the <code>bpf_prog</code> array; there must be <code>bpf_prog_len</code> of them. Matching and non-matching incoming packets are delivered out the hooks named <code>ifMatch</code> and <code>ifNotMatch</code>, respectively. The program must be a valid bpf(4) program or else <code>EINVAL</code> is returned.</p> </dd> 
<dt><code>NGM_BPF_GET_PROGRAM</code> (<code>getprogram</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and returns the corresponding <code>struct ng_bpf_hookprog</code> as shown above.</dd> 
<dt><code>NGM_BPF_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and returns the statistics associated with the hook as a <code>struct ng_bpf_hookstat</code>.</dd> 
<dt><code>NGM_BPF_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and clears the statistics associated with the hook.</dd> 
<dt><code>NGM_BPF_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>This command is identical to <code>NGM_BPF_GET_STATS</code>, except that the statistics are also atomically cleared.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>EXAMPLES</h2>
<p>It is possible to configure a node from the command line, using tcpdump(1) to generate raw BPF instructions which are then fed into an <a href="/docs/linux/man/1-awk/">awk</a>(1) script to create the ASCII form of a <code>NGM_BPF_SET_PROGRAM</code> control message, as demonstrated here:</p> <pre>#!/bin/sh

PATTERN=&quot;tcp dst port 80&quot;
NODEPATH=&quot;my_node:&quot;
INHOOK=&quot;hook1&quot;
MATCHHOOK=&quot;hook2&quot;
NOTMATCHHOOK=&quot;hook3&quot;

BPFPROG=$( tcpdump -s 8192 -p -ddd ${PATTERN} | \
           ( read len ; \
             echo -n &quot;bpf_prog_len=$len&quot; ; \
             echo -n &quot;bpf_prog=[&quot; ; \
             while read code jt jf k ; do \
                 echo -n &quot; { code=$code jt=$jt jf=$jf k=$k }&quot; ; \
             done ; \
             echo &quot; ]&quot; ) )

ngctl msg ${NODEPATH} setprogram { thisHook=\&quot;${INHOOK}\&quot; \
  ifMatch=\&quot;${MATCHHOOK}\&quot; \
  ifNotMatch=\&quot;${NOTMATCHHOOK}\&quot; \
  ${BPFPROG} }</pre> <h2>SEE ALSO</h2>
<p>bpf(4), netgraph(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_bpf</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>When built as a loadable kernel module, this module includes the file net/bpf_filter.c. Although loading the module should fail if net/bpf_filter.c already exists in the kernel, currently it does not, and the duplicate copies of the file do not interfere. However, this may change in the future.</p>
