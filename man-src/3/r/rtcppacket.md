---
title: "rtcppacket(3)"
name: "rtcppacket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcppacket/"
description: "rtcppacket – RTCP compound packets manipulation."
---

<p>rtcppacket – RTCP compound packets manipulation.</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class RTCPCompoundHandler low level structs and RTCP packet parsing and building methods. class RTCPReceiverInfo Report block information of SR/RR RTCP reports. class RTCPSenderInfo Sender block information of SR RTCP reports.</p><h3>Enumerations</h3><p>enum SDESItemType { SDESItemTypeEND = 0, SDESItemTypeCNAME, SDESItemTypeNAME, SDESItemTypeEMAIL, SDESItemTypePHONE, SDESItemTypeLOC, SDESItemTypeTOOL, SDESItemTypeNOTE, SDESItemTypePRIV, SDESItemTypeH323CADDR, SDESItemTypeLast = SDESItemTypeH323CADDR } SDES items that may be carried in a Source DEScription RTCP packet.</p><h3>Functions</h3><p>timeval NTP2Timeval (uint32 msw, uint32 lsw) Convert a NTP timestamp, expressed as two 32-bit long words, into a timeval value. uint32 timevalIntervalTo65536 (timeval &amp;t) Convert a time interval, expressed as a timeval, into a 32-bit time interval expressed in units of 1/65536 seconds.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>SDESItemType</b></h3>
<p>SDES items that may be carried in a Source DEScription RTCP packet. CNAME is mandatory in each RTCP compound packet (except when split for partial encryption), the others are optional and have different sending frequencies, though with recommended default values.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>SDESItemTypeEND </i></b></dt> 
<dd>END of SDES item list.</dd> 
<dt><b><i>SDESItemTypeCNAME </i></b></dt> 
<dd>Canonical end-point identifier.</dd> 
<dt><b><i>SDESItemTypeNAME </i></b></dt> 
<dd>Personal NAME of the user.</dd> 
<dt><b><i>SDESItemTypeEMAIL </i></b></dt> 
<dd>EMAIL address of the user.</dd> 
<dt><b><i>SDESItemTypePHONE </i></b></dt> 
<dd>Phone number of the user.</dd> 
<dt><b><i>SDESItemTypeLOC </i></b></dt> 
<dd>Location where the user is.</dd> 
<dt><b><i>SDESItemTypeTOOL </i></b></dt> 
<dd>Application or tool.</dd> 
<dt><b><i>SDESItemTypeNOTE </i></b></dt> 
<dd>Comment usually reporting state.</dd> 
<dt><b><i>SDESItemTypePRIV </i></b></dt> 
<dd>Private extension.</dd> 
<dt><b><i>SDESItemTypeH323CADDR </i></b></dt> 
<dd>H323 callable address.</dd> 
<dt><b><i>SDESItemTypeLast </i></b></dt> 
<dd>Last defined code.</dd>
</dl> <h2>Function Documentation</h2> <h3>timeval NTP2Timeval (uint32 msw, uint32 lsw)</h3>
<p>Convert a NTP timestamp, expressed as two 32-bit long words, into a timeval value.</p>
<p><b>Parameters</b></p>
<p><i>msw</i> Integer part of NTP timestamp.
<br/>
<i>lsw</i> Fractional part of NTP timestamp.</p>
<p><b>Returns</b></p>
<p>timeval value corresponding to the given NTP timestamp.</p> <h3>uint32 timevalIntervalTo65536 (timeval &amp; t)</h3>
<p>Convert a time interval, expressed as a timeval, into a 32-bit time interval expressed in units of 1/65536 seconds.</p>
<p><b>Parameters</b></p>
<p><i>t</i> Timeval interval.</p>
<p><b>Returns</b></p>
<p>32-bit value corresponding to the given timeval interval.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
