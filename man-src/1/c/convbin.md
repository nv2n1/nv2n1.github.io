---
title: "convbin(1)"
name: "convbin"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convbin/"
description: "convbin – convert rtcm/raw/rinex to rinex, sbas/lex format"
---

<p>convbin – convert rtcm/raw/rinex to rinex, sbas/lex format</p> <h2>SYNOPSIS</h2>
<pre><code>convbin [option ...] file</code></pre><h2>DESCRIPTION</h2>
<p>Convert RTCM, receiver raw data log and RINEX file to RINEX and SBAS/LEX message file. SBAS message file complies with RTKLIB SBAS/LEX message format. It supports the following messages or files. <br/> RTCM 2 : Type 1, 3, 9, 14, 16, 17, 18, 19, 22 <br/> RTCM 3 : Type 1002, 1004, 1005, 1006, 1010, 1012, 1019, 1020 <br/> Type 1071-1127 (MSM except for compact msg) <br/> NovAtel OEMV/4,OEMStar: RANGECMPB, RANGEB, RAWEPHEMB, IONUTCB, RAWWASSFRAMEB <br/> NovAtel OEM3 : RGEB, REGD, REPB, FRMB, IONB, UTCB <br/> u-blox LEA-4T/5T/6T : RXM-RAW, RXM-SFRB <br/> NovAtel Superstar II : ID#20, ID#21, ID#22, ID#23, ID#67 <br/> Hemisphere : BIN76, BIN80, BIN94, BIN95, BIN96 <br/> SkyTraq S1315F : msg0xDD, msg0xE0, msg0xDC <br/> GW10 : msg0x08, msg0x03, msg0x27, msg0x20 <br/> Javad : [BR*], [r*], [*R], [*r], [P*], [p*], [*P], [*p], [D*], [*d], [E*], [*E], [F*], [TC], [GE], [NE], [EN], [QE], [UO], [IO], [WD] <br/> NVS : BINR <br/> BINEX : big-endian, regular CRC, forward record (0xE2), 0x01-01,0x01-02,0x01-03,0x01-04,0x01-06,0x7f-05 <br/> Trimble : RT17 <br/> Septentrio : SBF <br/> RINEX : OBS, NAV, GNAV, HNAV, LNAV, QNAV</p> <h2>OPTIONS [default]</h2>
<dl> 
<dt>file</dt> 
<dd>input receiver binary log file</dd> 
<dt>-ts y/m/d h:m:s</dt> 
<dd>start time [all]</dd> 
<dt>-te y/m/d h:m:s</dt> 
<dd>end time [all]</dd> 
<dt>-tr y/m/d h:m:s</dt> 
<dd>approximated time for rtcm messages</dd> 
<dt>-ti tint</dt> 
<dd>observation data interval (s) [all]</dd> 
<dt>-span span</dt> 
<dd>time span (h) [all]</dd> 
<dt>-r format</dt> 
<dd>log format type <br/> rtcm2 = RTCM 2 <br/> rtcm3 = RTCM 3 <br/> nov = NovAtel OEMV/4/6,OEMStar <br/> oem3 = NovAtel OEM3 <br/> ubx = ublox LEA-4T/5T/6T <br/> ss2 = NovAtel Superstar II <br/> hemis = Hemisphere Eclipse/Crescent <br/> stq = SkyTraq S1315F <br/> javad = Javad <br/> nvs = NVS NV08C BINR <br/> binex = BINEX <br/> rt17 = Trimble RT17 <br/> sbf = Septentrio SBF <br/> rinex = RINEX</dd> 
<dt>-ro opt</dt> 
<dd>receiver options</dd> 
<dt>-f freq</dt> 
<dd>number of frequencies [2]</dd> 
<dt>-hc comment</dt> 
<dd>rinex header: comment line</dd> 
<dt>-hm marker</dt> 
<dd>rinex header: marker name</dd> 
<dt>-hn markno</dt> 
<dd>rinex header: marker number</dd> 
<dt>-ht marktype</dt> 
<dd>rinex header: marker type</dd> 
<dt>-ho observ</dt> 
<dd>rinex header: oberver name and agency separated by /</dd> 
<dt>-hr rec</dt> 
<dd>rinex header: receiver number, type and version separated by /</dd> 
<dt>-ha ant</dt> 
<dd>rinex header: antenna number and type separated by /</dd> 
<dt>-hp pos</dt> 
<dd>rinex header: approx position x/y/z separated by /</dd> 
<dt>-hd delta</dt> 
<dd>rinex header: antenna delta h/e/n separated by /</dd> 
<dt>-v ver</dt> 
<dd>rinex version [2.11]</dd> 
<dt>-od</dt> 
<dd>include doppler frequency in rinex obs [off]</dd> 
<dt>-os</dt> 
<dd>include snr in rinex obs [off]</dd> 
<dt>-oi</dt> 
<dd>include iono correction in rinex nav header [off]</dd> 
<dt>-ot</dt> 
<dd>include time correction in rinex nav header [off]</dd> 
<dt>-ol</dt> 
<dd>include leap seconds in rinex nav header [off]</dd> 
<dt>-scan</dt> 
<dd>scan input file [off]</dd> 
<dt>-mask [sig[,...]]</dt> 
<dd>signal mask(s) (sig={G|R|E|J|S|C}L{1C|1P|1W|...})</dd> 
<dt>-nomask [sig[,...]]</dt> 
<dd>signal no mask (same as above)</dd> 
<dt>-x sat</dt> 
<dd>exclude satellite</dd> 
<dt>-y sys</dt> 
<dd>exclude systems (G:GPS,R:GLONASS,E:Galileo,J:QZSS,S:SBAS,C:BeiDou)</dd> 
<dt>-d dir</dt> 
<dd>output directory [same as input file]</dd> 
<dt>-c staid</dt> 
<dd>use RINEX file name convention with staid [off]</dd> 
<dt>-o ofile</dt> 
<dd>output RINEX OBS file</dd> 
<dt>-n nfile</dt> 
<dd>output RINEX NAV file</dd> 
<dt>-g gfile</dt> 
<dd>output RINEX GNAV file</dd> 
<dt>-h hfile</dt> 
<dd>output RINEX HNAV file</dd> 
<dt>-q qfile</dt> 
<dd>output RINEX QNAV file</dd> 
<dt>-l lfile</dt> 
<dd>output RINEX LNAV file</dd> 
<dt>-s sfile</dt> 
<dd>output SBAS message file</dd> 
<dt>-trace level</dt> 
<dd>output trace level [off]</dd>
</dl> <h2>NOTES</h2>
<p>If any output file specified, default output files (&lt;file&gt;.obs, &lt;file&gt;.nav, &lt;file&gt;.gnav, &lt;file&gt;.hnav, &lt;file&gt;.qnav, &lt;file&gt;.lnav and &lt;file&gt;.sbs) are used.</p>
<p>If receiver type is not specified, type is recognized by the input file extension as follows. <br/> *.rtcm2 RTCM 2 <br/> *.rtcm3 RTCM 3 <br/> *.gps NovAtel OEMV/4/6,OEMStar <br/> *.ubx u-blox LEA-4T/5T/6T <br/> *.log NovAtel Superstar II <br/> *.bin Hemisphere Eclipse/Crescent <br/> *.stq SkyTraq S1315F <br/> *.jps Javad <br/> *.bnx,*binex BINEX <br/> *.rt17 Trimble RT17 <br/> *.sbf Septentrio SBF <br/> *.obs,*.*o RINEX OBS</p>
