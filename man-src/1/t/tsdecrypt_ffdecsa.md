---
title: "tsdecrypt_ffdecsa(1)"
name: "tsdecrypt_ffdecsa"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsdecrypt_ffdecsa/"
description: "tsdecrypt – Decrypt mpeg transport stream."
---

<p>tsdecrypt – Decrypt mpeg transport stream.</p> <h2>SYNOPSIS</h2>
<pre><code>tsdecrypt [options]</code></pre><h2>DESCRIPTION</h2>
<p>tsdecrypt reads incoming mpeg transport stream over UDP/RTP or file and then decrypts it by after retriving code words from OSCAM or similar CAMD server. tsdecrypt communicates with CAM server using cs378x (camd35 over tcp) protocol or newcamd protocol.</p>  <h2>MAIN OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--ident</b> &lt;ident&gt;</dt> 
<dd>Set ident that will be used when logging to syslog. The preferred format for the ident is PROVIDER/CHANNEL.</dd> 
<dt><b>-d</b>, <b>--daemon</b> &lt;pidfile&gt;</dt> 
<dd>When started become a daemon and write pid file to &lt;pidfile&gt;.</dd> 
<dt><b>-N</b>, <b>--notify-program</b> &lt;program&gt;</dt> 
<dd>Execute <b>&lt;program&gt;</b> when predefined events happen. In order for this option to work <b>--ident</b> should also be used. <p>You can use <b>notify-script.example</b> file as notification program and an example on how to create your own notification script.</p> <p>See <b>EVENTS</b> section for detailed description of the events.</p> </dd> 
<dt><b>-S</b>, <b>--syslog</b></dt> 
<dd>Write log messages to local syslog.</dd> 
<dt><b>-l</b>, <b>--syslog-host</b> &lt;addr&gt;</dt> 
<dd>Set syslog host. tsdecrypt sends messages to this host over tcp in syslog compatible format. syslog-ng was tested as receiving syslog server.</dd> 
<dt><b>-L</b>, <b>--syslog-port</b> &lt;port&gt;</dt> 
<dd>Syslog server port. The default value is <b>514</b>.</dd> 
<dt><b>-F</b>, <b>--log-file</b> &lt;filename&gt;</dt> 
<dd>Write logging data to &lt;filename&gt;. This option can be used along with syslog.</dd> 
<dt><b>-D</b>, <b>--debug</b> &lt;level&gt;</dt> 
<dd>Set message debug level. Currently there are five message levels. 0 = default messages, 1 = show PSI tables, 2 = show EMMs 3 = show duplicate ECMs, 4 = packet debug. 5 = packet debug + mpeg ts packet dump. Setting higher level enables the levels bellow.</dd> 
<dt><b>-j</b>, <b>--pid-report</b></dt> 
<dd>When this option is used, tsdecrypt on exit reports how much packets were received on each PID.</dd> 
<dt><b>-b</b>, <b>--bench</b></dt> 
<dd>Bechmark the CSA decryption. The benchmark is single threaded. If you want to fully test your CPU, run couple of tsdecrypts in parallel.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show program help.</dd>
</dl> <h2>INPUT OPTIONS</h2>
<dl> 
<dt><b>-I</b>, <b>--input</b> &lt;source&gt;</dt> 
<dd>Where to read from. tsdecrypt supports input from file (-I file://file.ts), IPv4 multicast/unicast addresses (-I 224.0.0.1:5000) or IPv6 multicast/unicast addresses (-I [ff01::1111]:5000). By default tsdecrypt reads from <b>stdin</b>.</dd> 
<dt><b>-1</b>, <b>--input-source</b> &lt;ipaddr&gt;</dt> 
<dd>Set multicast input source address using IP_ADD_SOURCE_MEMBERSHIP. This works only for IPv4 multicast. The default value is 0.0.0.0 (do not apply source filtering).</dd> 
<dt><b>-R</b>, <b>--input-rtp</b></dt> 
<dd>When reading from multicast assume the input is RTP stream. NOTE: No RTP processing/reordering of packets is done. The 12 byte RTP header is just stripped out and the stream is then processed as normal mpeg transport stream over UDP multicast.</dd> 
<dt><b>-z</b>, <b>--input-ignore-disc</b></dt> 
<dd>Do not report input discontinuity or RTP discontinuity errors.</dd> 
<dt><b>-M</b>, <b>--input-service</b> &lt;service_id&gt;</dt> 
<dd>Choose the service id. This option must be used when the input is MPTS in order to select the correct service (program). If the input is MPTS and <b>--input-service</b> is not used, tsdecrypt chooses the last service listed in PAT.</dd> 
<dt><b>-T</b>, <b>--input-buffer</b> &lt;miliseconds&gt;</dt> 
<dd>Use this option to delay the decoding for certain amount of milliseconds. This allows tsdecrypt to decode services even if OSCAM returns code word too late. For example SkyUK sends code words ~700 ms before it starts using them. This means that if OSCAM is unable to return code word in less than 700 ms the decryption will fail for a small amount of time. Setting --input-buffer 1000 will solve the problem in this case.</dd> 
<dt><b>-W</b>, <b>--input-dump</b> &lt;filename&gt;</dt> 
<dd>Save input stream in &lt;filename&gt;. If the input is RTP, the file will contain the data without RTP headers (pure mpeg transport stream). Easiest way to save the input is using command line like the following: <p>tsdecrypt -I 239.78.78.78:5000 -O /dev/null -s 0.0.0.0 -W file.ts</p> </dd>
</dl> <h2>OUTPUT OPTIONS</h2>
<dl> 
<dt><b>-O</b>, <b>--output</b> &lt;dest&gt;</dt> 
<dd>Output decrypted stream to &lt;dest&gt;. The destination can be IPv4 multicast address (-O 239.0.0.1:5000), IPv6 mulicast address (-O [ff01::2222]:5000), hostname that resolves to IPv4/IPv6 address (-O example.com:5000) or file. When the output is file, the file name should be prefixed with file:// (-O file://out.ts)if it doesn't contain / symbol. The default output is <b>stdout</b>.</dd> 
<dt><b>-o</b>, <b>--output-intf</b> &lt;value&gt;</dt> 
<dd>Set multicast output interface. The value can be IPv4 address of the output interface (default: 0.0.0.0 /any/) or in the case of IPv6 the interface number (default: -1 /any/).</dd> 
<dt><b>-t</b>, <b>--output-ttl</b></dt> 
<dd>Set multicast ttl. The default value is <b>1</b>.</dd> 
<dt><b>-g</b>, <b>--output-tos</b></dt> 
<dd>Set TOS value of output packets. The default is not to set any specific TOS.</dd> 
<dt><b>-r</b>, <b>--output-rtp</b></dt> 
<dd>Enable RTP output. The default output is standard MPEG TS over UDP, this option enables tsdecrypt to output RTP packets.</dd> 
<dt><b>-k</b>, <b>--output-rtp-ssrc</b> &lt;ssrc&gt;</dt> 
 
<dt><b>-u</b>, <b>--no-output-on-error</b></dt> 
<dd>Filter all output when there is no valid code word.</dd> 
<dt><b>-p</b>, <b>--no-output-filter</b></dt> 
<dd>Disable output filtering. By default the output filter is enabled and only PAT/PMT/SDT and data packets are left in the output. Everything else not mentioned in PMT like NIT, EIT, TDT tables and unknown pids is removed.</dd> 
<dt><b>-y</b>, <b>--output-nit-pass</b></dt> 
<dd>Pass through NIT packets when output filtering is enabled.</dd> 
<dt><b>-w</b>, <b>--output-eit-pass</b></dt> 
<dd>Pass through EIT (EPG) packets when output filtering is enabled.</dd> 
<dt><b>-x</b>, <b>--output-tdt-pass</b></dt> 
<dd>Pass through TDT/TOT packets when output filtering is enabled.</dd>
</dl> <h2>CA OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--ca-system</b> &lt;ca_sys&gt;</dt> 
<dd>Process input EMM/ECM from &lt;ca_sys&gt;. Currently tested and working CA systems are <b>CONAX</b>, <b>CRYPTOWORKS</b>, <b>IRDETO</b>, <b>VIACCESS</b>, <b>MEDIAGUARD</b> (<b>SECA</b>) and <b>VIDEOGUARD</b> (<b>NDS</b>), <b>NAGRA</b>, <b>BULCRYPT</b>, <br/> <b>GRIFFIN</b> and <b>DGCRYPT</b>. Other supported CA system that you can choose but is not tested is <b>DRECRYPT</b>. The default <b>&lt;ca_sys&gt;</b> is <b>CONAX</b>. You can override the default CAS CAIDs by using <b>--caid</b> parameter.</dd> 
<dt><b>-C</b>, <b>--caid</b> &lt;caid&gt;</dt> 
<dd>Directly set CAID. This is useful if you have couple of CA streams from one CA but with different CAIDs or CAS that is unsupported by <b>--ca-system</b> parameter.</dd> 
<dt><b>-Y</b>, <b>--const-cw</b> &lt;code_word&gt;</dt> 
<dd>Set constant code word to be used for decryption. The <b>&lt;code_word&gt;</b> should contain 32 hex chars. For example using <b>a1a2a3a4a5a6a7a8b1b2b3b4b5b6b7b8</b> as parameter will set even code word to <b>a1a2a3a4a5a6a7a8</b> and odd code word to <b>b1b2b3b4b5b6b7b8</b>.</dd> 
<dt><b>-Q</b>, <b>--biss-key</b> &lt;biss_key&gt;</dt> 
<dd>Set BISS key to be used for decryption. The <b>&lt;biss_key&gt;</b> should contain 12 chars (hex). For example <b>112233445566</b> is valid BISS key. If the BISS key contains 16 chars this means that the key CRC is embeded in the key. These keys are also supported (they are the same as using constant code word with same code words for even and odd keys).</dd>
</dl> <h2>CAMD OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--camd-proto</b> &lt;protocol&gt;</dt> 
<dd>Set CAMD server protocol. Valid protocols are <b>CS378X</b> and <b>NEWCAMD</b>. If this option is not used the default protocol is <b>CS378X</b> (camd35 over tcp).</dd> 
<dt><b>-s</b>, <b>--camd-server</b> &lt;hostname[:port]&gt;</dt> 
<dd>Set CAMD server address. You can use IPv4/IPv6 address or hostname. If the port is not set then <b>2233</b> is used as default port. 2233 is the default port for CS378X protocol but for NEWCAMD protocol you probably should choose other port number. To set static IPv6 address you have to put in in brackets (<b>[]</b>) for example: <b>[1234::5678]:2233</b></dd> 
<dt><b>-U</b>, <b>--camd-user</b> &lt;username&gt;</dt> 
<dd>Set CAMD user name. The default is <b>user</b>.</dd> 
<dt><b>-P</b>, <b>--camd-pass</b> &lt;password&gt;</dt> 
<dd>Set CAMD user password. The default is <b>pass</b>.</dd> 
<dt><b>-B</b>, <b>--camd-des-key</b> &lt;des_key&gt;</dt> 
<dd>Set DES key used by NEWCAMD protocol. The default is <b>0102030405060708091011121314</b>.</dd> 
<dt><b>-4</b>, <b>--ipv4</b></dt> 
<dd>Connect to CAMD server using only IPv4 addresses of the server. IPv6 addresses would be are ignorred.</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>Connect to CAMD server using only IPv6 addresses of the server. IPv4 addresses would be are ignorred.</dd>
</dl> <h2>EMM OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--emm</b></dt> 
<dd>Enable sending EMM's to CAMD for processing. By default EMM processing is <b>disabled</b> and only ECM are processed.</dd> 
<dt><b>-Z</b>, <b>--emm-pid</b> &lt;pid&gt;</dt> 
<dd>Set EMM pid manually. This option is useful for services that have couple of EMM streams from one CA system. Without this option tsdecrypt always chooses the first stream from the chosen CA system.</dd> 
<dt><b>-E</b>, <b>--emm-only</b></dt> 
<dd>Disable ECM processing and stream output. This option is useful if the EMM stream has very high rate and is interfering with ECM processing. Using --emm-only you can run special tsdecrypt dedicated only to keeping card entitlements up to date.</dd> 
<dt><b>-f</b>, <b>--emm-report-time</b> &lt;seconds&gt;</dt> 
<dd>Set interval for EMM reports. The default is <b>60</b> seconds. Set to <b>0</b> to disable EMM reports.</dd> 
<dt><b>-a</b>, <b>--emm-filter</b> &lt;filter_definition&gt;</dt> 
<dd>Add EMM filter described by &lt;filter_definition&gt;. EMM filters are useful if you want to limit the number of EMMs that should reach your CAMD server. The basic <b>&lt;filter_defintion&gt;</b> is <b>Command/Settings</b> where the commands are: <b>accept_all</b>, <b>reject_all</b>, <b>accept</b> and <b>reject</b>. <p>For more information about filtering and for example filters, please read <b>FILTERING</b> file that comes with tsdecrypt. This option can be used multiple times to define up to <b>16</b> different filters.</p> </dd>
</dl> <h2>ECM OPTIONS</h2>
<dl> 
<dt><b>-X</b>, <b>--ecm-pid</b> &lt;pid&gt;</dt> 
<dd>Set ECM pid manually. This option is useful for services that have couple of ECM streams from one CA system. Without this option tsdecrypt always chooses the first stream from the chosen CA system. Run tsdecrypt with --debug 2 and look at CA descriptors in PMT to see what CA streams are available.</dd> 
<dt><b>-v</b>, <b>--ecm-only</b></dt> 
<dd>Process ECMs but do not decode the input stream. This option is useful if you just want to populate you OSCAM DCW cache but do not want to waste CPU time on stream decoding.</dd> 
<dt><b>-H</b>, <b>--ecm-report-time</b> &lt;seconds&gt;</dt> 
<dd>Set interval for ECM reports. The default is <b>60</b> seconds. Set to <b>0</b> to disable ECM reports.</dd> 
<dt><b>-G</b>, <b>--ecm-irdeto-type</b> &lt;int&gt;</dt> 
<dd>Set the index of the IRDETO ECM stream. <b>NOTE: This option is deprecated,</b> <b>better use --ecm-irdeto-chid</b>.</dd> 
<dt><b>-2</b>, <b>--ecm-irdeto-chid</b> &lt;int&gt;</dt> 
<dd>IRDETO CA sends ECMs mixed in single stream on single PID. In order to select the correct ECM stream the so called CHID number is used. Oscam reports what CHIDs are activated in your card and tsdecrypt allows you to set the correct CHID number using this option. tsderypt reports what CHIDs are available in the incoming ECM stream. The CHID is 16-bit number (0x0000 - 0xffff).</dd> 
<dt><b>-K</b>, <b>--ecm-no-log</b></dt> 
<dd>Disable logging of ECMs and code words. Code word errors and stats reports are not affected by this option.</dd> 
<dt><b>-J</b>, <b>--cw-warn-time</b> &lt;seconds&gt;</dt> 
<dd>After how much seconds to warn if valid code word was not received. The default is <b>60</b> seconds. Set to <b>0</b> to disable the warning.</dd> 
<dt><b>-q</b>, <b>--ecm-and-emm-only</b></dt> 
<dd>Process ECMs and EMMs but do not decode the input stream. This option combines --ecm-only and --emm-only options. Use it if you want to populate your OSCAM DCW cache and keep your card entitlements updated but do not want to waste CPU time on stream decoding.</dd>
</dl> <h2>DEBUG OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--ecm-file</b> &lt;file.txt&gt;</dt> 
<dd>Read ECM from text file and send it to CAMD server for processing. This option must be used along with <b>--caid</b> and <b>--input-service</b> options. <p>The file should be normal text file, the format of the file is described bellow.</p> </dd> 
<dt><b>-m</b>, <b>--emm-file</b> &lt;file.txt&gt;</dt> 
<dd>Read EMM from text file and send it to CAMD server for processing. This option must be used along with <b>--caid</b> and <b>--input-service</b> options. <p>Bellow is an example text file, lines starting with # are ignored and also 0x prefixes are ignored. Any other symbol in the file is processed as hex number. An example file might look like this:</p>  <pre>    # comment
    aa bb cc dd ee
    ff 01 02 03 04
    # Other comment
    0x05 0x06 0x07</pre>  </dd>
</dl> <h2>EVENTS</h2>
<p>Notification events are sent when <b>--notify-program</b> and <b>--ident</b> options are used. The event parameters are set as environmental variables before executing the external notification program. The variables are:</p>
<p> <br/> <b>_TS</b> Unix timestamp of the event. <br/> <b>_IDENT</b> tsdecrypt ident parameter with &quot;/&quot; replaced by &quot;-&quot;. <br/> <b>_MESSAGE_ID</b> Event message id (for example START, STOP, etc...). <br/> <b>_MESSAGE_MSG</b> Event message id with &quot;_&quot; replaced by &quot; &quot;. <br/> <b>_MESSAGE_TEXT</b> Event message text. Human readable event message.</p>
<p>currently defined events are:</p>
<p> <br/> <b>START</b> tsdecrypt was started.</p>
<p> <br/> <b>CODE_WORD_OK</b> Valid code word was received and decryption is <br/> working ok.</p>
<p> <br/> <b>NO_CODE_WORD</b> No valid code word was received for X seconds. The <br/> decryption process have been suspended until valid <br/> code word is received.</p>
<p> <br/> <b>NO_EMM_RECEIVED</b> No EMM packet have been received for X seconds.</p>
<p> <br/> <b>INPUT_TIMEOUT</b> There was no data on the input.</p>
<p> <br/> <b>INPUT_OK</b> The data have appeared on the input.</p>
<p> <br/> <b>STOP</b> tsdecrypt was stopped.</p>
<p>See <b>notify-script.example</b> for an example on how to create external notification program.</p> <h2>EXAMPLES</h2>
<p>To get a quick start here are some example command lines. The default CA system is set to CONAX, you can change it using <b>--ca-system</b> parameter.</p>
<pre>   # Decrypt multicast stream from 239.0.50.11:5000 using 10.0.1.1:2233
   # as camd server and output decrypted result to 239.78.78.78:5000
   tsdecrypt --camd-server 10.0.1.1 \
       --input 239.0.50.11:5000 --output 239.78.78.78:5000
   # Same as above but enable EMM processing
   tsdecrypt --emm --camd-server 10.0.1.1:2233 \
       --input 239.0.50.11:5000 --output 239.78.78.78:5000
   # Same as above but do not filter output stream thus allowing
   # EIT/TOT/NIT, etc tables to passthrough
   tsdecrypt --no-output-filter --emm --camd-server 10.0.1.1 \
       --input 239.0.50.11:5000 --output 239.78.78.78:5000
   # Choose program/service_id to decrypt. Useful when the input is MPTS
   tsdecrypt --camd-server 10.0.1.1 --input-service 1234 \
       --input 239.0.50.11:5000 --output 239.78.78.78:5000
   # Read stream over RTP and process VIACCESS encoded channel
   tsdecrypt --ca-system VIACCESS --emm --camd-server 10.0.1.1:2233 \
       --input-rtp --input 239.0.50.11:5000 --output 239.78.78.78:5000
   # Decrypt stream encypted with CAID 0x0963 (NDS, sky)
   tsdecrypt --camd-server 10.0.1.1 --ca-system NDS --caid 0x0963 \
       --input 239.0.50.11:5000 --output 239.78.78.78:5000
   # Send only EMMs to OSCAM for CAID 0x0963 (NDS, sky)
   tsdecrypt --camd-server 10.0.1.1 --emm-only --caid 0x0963 \
       --input 239.0.50.11:5000 --output /dev/null
   # Decrypt stream encypted with CAID 0x5581 (Bulcrypt)
   tsdecrypt --camd-server 10.0.1.1 --caid 0x5581 \
       --input 239.0.50.11:5000 --output 239.78.78.78:5000
   # Decrypt BISS encrypted stream
   tsdecrypt --biss-key 0x112233445566 --input 239.0.50.11:5000 \
       --output 239.78.78.78:5000
   # Decrypt file encypted with constant code word
   tsdecrypt --const-cw 0x00000000000000001111111111111111 \
       --input encrypted-file.ts --output file://decrypted-file.ts
   # Send ECM from file
   tsdecrypt --ecm-file ecm.txt --caid 0x5581 --input-service 12345 \
       --camd-server example.com
   # Decrypt IRDETO stream from Raduga (CHID == 0x0015)
   tsdecrypt --input 239.0.50.11:5000 --output 239.78.78.78:5000 \
             --camd-server example.com \
             --ca-system IRDETO --caid 0x0652 --ecm-irdeto-chid 0x0015</pre> <h2>SEE ALSO</h2>
<p>See the README file for more information. If you have questions, remarks, problems or you just want to contact the developer, write to: <br/> <i>georgi@unixsol.org</i></p>
<dl> 
<dt>For more info, see the website at</dt> 
<dd><i>http://georgi.unixsol.org/programs/tsdecrypt/</i></dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Georgi Chorbadzhiyski &lt;<b>georgi@unixsol.org</b>&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
