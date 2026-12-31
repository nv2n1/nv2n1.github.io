---

title: "aircrack-ng(1)"
name: "aircrack-ng"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aircrack-ng/"
description: "aircrack-ng – a 802.11 WEP / WPA-PSK key cracker"
---

<p>aircrack-ng – a 802.11 WEP / WPA-PSK key cracker</p> <h2>SYNOPSIS</h2>
<pre><code>aircrack-ng [options] &lt;input file(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>aircrack-ng</b> is an 802.11 WEP, 802.11i WPA/WPA2, and 802.11w WPA2 key cracking program.</p>
<p>It can recover the WEP key once enough encrypted packets have been captured with airodump-ng. This part of the aircrack-ng suite determines the WEP key using two fundamental methods. The first method is via the PTW approach (Pyshkin, Tews, Weinmann). The main advantage of the PTW approach is that very few data packets are required to crack the WEP key. The second method is the FMS/KoreK method. The FMS/KoreK method incorporates various statistical attacks to discover the WEP key and uses these in combination with brute forcing.</p>
<p>Additionally, the program offers a dictionary method for determining the WEP key. For cracking WPA/WPA2 pre-shared keys, a wordlist (file or stdin) or an airolib-ng has to be used.</p> <h2>INPUT FILES</h2>
<dl> 
<dt>Capture files (.cap, .pcap), IVS (.ivs) or Hashcat HCCAPX files (.hccapx)</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>Common options:</b></dt> 
 
<dt><i>-a &lt;amode&gt;</i></dt> 
<dd>Force the attack mode: 1 or wep for WEP (802.11) and 2 or wpa for WPA/WPA2 PSK (802.11i and 802.11w).</dd> 
<dt><i>-e &lt;essid&gt;</i></dt> 
<dd>Select the target network based on the ESSID. This option is also required for WPA cracking if the SSID is cloaked. For SSID containing special characters, see https://www.aircrack-ng.org/doku.php?id=faq#how_to_use_spaces_double_quote_and_single_quote_etc_in_ap_names</dd> 
<dt><i>-b &lt;bssid&gt; or --bssid &lt;bssid&gt;</i></dt> 
<dd>Select the target network based on the access point MAC address.</dd> 
<dt><i>-p &lt;nbcpu&gt;</i></dt> 
<dd>Set this option to the number of CPUs to use (only available on SMP systems) for cracking the key/passphrase. By default, it uses all available CPUs</dd> 
<dt><i>-q</i></dt> 
<dd>If set, no status information is displayed.</dd> 
<dt><i>-C &lt;macs&gt; or --combine &lt;macs&gt;</i></dt> 
<dd>Merges all those APs MAC (separated by a comma) into a virtual one.</dd> 
<dt><i>-l &lt;file&gt;</i></dt> 
<dd>Write the key into a file. Overwrites the file if it already exists.</dd> 
<dt><b>Static WEP cracking options:</b></dt> 
 
<dt><i>-c</i></dt> 
<dd>Search alphanumeric characters only.</dd> 
<dt><i>-t</i></dt> 
<dd>Search binary coded decimal characters only.</dd> 
<dt><i>-h</i></dt> 
<dd>Search the numeric key for Fritz!BOX</dd> 
<dt><i>-d &lt;mask&gt; or --debug &lt;mask&gt;</i></dt> 
<dd>Specify mask of the key. For example: A1:XX:CF</dd> 
<dt><i>-m &lt;maddr&gt;</i></dt> 
<dd>Only keep the IVs coming from packets that match this MAC address. Alternatively, use -m ff:ff:ff:ff:ff:ff to use all and every IVs, regardless of the network (this disables ESSID and BSSID filtering).</dd> 
<dt><i>-n &lt;nbits&gt;</i></dt> 
<dd>Specify the length of the key: 64 for 40-bit WEP, 128 for 104-bit WEP, etc., until 512 bits of length. The default value is 128.</dd> 
<dt><i>-i &lt;index&gt;</i></dt> 
<dd>Only keep the IVs that have this key index (1 to 4). The default behavior is to ignore the key index in the packet, and use the IV regardless.</dd> 
<dt><i>-f &lt;fudge&gt;</i></dt> 
<dd>By default, this parameter is set to 2. Use a higher value to increase the bruteforce level: cracking will take more time, but with a higher likelihood of success.</dd> 
<dt><i>-k &lt;korek&gt;</i></dt> 
<dd>There are 17 KoreK attacks. Sometimes one attack creates a huge false positive that prevents the key from being found, even with lots of IVs. Try -k 1, -k 2, ... -k 17 to disable each attack selectively.</dd> 
<dt><i>-x or -x0</i></dt> 
<dd>Disable last keybytes bruteforce (not advised).</dd> 
<dt><i>-x1</i></dt> 
<dd>Enable last keybyte bruteforcing (default)</dd> 
<dt><i>-x2</i></dt> 
<dd>Enable last two keybytes bruteforcing.</dd> 
<dt><i>-X</i></dt> 
<dd>Disable bruteforce multithreading (SMP only).</dd> 
<dt><i>-s</i></dt> 
<dd>Shows ASCII version of the key at the right of the screen.</dd> 
<dt><i>-y</i></dt> 
<dd>This is an experimental single brute-force attack which should only be used when the standard attack mode fails with more than one million IVs.</dd> 
<dt><i>-z</i></dt> 
<dd>Uses PTW (Andrei Pyshkin, Erik Tews and Ralf-Philipp Weinmann) attack (default attack).</dd> 
<dt><i>-P &lt;num&gt; or --ptw-debug &lt;num&gt;</i></dt> 
<dd>PTW debug: 1 Disable klein, 2 PTW.</dd> 
<dt><i>-K</i></dt> 
<dd>Use KoreK attacks instead of PTW.</dd> 
<dt><i>-D or --wep-decloak</i></dt> 
<dd>WEP decloak mode.</dd> 
<dt><i>-1 or --oneshot</i></dt> 
<dd>Run only 1 try to crack key with PTW.</dd> 
<dt><i>-M &lt;num&gt;</i></dt> 
<dd>Specify maximum number of IVs to use.</dd> 
<dt><i>-V or --visual-inspection</i></dt> 
<dd>Run in visual inspection mode. Can only be used when using KoreK.</dd> 
<dt><b>WEP and WPA-PSK cracking options</b></dt> 
 
<dt><i>-w &lt;words&gt;</i></dt> 
<dd>Path to a dictionary file for wpa cracking. Separate filenames with comma when using multiple dictionaries. Specify &quot;-&quot; to use stdin. Here is a list of wordlists: https://www.aircrack-ng.org/doku.php?id=faq#where_can_i_find_good_wordlists In order to use a dictionary with hexadecimal values, prefix the dictionary with &quot;h:&quot;. Each byte in each key must be separated by ':'. When using with WEP, key length should be specified using -n.</dd> 
<dt><i>-N &lt;file&gt; or --new-session &lt;file&gt;</i></dt> 
<dd>Create a new cracking session. It allows one to interrupt cracking session and restart at a later time (using -R or --restore-session). Status files are saved every 10 minutes. It does not overwrite existing session file.</dd> 
<dt><i>-R &lt;file&gt; or --restore-session &lt;file&gt;</i></dt> 
<dd>Restore and continue a previously saved cracking session. This parameter is to be used alone, no other parameter should be specified when starting aircrack-ng (all the required information is in the session file).</dd> 
<dt><b>WPA-PSK options:</b></dt> 
 
<dt><i>-E &lt;file&gt;</i></dt> 
<dd>Create Elcomsoft Wireless Security Auditor (EWSA) Project file v3.02.</dd> 
<dt><i>-j &lt;file&gt;</i></dt> 
<dd>Create Hashcat v3.6+ Capture file (HCCAPX).</dd> 
<dt><i>-J &lt;file&gt;</i></dt> 
<dd>Create Hashcat Capture file (HCCAP).</dd> 
<dt><i>-S</i></dt> 
<dd>WPA cracking speed test.</dd> 
<dt><i>-Z &lt;sec&gt;</i></dt> 
<dd>WPA cracking speed test execution length in seconds.</dd> 
<dt><i>-r &lt;database&gt;</i></dt> 
<dd>Path to the airolib-ng database. Cannot be used with '-w'.</dd> 
<dt><b>SIMD selection:</b></dt> 
 
<dt><i>--simd=&lt;option&gt;</i></dt> 
<dd>Aircrack-ng automatically loads and uses the fastest optimization based on instructions available for your CPU. This options allows one to force another optimization. Choices depend on the CPU and the following are all the possibilities that may be compiled regardless of the CPU type: generic, sse2, avx, avx2, avx512, neon, asimd, altivec, power8.</dd> 
<dt><i>--simd-list</i></dt> 
<dd>Shows a list of the available SIMD architectures, separated by a space character. Aircrack-ng automatically selects the fastest optimization and thus it is rarely needed to use this option. Use case would be for testing purposes or when a &quot;lower&quot; optimization, such as &quot;generic&quot;, is faster than the automatically selected one. Before forcing a SIMD architecture, verify that the instruction is supported by your CPU, using -u.</dd> 
<dt><b>Other options:</b></dt> 
 
<dt><i>-H or --help</i></dt> 
<dd>Show help screen</dd> 
<dt><i>-u or --cpu-detect</i></dt> 
<dd>Provide information on the number of CPUs and SIMD support</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Adam Cecile &lt;gandalf@le-vert.net&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-airbase-ng/">airbase-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-aireplay-ng/">aireplay-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airmon-ng/">airmon-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng/">airodump-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng-oui-update/">airodump-ng-oui-update</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airserv-ng/">airserv-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airtun-ng/">airtun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-besside-ng/">besside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-easside-ng/">easside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-tkiptun-ng/">tkiptun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-wesside-ng/">wesside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/1-airdecap-ng/">airdecap-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecloak-ng/">airdecloak-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airolib-ng/">airolib-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-besside-ng-crawler/">besside-ng-crawler</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-buddy-ng/">buddy-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-ivstools/">ivstools</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-kstats/">kstats</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-makeivs-ng/">makeivs-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-packetforge-ng/">packetforge-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-wpaclean/">wpaclean</a>(1)</b> <br/> <b>airventriloquist(8)</b></p>
