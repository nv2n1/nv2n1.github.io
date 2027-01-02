---
title: "AppDataUnit(3)"
name: "appdataunit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appdataunit/"
description: "AppDataUnit – Interface (envelope) to data received over RTP packets."
---

<p>AppDataUnit – Interface (envelope) to data received over RTP packets.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;queuebase.h&gt;</code></pre><h3>Public Member Functions</h3><p>AppDataUnit (const IncomingRTPPkt &amp;packet, const SyncSource &amp;src) ~AppDataUnit () AppDataUnit (const AppDataUnit &amp;src) AppDataUnit &amp; operator= (const AppDataUnit &amp;source) Assignment operator. PayloadType getType () const const uint8 *const getData () const Get data as it is received in RTP packets (i.e. size_t getSize () const const SyncSource &amp; getSource () const bool isMarked () const Is this data unit marked? uint16 getSeqNum () const Get data unit sequence number. uint8 getContributorsCount () const Get the number of contributing sources in the CSRC list. const uint32 * getContributorsID () const Get the array of 32-bit CSRC identifiers.</p><h2>Detailed Description</h2>
<p>Interface (envelope) to data received over RTP packets.</p>
<p>A class of objects representing data transmitted over RTP packets. Tipically, this object will apply to received data. Data blocks received via RTP connections as well as its related objects (source, etc), are accessed through the methods of this class.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>AppDataUnit::AppDataUnit (const <b>IncomingRTPPkt</b> &amp; packet, const <b>SyncSource</b> &amp; src)</h3> <h3>AppDataUnit::~AppDataUnit () [inline]</h3> <h3>AppDataUnit::AppDataUnit (const <b>AppDataUnit</b> &amp; src)</h3>
<p><b>Parameters</b></p>
<p><i>src</i> the <b>AppDataUnit</b> object being copied</p> <h2>Member Function Documentation</h2> <h3>uint8 AppDataUnit::getContributorsCount () const [inline]</h3>
<p>Get the number of contributing sources in the CSRC list.</p> <h3>const uint32 * AppDataUnit::getContributorsID () const [inline]</h3>
<p>Get the array of 32-bit CSRC identifiers.</p>
<p><b>Returns</b></p>
<p>NULL if (<b>getContributorsCount()</b> == 0)</p> <h3>const uint8 *const AppDataUnit::getData () const [inline]</h3>
<p>Get data as it is received in RTP packets (i.e. for multi-octet encodings, octets are in network order.</p>

<p><b>Returns</b></p>
<p>Raw pointer to data block.</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>rtpduphello.cpp</b>, and <b>rtphello.cpp</b>.</p> <h3>uint16 AppDataUnit::getSeqNum () const [inline]</h3>
<p>Get data unit sequence number.</p> <h3>size_t AppDataUnit::getSize () const [inline]</h3>
<p><b>Returns</b></p>
<p>length of data in octets</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3>const <b>SyncSource</b> &amp; AppDataUnit::getSource () const [inline]</h3>
<p><b>Returns</b></p>
<p>Source that sent this data</p>
<p><b>Examples</b> <br/> <b>rtplisten.cpp</b>.</p> <h3><b>PayloadType</b> AppDataUnit::getType () const [inline]</h3>
<p><b>Returns</b></p>
<p>type of this data</p>
<p><b>Examples</b> <br/> <b>rtplisten.cpp</b>.</p> <h3>bool AppDataUnit::isMarked () const [inline]</h3>
<p>Is this data unit marked?</p>
<p><b>Returns</b></p>
<p>true if marked.</p> <h3><b>AppDataUnit</b> &amp; AppDataUnit::operator= (const <b>AppDataUnit</b> &amp; source)</h3>
<p>Assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>source</i> the <b>AppDataUnit</b> object being assigned</p>
<p><b>Returns</b></p>
<p>the result of the assignment</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
