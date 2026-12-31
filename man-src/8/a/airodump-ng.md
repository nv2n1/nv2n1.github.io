---
title: "airodump-ng(8)"
name: "airodump-ng"
section: "8"
letter: "a"
url: "/docs/linux/man/8-airodump-ng/"
description: "airodump-ng – a wireless packet capture tool for aircrack-ng"
---

<p>airodump-ng – a wireless packet capture tool for aircrack-ng</p> <h2>SYNOPSIS</h2>
<pre><code>airodump-ng [options] &lt;interface name&gt;[,&lt;interface name&gt;,...]</code></pre><h2>DESCRIPTION</h2>
<p><b>airodump-ng</b> is used for packet capturing of raw 802.11 frames for the intent of using them with aircrack-ng. If you have a GPS receiver connected to the computer, airodump-ng is capable of logging the coordinates of the found access points. Additionally, airodump-ng writes out a text file containing the details of all access points and clients seen.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-H, --help</i></dt> 
<dd>Shows the help screen.</dd> 
<dt><i>-i, --ivs</i></dt> 
<dd>It only saves IVs (only useful for cracking). If this option is specified, you have to give a dump prefix (--write option)</dd> 
<dt><i>-g, --gpsd</i></dt> 
<dd>Indicate that airodump-ng should try to use GPSd to get coordinates.</dd> 
<dt><i>-w &lt;prefix&gt;, --write &lt;prefix&gt;</i></dt> 
<dd>Is the dump file prefix to use. If this option is not given, it will only show data on the screen. Beside this file a CSV file with the same filename as the capture will be created.</dd> 
<dt><i>-e, --beacons</i></dt> 
<dd>It will record all beacons into the cap file. By default it only records one beacon for each network.</dd> 
<dt><i>-u &lt;secs&gt;, --update &lt;secs&gt;</i></dt> 
<dd>Delay &lt;secs&gt; seconds delay between display updates (default: 1 second). Useful for slow CPU.</dd> 
<dt><i>-A, --showack</i></dt> 
<dd>Prints ACK/CTS/RTS statistics. Helps in debugging and general injection optimization. It is indication if you inject, inject too fast, reach the AP, the frames are valid encrypted frames. Allows one to detect &quot;hidden&quot; stations, which are too far away to capture high bitrate frames, as ACK frames are sent at 1Mbps.</dd> 
<dt><i>-h</i></dt> 
<dd>Hides known stations for --showack.</dd> 
<dt><i>-f &lt;msecs&gt;</i></dt> 
<dd>Time in milliseconds between hopping channels.</dd> 
<dt><i>-B &lt;secs&gt;, --berlin &lt;secs&gt;</i></dt> 
<dd>Time before removing the AP/client from the screen when no more frames are received (Default: 120 seconds). See airodump-ng source for the history behind this option ;).</dd> 
<dt><i>-c &lt;channel&gt;[,&lt;channel&gt;[,...]], --channel &lt;channel&gt;[,&lt;channel&gt;[,...]]</i></dt> 
<dd>Indicate the channel(s) to listen to. By default airodump-ng hops on all 2.4GHz channels.</dd> 
<dt><i>-O, --ignore-other-chans</i></dt> 
<dd>Ignore access points on channels other than the selected one(s). Requires --channel (or -c).</dd> 
<dt><i>-C &lt;freq&gt;[,&lt;freq&gt;[,...]]</i></dt> 
<dd>Indicates the frequencies to listen to. By default airodump-ng hops on all 2.4GHz channels.</dd> 
<dt><i>-b &lt;abg&gt;, --band &lt;abg&gt;</i></dt> 
<dd>Indicate the band on which airodump-ng should hop. It can be a combination of 'a', 'b' and 'g' letters ('b' and 'g' uses 2.4GHz and 'a' uses 5GHz). Incompatible with --channel option.</dd> 
<dt><i>-s &lt;method&gt;, --cswitch &lt;method&gt;</i></dt> 
<dd>Defines the way airodump-ng sets the channels when using more than one card. Valid values: 0 (FIFO, default value), 1 (Round Robin) or 2 (Hop on last).</dd> 
<dt><i>-2, --ht20</i></dt> 
<dd>Set the channel to be in HT20 (802.11n).</dd> 
<dt><i>-3, --ht40+</i></dt> 
<dd>Set the channel to be in HT40+ (802.11n). It requires the frequency 20MHz above to be available (4 channels above) and thus some channels are not usable in HT40+. Only channels up to 7 are available in HT40+ in the US (and 9 in most of Europe).</dd> 
<dt><i>-5, --ht40-</i></dt> 
<dd>Set the channel to be in HT40- (802.11n). It requires the frequency 20MHz below to be available (4 channels be)low and thus some channels are not usable in HT40-. In 2.4GHz, HT40- channels start at channel 5.</dd> 
<dt><i>-r &lt;file&gt;</i></dt> 
<dd>Reads packet from a file.</dd> 
<dt><i>-T, --real-time</i></dt> 
<dd>While reading frames from a file specified with '-r &lt;file&gt;', simulate the arrival rate of them, as if they were &quot;live&quot;.</dd> 
<dt><i>-x &lt;msecs&gt;</i></dt> 
<dd>Active Scanning Simulation (send probe requests and parse the probe responses).</dd> 
<dt><i>-M, --manufacturer</i></dt> 
<dd>Display a manufacturer column with the information obtained from the IEEE OUI list. See <a href="/docs/linux/man/8-airodump-ng-oui-update/">airodump-ng-oui-update</a>(8)</dd> 
<dt><i>-U, --uptime</i></dt> 
<dd>Display APs uptime obtained from its beacon timestamp.</dd> 
<dt><i>-W, --wps</i></dt> 
<dd>Display a WPS column with WPS version, config method(s), AP Setup Locked obtained from APs beacon or probe response (if any).</dd> 
<dt><i>-o &lt;formats&gt;, --output-format &lt;formats&gt;</i></dt> 
<dd>Define the formats to use (separated by a comma). Possible values are: pcap, ivs, csv, gps, kismet, netxml. The default values are: pcap, csv, kismet, kismet-newcore. 'pcap' is for recording a capture in pcap format, 'ivs' is for ivs format (it is a shortcut for --ivs). 'csv' will create an airodump-ng CSV file, 'kismet' will create a kismet csv file and 'kismet-newcore' will create the kismet netxml file. 'gps' is a shortcut for --gps. <br/> These values can be combined with the exception of ivs and pcap.</dd> 
<dt><i>-I &lt;seconds&gt;, --write-interval &lt;seconds&gt;</i></dt> 
<dd>Output file(s) write interval for CSV, Kismet CSV and Kismet NetXML in seconds (minimum: 1 second). By default: 5 seconds. Note that an interval too small might slow down airodump-ng.</dd> 
<dt><i>-K &lt;enable&gt;, --background &lt;enable&gt;</i></dt> 
<dd>Override automatic background detection. Use &quot;0&quot; to force foreground settings and &quot;1&quot; to force background settings. It will not make airodump-ng run as a daemon, it will skip background autodetection and force enable/disable of interactive mode and display updates.</dd> 
<dt><i>--ignore-negative-one</i></dt> 
<dd>Removes the message that says 'fixed channel &lt;interface&gt;: -1'.</dd>
</dl>
<p><b>Filter options:</b></p>
<dl> 
<dt><i>-t &lt;OPN|WEP|WPA|WPA1|WPA2|WPA3|OWE&gt;, --encrypt &lt;OPN|WEP|WPA|WPA1|WPA2|WPA3|OWE&gt;</i></dt> 
<dd>It will only show networks matching the given encryption. Note that WPA is a shortcut for WPA1, WPA2 and WPA3. May be specified more than once: '-t OPN -t WPA2'</dd> 
<dt><i>-d &lt;bssid&gt;, --bssid &lt;bssid&gt;</i></dt> 
<dd>It will only show networks, matching the given bssid. May be specified more than once: '-d 0D:F7:E2:61:C6:6D -d 5B:62:A1:83:00:A8'</dd> 
<dt><i>-m &lt;mask&gt;, --netmask &lt;mask&gt;</i></dt> 
<dd>It will only show networks, matching the given bssid ^ netmask combination. Need --bssid (or -d) to be specified.</dd> 
<dt><i>-a</i></dt> 
<dd>It will only show associated stations. Using in combination with -z won't display any of the stations.</dd> 
<dt><i>-z</i></dt> 
<dd>It will only show unassociated stations. Using in combination with -a won't display any of the stations.</dd> 
<dt><i>-n &lt;int&gt;, --min-packets &lt;int&gt;</i></dt> 
<dd>The minimum number of packets received by an AP before displaying it. Default value: 2.</dd> 
<dt><i>-p &lt;int&gt;, --min-power &lt;int&gt;</i></dt> 
<dd>Filter out APs with PWR less than the specified value (default value: -120).</dd> 
<dt><i>-q &lt;int&gt;, --min-rxq &lt;int&gt;</i></dt> 
<dd>Filter out APs with RXQ less than the specified value (default value: 0). Valid range: 0..100. Requires --channel (or -c) or -C.</dd> 
<dt><i>-N &lt;essid&gt;, --essid &lt;essid&gt;</i></dt> 
<dd>Filter APs by ESSID. May be specified more than once: '-N AP1 -N AP2'</dd> 
<dt><i>-R &lt;regex&gt;, --essid-regex &lt;regex&gt;</i></dt> 
<dd>Filter APs by ESSID using a regular expression.</dd>
</dl> <h2>INTERACTION</h2>
<p><b>airodump-ng</b> can receive and interpret key strokes while running. The following list describes the currently assigned keys and supposed actions:</p>
<dl> 
<dt><i>a</i></dt> 
<dd>Select active areas by cycling through these display options: AP+STA; AP+STA+ACK; AP only; STA only</dd> 
<dt><i>d</i></dt> 
<dd>Reset sorting to defaults (Power)</dd> 
<dt><i>i</i></dt> 
<dd>Invert sorting algorithm</dd> 
<dt><i>m</i></dt> 
<dd>Mark the selected AP or cycle through different colors if the selected AP is already marked</dd> 
<dt><i>o</i></dt> 
<dd>Enable colored display of APs and their stations.</dd> 
<dt><i>p</i></dt> 
<dd>Disable colored display.</dd> 
<dt><i>q</i></dt> 
<dd>Quit program.</dd> 
<dt><i>r</i></dt> 
<dd>(De-)Activate realtime sorting - applies sorting algorithm every time the display will be redrawn</dd> 
<dt><i>s</i></dt> 
<dd>Change column to sort by, which currently includes: First seen; BSSID; PWR level; Beacons; Data packets; Packet rate; Channel; Max. data rate; Encryption; Strongest Ciphersuite; Strongest Authentication; ESSID</dd> 
<dt><i>SPACE</i></dt> 
<dd>Pause display redrawing/ Resume redrawing</dd> 
<dt><i>TAB</i></dt> 
<dd>Enable/Disable scrolling through AP list</dd> 
<dt><i>UP</i></dt> 
<dd>Select the AP prior to the currently marked AP in the displayed list if available</dd> 
<dt><i>DOWN</i></dt> 
<dd>Select the AP after the currently marked AP if available</dd>
</dl>
<p>If an AP is selected or marked, all the connected stations will also be selected or marked with the same color as the corresponding Access Point.</p> <h2>EXAMPLES</h2>
<p><b>airodump-ng</b> -c 9 wlan0mon</p>
<p>Here is an example screenshot:</p>
<p>----------------------------------------------------------------------- <br/> CH 9 ][ Elapsed: 1 min ][ 2007-04-26 17:41 ][ BAT: 2 hours 10 mins ][ WPA handshake: 00:14:6C:7E:40:80 <br/>
</p>
<p>BSSID PWR RXQ Beacons #Data, #/s CH MB ENC CIPHER AUTH ESSID <br/>
</p>
<p>00:09:5B:1C:AA:1D 11 16 10 0 0 11 54. OPN &lt;length: 7&gt; <br/> 00:14:6C:7A:41:81 34 100 57 14 1 9 11 WEP WEP bigbear <br/> 00:14:6C:7E:40:80 32 100 752 73 2 9 54 WPA TKIP PSK teddy <br/>
</p>
<p>BSSID STATION PWR Rate Lost Frames Notes Probes <br/>
</p>
<p>00:14:6C:7A:41:81 00:0F:B5:32:31:31 51 11-11 2 14 bigbear <br/> (not associated) 00:14:A4:3F:8D:13 19 11-11 0 4 mossy <br/> 00:14:6C:7A:41:81 00:0C:41:52:D1:D1 -1 11-2 0 5 bigbear <br/> 00:14:6C:7E:40:80 00:0F:B5:FD:FB:C2 35 36-24 0 99 teddy <br/> ----------------------------------------------------------------------- <br/>
</p>
<dl> 
<dt><i>BSSID</i></dt> 
<dd>MAC address of the access point. In the Client section, a BSSID of &quot;(not associated)&quot; means that the client is not associated with any AP. In this unassociated state, it is searching for an AP to connect with.</dd> 
<dt><i>PWR</i></dt> 
<dd>Signal level reported by the Wi-Fi adapter. Its signification depends on the driver, but as you get closer to the AP or the station, the signal gets higher. It usually is the RSSI (https://en.wikipedia.org/wiki/Received_signal_strength_indication). If the BSSID PWR is -1, then the driver doesn't support signal level reporting. If PWR is -1 for some access points, it means the access point is out of range, however airodump-ng got at least a frame sent to it. If the PWR is -1 for a limited number of stations then this is for a packet which came from the AP to the client but the client transmissions are out of range for your Wi-Fi adapter. Meaning you are hearing only 1/2 of the communication. If all clients have PWR as -1 then it is likely that the driver doesn't support signal level reporting. A strong signal is around -40. An average one is around -55, and a weak one starts around -70. Wi-Fi adapters lower limit (aka receive sensitivity) is often around -80/-90.</dd> 
<dt><i>RXQ</i></dt> 
<dd>Only shown when on a fixed channel. Receive Quality as measured by the percentage of frames (management and data frames) successfully received over the last 10 seconds. It's measured over all management and data frames. That's the clue, this allows you to read more things out of this value. Lets say you got 100 percent RXQ and all 10 (or whatever the rate) beacons per second coming in. Now all of a sudden the RXQ drops below 90, but you still capture all sent beacons. Thus you know that the AP is sending frames to a client but you can't hear the client nor the AP sending to the client (need to get closer). Another thing would be, that you got a 11MB card to monitor and capture frames (say a prism2.5) and you have a very good position to the AP. The AP is set to 54MBit and then again the RXQ drops, so you know that there is at least one 54MBit client connected to the AP.</dd> 
<dt><i>Beacons</i></dt> 
<dd>Number of beacons sent by the AP. Each access point sends about ten beacons per second at the lowest rate (1M), so they can usually be picked up from very far.</dd> 
<dt><i>#Data</i></dt> 
<dd>Number of captured data packets (if WEP, unique IV count), including data broadcast packets.</dd> 
<dt><i>#/s</i></dt> 
<dd>Number of data packets per second measure over the last 10 seconds.</dd> 
<dt><i>CH</i></dt> 
<dd>Channel number (taken from beacon frames). Note: sometimes frames from other channels are captured even if airodump-ng is not hopping, because of radio interference.</dd> 
<dt><i>MB</i></dt> 
<dd>Maximum speed supported by the AP. If MB = 11, it's 802.11b, if MB = 22 it's 802.11b+ and higher rates are 802.11g. The dot (after 54 above) indicates short preamble is supported. 'e' indicates that the network has QoS (802.11e) enabled.</dd> 
<dt><i>ENC</i></dt> 
<dd>Encryption algorithm in use. OPN = no encryption,&quot;WEP?&quot; = WEP or higher (not enough data to choose between WEP and WPA/WPA2), WEP (without the question mark) indicates static or dynamic WEP, and WPA or WPA2 if TKIP or CCMP or MGT is present.</dd> 
<dt><i>CIPHER</i></dt> 
<dd>The cipher detected. One of CCMP, WRAP, TKIP, WEP, WEP40, or WEP104. Not mandatory, but TKIP is typically used with WPA and CCMP is typically used with WPA2. WEP40 is displayed when the key index is greater than 0. The standard states that the index can be 0-3 for 40bit and should be 0 for 104 bit.</dd> 
<dt><i>AUTH</i></dt> 
<dd>The authentication protocol used. One of MGT (WPA/WPA2 using a separate authentication server), SKA (shared key for WEP), PSK (pre-shared key for WPA/WPA2), or OPN (open for WEP).</dd> 
<dt><i>WPS</i></dt> 
<dd>This is only displayed when --wps (or -W) is specified. If the AP supports WPS, the first field of the column indicates version supported. The second field indicates WPS config methods (can be more than one method, separated by comma): USB = USB method, ETHER = Ethernet, LAB = Label, DISP = Display, EXTNFC = External NFC, INTNFC = Internal NFC, NFCINTF = NFC Interface, PBC = Push Button, KPAD = Keypad. Locked is displayed when AP setup is locked.</dd> 
<dt><i>ESSID</i></dt> 
<dd>The so-called &quot;SSID&quot;, which can be empty if SSID hiding is activated. In this case, airodump-ng will try to recover the SSID from probe responses and association requests.</dd> 
<dt><i>STATION</i></dt> 
<dd>MAC address of each associated station or stations searching for an AP to connect with. Clients not currently associated with an AP have a BSSID of &quot;(not associated)&quot;.</dd> 
<dt><i>Rate</i></dt> 
<dd>This is only displayed when using a single channel. The first number is the last data rate from the AP (BSSID) to the Client (STATION). The second number is the last data rate from Client (STATION) to the AP (BSSID).</dd> 
<dt><i>Lost</i></dt> 
<dd>It means lost frames coming from the client. To determine the number of frames lost, there is a sequence field on every non-control frame, so you can subtract the second last sequence number from the last sequence number and you know how many frames you have lost.</dd> 
<dt><i>Notes</i></dt> 
<dd>Additional information about the client, such as captured EAPOL or PMKID.</dd> 
<dt><i>Frames</i></dt> 
<dd>The number of data packets sent by the client.</dd> 
<dt><i>Probes</i></dt> 
<dd>The ESSIDs probed by the client. These are the networks the client is trying to connect to if it is not currently connected.</dd>
</dl>
<p>The first part is the detected access points. The second part is a list of detected wireless clients, stations. By relying on the signal power, one can even physically pinpoint the location of a given station.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Adam Cecile &lt;gandalf@le-vert.net&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-airbase-ng/">airbase-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-aireplay-ng/">aireplay-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airmon-ng/">airmon-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng-oui-update/">airodump-ng-oui-update</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airserv-ng/">airserv-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airtun-ng/">airtun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-besside-ng/">besside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-easside-ng/">easside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-tkiptun-ng/">tkiptun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-wesside-ng/">wesside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/1-aircrack-ng/">aircrack-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecap-ng/">airdecap-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecloak-ng/">airdecloak-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airolib-ng/">airolib-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-besside-ng-crawler/">besside-ng-crawler</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-buddy-ng/">buddy-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-ivstools/">ivstools</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-kstats/">kstats</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-makeivs-ng/">makeivs-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-packetforge-ng/">packetforge-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-wpaclean/">wpaclean</a>(1)</b> <br/> <b>airventriloquist(8)</b></p>
