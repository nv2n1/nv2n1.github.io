---
title: "sap(7)"
name: "sap"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sap/"
description: "sap – Service Access Point specification"
---

<p>sap – Service Access Point specification</p> <h2>DESCRIPTION</h2>
<p>The <b>text2sap</b> and <b>sap2text</b> functions use the format described in this man page. Because all standard ATM tools on Linux use those functions to convert to or from the textual representation of SAP specifications, they expect them in the same format too.</p>
<p>The SAP is divided into two parts: the <i>broadband high layer information</i> (BHLI) and the <i>broadband low layer information</i> (BLLI). A SAP can contain one, both, or none of them. In the latter case, the SAP is usually considered as a wildcard SAP, i.e. a SAP that is compatible with any other SAP.</p>
<p>Each part begins with its name (<b>bhli</b> or <b>blli</b>), followed by a colon and a (non-empty) list of attributes, which are of the form <i>attribute</i><b>=</b><i>value</i>. Some attributes have sub-attributes, which follow them. Everything that isn't separated by a colon or an equal sign is separated by a comma.</p>
<p>Values which are a number of bytes are specified as the corresponding sequence of pairs of hex digits. The sequence can be optionally prefixed with <b>0x</b>. Values with are integers in a given range can be specified in decimal (no prefix), octal (<b>0</b> prefix), and hexadecimal (<b>0x</b> prefix).</p>
<p>The following, mutually exclusive attributes are allowed in the <b>bhli</b> part (see the corresponding ATM Forum and ITU documents for the semantics):</p>
<dl> 
<dt><b>iso=</b><i>1-8 bytes</i><b></b></dt> 
<dd>ISO</dd> 
<dt><b>user=</b><i>1-8 bytes</i><b></b></dt> 
<dd>User-specific</dd> 
<dt><b>hlp=</b><i>4 bytes</i><b></b></dt> 
<dd>High layer profile. Note that this attribute only exists on UNI 3.0. <b>text2sap</b> only recognizes it if your system is configured to accept UNI 3.0 message formats.</dd> 
<dt><b>oui=</b><i>3 bytes</i><b>,id=</b><i>4 bytes</i><b></b></dt> 
<dd>Vendor-specific application identifier</dd>
</dl>
<p>The structure of the <b>bhli</b> part is more complex. It distinguishes three layers, <b>l1</b>, <b>l2</b>, and <b>l3</b>, of which the first one is presently unsupported. For layer two, the following (mutually exclusive) possibilities exist:</p>
<dl> 
<dt><b>l2=iso1745</b></dt> 
<dd>Basic mode ISO 1745</dd> 
<dt><b>l2=q291</b></dt> 
<dd>ITU-T Q.291 (Rec. I.441)</dd> 
<dt><b>l2=lapb</b></dt> 
<dd>Extended LAPB, half-duplex (Rec. T.71)</dd> 
<dt><b>l2=iso8802</b></dt> 
<dd>LAN LLC (ISO/IEC 8802/2)</dd> 
<dt><b>l2=x75</b></dt> 
<dd>ITU-T X.75, SLP</dd> 
<dt><b>l2=x25_ll</b> ...</dt> 
<dd>ITU-T X.25, link layer. This attribute and the following attributes through <b>l2=iso7776</b> can optionally be followed by one or more of the following sub-attributes: <b>mode=</b><i>mode</i> (mode of operation, either <b>norm</b> or <b>ext</b>), and <b>window=</b><i>window size</i> (window size in k, 1-127).</dd> 
<dt><b>l2=x25_ml</b> ...</dt> 
<dd>ITU-T X.25, multilink</dd> 
<dt><b>l2=hdlc_arm</b> ...</dt> 
<dd>HDLC ARM (ISO/IEC 4335)</dd> 
<dt><b>l2=hdlc_nrm</b> ...</dt> 
<dd>HDLC NRM (ISO/IEC 4335)</dd> 
<dt><b>l2=hdlc_abm</b> ...</dt> 
<dd>HDLC ABM (ISO/IEC 4335)</dd> 
<dt><b>l2=q992</b> ...</dt> 
<dd>ITU-T Q.922</dd> 
<dt><b>l2=iso7776</b> ...</dt> 
<dd>ISO 7776 DTE-DTE</dd> 
<dt><b>l2=user,info=</b><i>information</i><b></b></dt> 
<dd>User-specified. <i>information</i> is an integer in the range 0 to 255.</dd>
</dl>
<p>For layer three, the following (again, mutually exclusive) possibilities exist:</p>
<dl> 
<dt><b>l3=iso8473</b></dt> 
<dd>ITU-T X.233 | ISO/IEC 8473</dd> 
<dt><b>l3=t70</b></dt> 
<dd>ITU-T T.70 minimum network layer</dd> 
<dt><b>l3=h321</b></dt> 
<dd>ITU-T Recommendation H.321</dd> 
<dt><b>l3=x25</b> ...</dt> 
<dd>ITU-T X.25, packet layer. This attribute and the following attributes through <b>l3=x223</b> can optionally be followed by one or more of the following sub-attributes: <b>mode=</b><i>mode</i> (see above), <b>size=</b><i>default packet</i> <i>size</i> (4-12, corresponding to 16-4096), <b>window=</b><i>window size</i> (see above).</dd> 
<dt><b>l3=iso8208</b> ...</dt> 
<dd>ISO/IEC 8208</dd> 
<dt><b>l3=x223</b> ...</dt> 
<dd>ITU-T X.223 | ISO/IEC 8878</dd> 
<dt><b>l3=tr9577,ipi=</b><i>identifier</i> ...</dt> 
<dd>ISO/IEC TR 9577. <i>identifier</i> is the initial protocol identifier in the range 0-255. For SNAP (0x80), the keyword <b>snap</b> can be used, and the following sub-attributes have to be specified: <b>oui=</b><i>3 bytes</i>, and <b>pid=</b><i>2 bytes</i>.</dd> 
<dt><b>l2=user,info=</b><i>information</i><b></b></dt> 
<dd>User-specified, see above.</dd> 
<dt><b>l3=h310</b> ...</dt> 
<dd>ITU-T Recommendation H.310. The sub-attribute <b>term=</b><i>type</i> (terminal type, <b>rx</b>, <b>tx</b>, or <b>rxtx</b>) is recognized. If present, it enables the two additional sub-attributes <b>fw_mpx=</b><i>capability</i> (forward multiplexing capability, <b>ts</b>, <b>ts_fec</b>, <b>ps</b>, <b>ps_fec</b>, or <b>h221</b>) and <b>bw_mpx=</b><i>capability</i>. Both are optional.</dd>
</dl>
<p>Note that commas must never follow colons or other commas. Also, whitespace is not allowed inside a SAP specification. SAP specifications are case-insensitive. On input, items must be written in exactly the order used in this document.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>blli:l2=iso8802</b></dt> 
<dd>Classical IP over ATM (RFC1577)</dd> 
<dt><b>bhli:oui=0x0060D7,id=0x01000001,blli:l2=iso8802</b></dt> 
<dd>Arequipa (RFC2170)</dd> 
<dt><b>blli:l3=tr9577,ipi=snap,oui=0x00A03E,pid=0x0002</b></dt> 
<dd>LAN Emulation</dd>
</dl> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL LRC &lt;werner.almesberger@lrc.di.epfl.ch&gt;</p>
