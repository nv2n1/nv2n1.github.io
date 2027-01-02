---
title: "sources(3)"
name: "sources"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sources/"
description: "sources – Participants and synchronization sources."
---

<p>sources – Participants and synchronization sources.</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class SDESItemsHolder Holds the SDES items and related information from a participant in an RTP application. class Participant A class of objects representing remote participants (RTP applications) in a multimedia session. class SyncSource Synchronization source in an RTP session. class RTPApplication An RTP application, holding identifying RTCP SDES item values.</p><h3>Functions</h3><p>__EXPORT RTPApplication &amp; defaultApplication () Get the RTPApplication object for the default"application(theonlyoneusedbycommonapplications-thosethatonlyimplementoneRTP application).</p> <h2>Function Documentation</h2> <h3>__EXPORT <b>RTPApplication</b> &amp; defaultApplication ()</h3>
<p>Get the <b>RTPApplication</b> object for the &quot;default&quot; application (the only one used by common applications -those that only implement one &quot;RTP application&quot;). Note that this application object differs from all the others that may be defined in that it is automatically constructed by the ccRTP stack and its CNAME is automatically assigned (as user@host), whereas the other application objects' CNAME is provided to its constructor.</p>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, <b>rtphello.cpp</b>, <b>rtplisten.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
