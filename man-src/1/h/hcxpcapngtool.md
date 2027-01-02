---
title: "hcxpcapngtool(1)"
name: "hcxpcapngtool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxpcapngtool/"
description: "hcxpcapngtool – hcx tools set"
---

<p>hcxpcapngtool – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxpcapngtool 7.1.2 (C) 2026 ZeroBeat convert pcapng, pcap and cap files to hash formats that hashcat and JtR use usage: hcxpcapngtool &lt;options&gt; hcxpcapngtool &lt;options&gt; input.pcapng hcxpcapngtool &lt;options&gt; *.pcapng hcxpcapngtool &lt;options&gt; *.pcap hcxpcapngtool &lt;options&gt; *.cap hcxpcapngtool &lt;options&gt; *.*</p>
<p>short options: <b>-o</b> &lt;file&gt; : output WPA-PBKDF2-PMKID+EAPOL hash file (hashcat <b>-m</b> 22000)</p>
<dl> 
 
<dd>get full advantage of reuse of PBKDF2 on PMKID and EAPOL</dd>
</dl>
<p><b>-E</b> &lt;file&gt; : output wordlist (autohex enabled on non ASCII characters) to use as input wordlist for cracker</p>
<dl> 
 
<dd>retrieved from every frame that contain an ESSID</dd>
</dl>
<p><b>-R</b> &lt;file&gt; : output wordlist (autohex enabled on non ASCII characters) to use as input wordlist for cracker</p>
<dl> 
 
<dd>retrieved from PROBEREQUEST frames only</dd>
</dl>
<p><b>-I</b> &lt;file&gt; : output unsorted identity list to use as input wordlist for cracker <b>-U</b> &lt;file&gt; : output unsorted username list to use as input wordlist for cracker <b>-D</b> &lt;file&gt; : output device information list</p>
<dl> 
 
<dd>format MAC MANUFACTURER MODELNAME SERIALNUMBER DEVICENAME UUID ESSID</dd>
</dl>
<p><b>-h</b> : show this help <b>-v</b> : show version</p>
<p>long options: <b>--all</b> : convert all possible hashes instead of only the best one</p>
<dl> 
<dt>that can lead to much overhead hashes</dt> 
<dd>use hcxhashtool to filter hashes need hashcat <b>--nonce-error-corrections</b> &gt;= 8</dd>
</dl>
<p><b>--eapoltimeout=</b>&lt;digit&gt; : set EAPOL TIMEOUT (milliseconds)</p>
<dl> 
 
<dd>: default: 5000 ms</dd>
</dl>
<p><b>--nonce-error-corrections=</b>&lt;digit&gt; : set nonce error correction</p>
<dl> 
<dt>warning: values &gt; 0 can lead to uncrackable handshakes</dt> 
<dd>: default: 0</dd>
</dl>
<p><b>--ignore-ie</b> : do not use CIPHER and AKM information</p>
<dl> 
<dt>this will convert all frames regadless of</dt> 
<dd>CIPHER and/OR AKM information, and can lead to uncrackable hashes</dd>
</dl>
<p><b>--max-essids=</b>&lt;digit&gt; : maximum allowed ESSIDs</p>
<dl> 
<dt>default: 1 ESSID</dt> 
<dd>disregard ESSID changes and take ESSID with highest ranking</dd>
</dl>
<p><b>--eapmd5=</b>&lt;file&gt; : output EAP MD5 CHALLENGE (hashcat <b>-m</b> 4800) <b>--eapmd5-john=</b>&lt;file&gt; : output EAP MD5 CHALLENGE (john chap) <b>--eapleap=</b>&lt;file&gt; : output EAP LEAP and MSCHAPV2 CHALLENGE (hashcat <b>-m</b> 5500, john netntlm) <b>--tacacs-plus=</b>&lt;file&gt; : output TACACS PLUS v1 (hashcat <b>-m</b> 16100, john tacacs-plus) <b>--nmea-in=</b>&lt;file&gt; : input NME 0183 file</p>
<dl> 
<dt>to convert gpx to NMEA 0183, use GPSBabel:</dt> 
<dd>gpsbabel <b>-w</b> <b>-t</b> <b>-i</b> gpx <b>-f</b> in_file.gpx <b>-o</b> nmea <b>-F</b> out_file.nmea</dd>
</dl>
<p><b>--nmea-out=</b>&lt;file&gt; : output GPS data in NMEA 0183 format</p>
<dl> 
<dt>format: NMEA 0183 $GPGGA, $GPRMC, $GPWPL</dt> 
<dd>to convert it to gpx, use GPSBabel: gpsbabel <b>-i</b> nmea <b>-f</b> hcxdumptool.nmea <b>-o</b> gpx,gpxver=1.1 <b>-F</b> hcxdumptool.gpx to display the track, open file.gpx with viking</dd>
</dl>
<p><b>--csv=</b>&lt;file&gt; : output ACCESS POINT information in CSV format</p>
<dl> 
<dt>delimiter: tabulator (0x08)</dt> 
<dd>columns: YYYY-MM-DD HH:MM:SS MAC_AP ESSID ENC_TYPE CIPHER AKM COUNTRY_INFO CHANNEL RSSI GPS(DM.m) GPS(D.d) GPSFIX SATCOUNT HDOP ALTITUDE UNIT GPS FIX: 0 = fix not available or invalid 1 = fix valid (GPS SPS mode) 2 = fix valid (differential GPS SPS Mode) 3 = not supported 4 = not supported 5 = not supported 6 = fix valid (Dead Reckoning Mode) to convert it to other formats, use bash tools or scripting languages</dd>
</dl>
<p><b>--log=</b>&lt;file&gt; : output logfile <b>--raw-out=</b>&lt;file&gt; : output frames in HEX ASCII</p>
<dl> 
 
<dd>: format: TIMESTAMP*LINKTYPE*FRAME*CHECKSUM</dd>
</dl>
<p><b>--raw-in=</b>&lt;file&gt; : input frames in HEX ASCII</p>
<dl> 
 
<dd>: format: TIMESTAMP*LINKTYPE*FRAME*CHECKSUM</dd>
</dl>
<p><b>--lts=</b>&lt;file&gt; : output BSSID list to sync with external GPS data</p>
<dl> 
 
<dd>format: LINUX timestamp &lt;tab&gt; RSSI &lt;tab&gt; MAC_AP &lt;tab&gt; ESSID</dd>
</dl>
<p><b>--pmkid-client=</b>&lt;file&gt; : output WPA-(MESH/REPEATER)-PMKID hash file (hashcat <b>-m</b> 22000) <b>--pmkid=</b>&lt;file&gt; : output deprecated PMKID file (delimiter *) <b>--hccapx=</b>&lt;file&gt; : output deprecated hccapx v4 file <b>--hccap=</b>&lt;file&gt; : output deprecated hccap file <b>--john=</b>&lt;file&gt; : output deprecated PMKID/EAPOL (JtR wpapsk-opencl/wpapsk-pmk-opencl) <b>--prefix=</b>&lt;file&gt; : convert everything to lists using this prefix (overrides single options):</p>
<dl> 
<dt><b>-o</b> &lt;file.22000&gt;</dt> 
<dd>: output PMKID/EAPOL hash file</dd> 
<dt><b>-E</b> &lt;file.essid&gt;</dt> 
<dd>: output wordlist (autohex enabled on non ASCII characters) to use as input wordlist for cracker</dd> 
<dt><b>-I</b> &lt;file.identity&gt;</dt> 
<dd>: output unsorted identity list to use as input wordlist for cracker</dd> 
<dt><b>-U</b> &lt;file.username&gt;</dt> 
<dd>: output unsorted username list to use as input wordlist for cracker</dd> 
<dt><b>--eapmd5=</b>&lt;file.4800&gt;</dt> 
<dd>: output EAP MD5 CHALLENGE (hashcat <b>-m</b> 4800)</dd> 
<dt><b>--eapleap=</b>&lt;file.5500&gt;</dt> 
<dd>: output EAP LEAP and MSCHAPV2 CHALLENGE (hashcat <b>-m</b> 5500, john netntlm)</dd> 
<dt><b>--tacacs-plus=</b>&lt;file.16100&gt; : output TACACS+ (hashcat <b>-m</b> 16100, john tacacs-plus)</dt> 
<dd><b>--nmea=</b>&lt;file.nmea&gt; : output GPS data in NMEA 0183 format</dd>
</dl>
<p><b>--add-timestamp</b> : add date/time and EAPOL TIME gap (time between two EAPOL MESSAGEs in nsec) to hash line</p>
<dl> 
<dt>this must be filtered out before feeding hashcat with the hash, e.g. by awk:</dt> 
<dd>cat hash.hc22000 | awk '{print $1}' &gt; hashremovedtimestamp.hc22000</dd>
</dl>
<p><b>--help</b> : show this help <b>--version</b> : show version bitmask of PMKID hash line (WPA*01) message pair field: 0: reserved 1: PMKID taken from AP 2: PMKID taken from AP possible PSKSHA256 FT using PSK 3: reserved 4: PMKID taken from CLIENT (wlan.da: possible MESH or REPEATER) 5: reserved 6: reserved 7: reserved</p>
<p>bitmask of EAPOL hash line (WPA*02) message pair field: 2,1,0:</p>
<dl> 
 
<dd>000 = M1+M2, EAPOL from M2 (challenge - ANONCE from M1) 001 = M1+M4, EAPOL from M4 (authorized) - usable if NONCE_CLIENT is not zeroed 010 = M2+M3, EAPOL from M2 (authorized - ANONCE from M3) 011 = M2+M3, EAPOL from M3 (authorized) - usable by option <b>--all</b> 100 = M3+M4, EAPOL from M3 (authorized) - usable by option <b>--all</b> 101 = M3+M4, EAPOL from M4 (authorized) - usable if NONCE_CLIENT is not zeroed</dd>
</dl>
<p>3: reserved 4: NC (set to 1) - nonce-error-corrections deactivated on M1M2ROGUE, M2M3E3 and M3M4E3 5: LE router detected (set to 1) - nonce-error-corrections required only on LE 6: BE router detected (set to 1) - nonce-error-corrections required only on BE 7: NC (set to 1) - nonce-error-corrections activated</p>
<p>Do not edit, merge or convert pcapng files! This will remove optional comment fields! Detection of bit errors does not work on cleaned dump files! Do not use hcxpcapngtool in combination with third party cap/pcap/pcapng cleaning tools (except: tshark and/or Wireshark)! It is much better to run gzip to compress the files. Wireshark, tshark and hcxpcapngtool will understand this. Output is appended to existing files. Recommended tools to show additional 802.11 fields or to decrypt WiFi traffic: Wireshark and/or tshark Recommended tool to filter converted hash by several options: hcxhashtool Recommended tool to get default or standard PSKs: hcxpsktool Recommended tool to calculate wordlists based on ESSID: hcxeiutool Recommended tools to retrieve PSK from hash: hashcat, JtR</p>
