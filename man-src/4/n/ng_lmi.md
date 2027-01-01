---
title: "ng_lmi(4)"
name: "ng_lmi"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_lmi/"
description: "ng_lmi – frame relay LMI protocol netgraph node type"
---

<p><code>ng_lmi</code> – frame relay LMI protocol netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_lmi.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>lmi</code> node type performs the frame relay LMI protocol. It supports the ITU Annex A, ANSI Annex D, and Group-of-four LMI types. It also supports auto-detection of the LMI type.</p>
<p>To enable a specific LMI type, connect the corresponding hook (<code>annexA</code>, <code>annexD</code>, or <code>group4</code>) to DLCI 0 or 1023 of a ng_frame_relay(4) node. Typically, Annex A and Annex D live on DLCI 0 while Group-of-four lives on DLCI 1023.</p>
<p>To enable LMI type auto-detection, connect the <code>auto0</code> hook to DLCI 0 and the <code>auto1023</code> hook to DLCI 1023. The node will attempt to automatically determine which LMI type is running at the switch, and go into that mode.</p>
<p>Only one fixed LMI type, or auto-detection, can be active at any given time.</p>
<p>The <code>NGM_LMI_GET_STATUS</code> control message can be used at any time to query the current status of the LMI protocol and each DLCI channel. This node also supports the <code>NGM_TEXT_STATUS</code> control message.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>annexA</var></dt> 
<dd>ITU Annex A LMI hook.</dd> 
<dt><var>annexD</var></dt> 
<dd>ANSI Annex D LMI hook.</dd> 
<dt><var>group4</var></dt> 
<dd>Group-of-four LMI hook.</dd> 
<dt><var>auto0</var></dt> 
<dd>Auto-detection hook for DLCI 0.</dd> 
<dt><var>auto1023</var></dt> 
<dd>Auto-detection hook for DLCI 1023.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_LMI_GET_STATUS</code></dt> 
<dd>This command returns status information in a <code>struct nglmistat</code>: <pre>#define NGM_LMI_STAT_ARYSIZE   (1024/8)

struct nglmistat {
  u_char  proto[12];	/* Active proto (same as hook name) */
  u_char  hook[12];	/* Active hook */
  u_char  fixed;	/* If set to fixed LMI mode */
  u_char  autod;	/* If currently auto-detecting */
  u_char  seen[NGM_LMI_STAT_ARYSIZE];	/* DLCIs ever seen */
  u_char  up[NGM_LMI_STAT_ARYSIZE];	/* DLCIs currently up */
};</pre> </dd> 
<dt><code>NGM_TEXT_STATUS</code></dt> 
<dd>This generic message returns is a human-readable version of the node status.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_frame_relay(4), ngctl(8)</p>
<p><cite>ANSI T1.617-1991 Annex D.</cite></p>
<p><cite>ITU-T Q.933 Digital Subscriber Signaling System No. 1 - Signaling Specification for Frame Mode Basic Call Control, Annex A.</cite></p> <h2>HISTORY</h2>
<p>The <code>ng_lmi</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p>
