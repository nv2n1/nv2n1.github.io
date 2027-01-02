---
title: "OutgoingDataQueue_OutgoingRTPPktLink(3)"
name: "outgoingdataqueue_outgoingrtppktlink"
section: "3"
letter: "o"
url: "/docs/linux/man/3-outgoingdataqueue_outgoingrtppktlink/"
description: "OutgoingDataQueue::OutgoingRTPPktLink"
---

<p>OutgoingDataQueue::OutgoingRTPPktLink</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oqueue.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>OutgoingRTPPktLink (OutgoingRTPPkt *pkt, OutgoingRTPPktLink *p, OutgoingRTPPktLink *n)
~OutgoingRTPPktLink ()
OutgoingRTPPkt * getPacket ()
void setPacket (OutgoingRTPPkt *pkt)
OutgoingRTPPktLink * getPrev ()
void setPrev (OutgoingRTPPktLink *p)
OutgoingRTPPktLink * getNext ()
void setNext (OutgoingRTPPktLink *n)</code></pre><h3>Public Attributes</h3><p>OutgoingRTPPkt * packet OutgoingRTPPktLink * prev OutgoingRTPPktLink * next</p><h2>Constructor &amp; Destructor Documentation</h2> <h3>OutgoingDataQueue::OutgoingRTPPktLink::OutgoingRTPPktLink (<b>OutgoingRTPPkt</b> * pkt, OutgoingRTPPktLink * p, OutgoingRTPPktLink * n) [inline]</h3> <h3>OutgoingDataQueue::OutgoingRTPPktLink::~OutgoingRTPPktLink () [inline]</h3> <h2>Member Function Documentation</h2> <h3><b>OutgoingRTPPktLink</b> * OutgoingDataQueue::OutgoingRTPPktLink::getNext () [inline]</h3> <h3><b>OutgoingRTPPkt</b> * OutgoingDataQueue::OutgoingRTPPktLink::getPacket () [inline]</h3> <h3><b>OutgoingRTPPktLink</b> * OutgoingDataQueue::OutgoingRTPPktLink::getPrev () [inline]</h3> <h3>void OutgoingDataQueue::OutgoingRTPPktLink::setNext (<b>OutgoingRTPPktLink</b> * n) [inline]</h3> <h3>void OutgoingDataQueue::OutgoingRTPPktLink::setPacket (<b>OutgoingRTPPkt</b> * pkt) [inline]</h3> <h3>void OutgoingDataQueue::OutgoingRTPPktLink::setPrev (<b>OutgoingRTPPktLink</b> * p) [inline]</h3> <h2>Member Data Documentation</h2> <h3><b>OutgoingRTPPktLink</b> * OutgoingDataQueue::OutgoingRTPPktLink::next</h3> <h3><b>OutgoingRTPPkt</b>* OutgoingDataQueue::OutgoingRTPPktLink::packet</h3> <h3><b>OutgoingRTPPktLink</b>* OutgoingDataQueue::OutgoingRTPPktLink::prev</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
