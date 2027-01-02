---
title: "gnb(8)"
name: "gnb"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnb/"
description: "gnb – gnb command to setup VPN used by opengnb"
---

<p>gnb – gnb command to setup VPN used by opengnb</p> <h2>SYNOPSIS</h2>
<pre><code>gnb [-i IFNAME] -c CONFIG_PATH [OPTION]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>GNB version 1.2.8.1 protocol version 1.1.2</dt> 
 
<dt>registered packet filter: gnb_pf_dump gnb_pf_route gnb_pf_crypto_xor gnb_pf_crypto_arc4</dt> 

</dl> <h2>Command Summary:</h2>
<dl> 
<dt><b>-c</b>, <b>--conf</b></dt> 
<dd>config path</dd> 
<dt><b>-n</b>, <b>--nodeid</b></dt> 
<dd>nodeid</dd> 
<dt><b>-P</b>, <b>--public-index-service</b></dt> 
<dd>run as public index service</dd> 
<dt><b>-I</b>, <b>--index-address</b></dt> 
<dd>index address</dd> 
<dt><b>-a</b>, <b>--node-address</b></dt> 
<dd>node ip address</dd> 
<dt><b>-r</b>, <b>--node-route</b></dt> 
<dd>node route</dd> 
<dt><b>-i</b>, <b>--ifname</b></dt> 
<dd>TUN Device Name, it's gnb_tun in Linux default.</dd> 
<dt><b>-4</b>, <b>--ipv4-only</b></dt> 
<dd>Use IPv4 Only</dd> 
<dt><b>-6</b>, <b>--ipv6-only</b></dt> 
<dd>Use IPv6 Only</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>daemon</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>disabled console output</dd> 
<dt><b>-t</b>, <b>--selftest</b></dt> 
<dd>self test</dd> 
<dt><b>-p</b>, <b>--passcode</b></dt> 
<dd>a hexadecimal string of 32-bit unsigned integer, use to strengthen safety default is 0x9d078107</dd> 
<dt><b>-l</b>, <b>--listen</b></dt> 
<dd>listen address default is '0.0.0.0:9001'</dd> 
<dt><b>-b</b>, <b>--ctl-block</b></dt> 
<dd>ctl block mapper file</dd> 
<dt><b>-e</b>, <b>--es-argv</b></dt> 
<dd>pass-through gnb_es argv</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>verbose mode</dd> 
<dt><b>--node-woker-queue</b></dt> 
<dd>node woker queue length</dd> 
<dt><b>--index-woker-queue</b></dt> 
<dd>index woker queue length</dd> 
<dt><b>--index-service-woker-queue</b></dt> 
<dd>index service woker queue length</dd> 
<dt><b>--port-detect-start</b></dt> 
<dd>port detect start</dd> 
<dt><b>--port-detect-end</b></dt> 
<dd>port detect end</dd> 
<dt><b>--port-detect-range</b></dt> 
<dd>port detect range</dd> 
<dt><b>--mtu</b></dt> 
<dd>TUN Device MTU ipv4：532～1500, ipv6: 1280～1500</dd> 
<dt><b>--crypto</b></dt> 
<dd>ip frame crypto 'xor' or 'arc4' or 'none' default is 'xor'</dd>
</dl>
<p><b>--crypto-key-update-interval</b> crypto key update interval, 'hour' or 'minute' or none default is 'none'</p>
<dl> 
<dt><b>--multi-index-type</b></dt> 
<dd>'simple-fault-tolerant' or 'simple-load-balance' or 'full' default is 'simple-load-balance'</dd> 
<dt><b>--multi-forward-type</b></dt> 
<dd>'simple-fault-tolerant' or 'simple-load-balance' default is 'simple-fault-tolerant'</dd> 
<dt><b>--socket-if-name</b></dt> 
<dd>example: 'eth0', 'eno1', only for unix-like os</dd> 
<dt><b>--address-secure</b></dt> 
<dd>hide part of ip address in logs 'on' or 'off' default is 'on'</dd> 
<dt><b>--if-dump</b></dt> 
<dd>dump the interface data frame 'on' or 'off' default is 'off'</dd> 
<dt><b>--pf-route</b></dt> 
<dd>packet filter route</dd> 
<dt><b>--multi-socket</b></dt> 
<dd>'on' or 'off' default is 'off'</dd> 
<dt><b>--direct-forwarding</b></dt> 
<dd>'on' or 'off' default is 'on'</dd> 
<dt><b>--set-tun</b></dt> 
<dd>'on' or 'off' default is 'on'</dd> 
<dt><b>--index-worker</b></dt> 
<dd>'on' or 'off' default is 'on'</dd> 
<dt><b>--index-service-worker</b></dt> 
<dd>'on' or 'off' default is 'on'</dd> 
<dt><b>--node-detect-worker</b></dt> 
<dd>'on' or 'off' default is 'on'</dd> 
<dt><b>--set-fwdu0</b></dt> 
<dd>'on' or 'off' default is 'on'</dd> 
<dt><b>--pid-file</b></dt> 
<dd>pid file</dd> 
<dt><b>--node-cache-file</b></dt> 
<dd>node address cache file</dd> 
<dt><b>--log-file-path</b></dt> 
<dd>log file path</dd> 
<dt><b>--log-udp4</b></dt> 
<dd>send log to the address ipv4 default is '127.0.0.1:9000'</dd> 
<dt><b>--log-udp-type</b></dt> 
<dd>log udp type 'binary' or 'text' default is 'binary'</dd> 
<dt><b>--console-log-level</b></dt> 
<dd>log console level 0-3</dd> 
<dt><b>--file-log-level</b></dt> 
<dd>log file level 0-3</dd> 
<dt><b>--udp-log-level</b></dt> 
<dd>log udp level 0-3</dd> 
<dt><b>--core-log-level</b></dt> 
<dd>core log level 0-3</dd> 
<dt><b>--pf-log-level</b></dt> 
<dd>packet filter log level 0-3</dd> 
<dt><b>--main-log-level</b></dt> 
<dd>main log level 0-3</dd> 
<dt><b>--node-log-level</b></dt> 
<dd>node log level 0-3</dd> 
<dt><b>--index-log-level</b></dt> 
<dd>index log level 0-3</dd> 
<dt><b>--index-service-log-level</b></dt> 
<dd>index service log level 0-3</dd> 
<dt><b>--node-detect-log-level</b></dt> 
<dd>node detect log level 0-3</dd>
</dl>
<p><b>--help</b></p> <h2>Example:</h2>
<dl> 
<dt>./gnb <b>-i</b> gnbtun <b>-c</b> $node_conf_dir <b>-e &quot;--upnp&quot;</b></dt> 
 
<dt>./gnb <b>-P</b></dt> 
 
<dt>./gnb <b>-P</b> <b>--console-log-level</b>=<i>3</i> <b>--index-service-log-level</b>=<i>3</i></dt> 
 
<dt>./gnb <b>-n</b> 1001 <b>-I</b> '$public_index_ip/$port' <b>-p</b> $passcode</dt> 
 
<dt>./gnb <b>-n</b> 1002 <b>-I</b> '$public_index_ip/$port' <b>-p</b> $passcode</dt> 
 
<dt>./gnb <b>-n</b> 1001 <b>-a</b> 'i/0/$public_index_ip/$port' <b>-p</b> $passcode</dt> 
 
<dt>./gnb <b>-n</b> 1002 <b>-a</b> 'i/0/$public_index_ip/$port' <b>-p</b> $passcode</dt> 

</dl> <h2>SEE ALSO</h2>
<p>gnb_crypto(1), gnb_ctl(8), gnb_es(8)</p> <h2>HOMEPAGE</h2>
<p>Source Code and Documentation at https://github.com/gnbdev/opengnb</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 gnbdev&lt;gnbdev@qq.com&gt;</p>
