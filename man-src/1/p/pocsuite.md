---
title: "pocsuite(1)"
name: "pocsuite"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocsuite/"
description: "pocsuite3 – open-sourced remote vulnerability testing framework."
---

<p><i>pocsuite3</i> - open-sourced remote vulnerability testing framework.</p> <h2>Legal Disclaimer</h2>
<p>Usage of pocsuite3 for attacking targets without prior mutual consent is illegal. pocsuite3 is for security testing purposes only.</p> <h2>SYNOPSIS</h2>
<pre><code>pocsuite -h[elp]
pocsuite [options]</code></pre><h2>DESCRIPTION</h2>
<p><i>pocsuite3</i> is an open-sourced remote vulnerability testing and proof-of-concept development framework developed by the Knownsec 404 Team. It comes with a powerful proof-of-concept engine, many nice features for the ultimate penetration testers and security researchers.</p> <h2>OPTIONS</h2> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit</dd> 
<dt><b>--update</b></dt> 
<dd>Update Pocsuite3</dd> 
<dt><b>-n</b>, <b>--new</b></dt> 
<dd>Create a PoC template</dd> 
<dt><b>-v</b> {0,1,2,3,4,5,6}</dt> 
<dd>Verbosity level: 0-6 (default 1)</dd>
</dl> <h3>Target:</h3>
<dl> 
 
<dd>At least one of these options has to be provided to define the target(s)</dd>
</dl>
<dl> 
<dt><b>-u</b> URL [URL ...], <b>--url</b> URL [URL ...]</dt> 
<dd>Target URL/CIDR (e.g. &quot;http://www.site.com/vuln.php?id=1&quot;)</dd> 
<dt><b>-f</b> URL_FILE, <b>--file</b> URL_FILE</dt> 
<dd>Scan multiple targets given in a textual file (one per line)</dd> 
<dt><b>-p</b> PORTS, <b>--ports</b> PORTS</dt> 
<dd>add additional port to each target ([proto:]port, e.g. 8080,https:10000)</dd> 
<dt><b>-s</b></dt> 
<dd>Skip target's port, only use additional port</dd> 
<dt><b>-r</b> POC [POC ...]</dt> 
<dd>Load POC file from local or remote from seebug website</dd> 
<dt><b>-k</b> POC_KEYWORD</dt> 
<dd>Filter PoC by keyword, e.g. ecshop</dd> 
<dt><b>-c</b> CONFIGFILE</dt> 
<dd>Load options from a configuration INI file</dd>
</dl> <h3>Mode:</h3>
<dl> 
 
<dd>Pocsuite running mode options</dd>
</dl>
<dl> 
<dt><b>--verify</b></dt> 
<dd>Run poc with verify mode</dd> 
<dt><b>--attack</b></dt> 
<dd>Run poc with attack mode</dd> 
<dt><b>--shell</b></dt> 
<dd>Run poc with shell mode</dd>
</dl> <h3>Request:</h3>
<dl> 
 
<dd>Network request options</dd>
</dl>
<dl> 
<dt><b>--cookie</b> COOKIE</dt> 
<dd>HTTP Cookie header value</dd> 
<dt><b>--host</b> HOST</dt> 
<dd>HTTP Host header value</dd> 
<dt><b>--referer</b> REFERER</dt> 
<dd>HTTP Referer header value</dd> 
<dt><b>--user-agent</b> AGENT</dt> 
<dd>HTTP User-Agent header value (default random)</dd> 
<dt><b>--proxy</b> PROXY</dt> 
<dd>Use a proxy to connect to the target URL (protocol://host:port)</dd> 
<dt><b>--proxy-cred</b> PROXY_CRED</dt> 
<dd>Proxy authentication credentials (name:password)</dd> 
<dt><b>--timeout</b> TIMEOUT</dt> 
<dd>Seconds to wait before timeout connection (default 10)</dd> 
<dt><b>--retry</b> RETRY</dt> 
<dd>Time out retrials times (default 0)</dd> 
<dt><b>--delay</b> DELAY</dt> 
<dd>Delay between two request of one thread</dd> 
<dt><b>--headers</b> HEADERS</dt> 
<dd>Extra headers (e.g. &quot;key1: value1\nkey2: value2&quot;)</dd>
</dl> <h3>Account:</h3>
<dl> 
 
<dd>Account options</dd>
</dl>
<dl> 
<dt><b>--ceye-token</b> CEYE_TOKEN</dt> 
<dd>CEye token</dd> 
<dt><b>--oob-server</b> OOB_SERVER</dt> 
<dd>Interactsh server to use (default &quot;interact.sh&quot;)</dd> 
<dt><b>--oob-token</b> OOB_TOKEN</dt> 
<dd>Authentication token to connect protected interactsh server</dd> 
<dt><b>--seebug-token</b> SEEBUG_TOKEN</dt> 
<dd>Seebug token</dd> 
<dt><b>--zoomeye-token</b> ZOOMEYE_TOKEN</dt> 
<dd>ZoomEye token</dd> 
<dt><b>--shodan-token</b> SHODAN_TOKEN</dt> 
<dd>Shodan token</dd> 
<dt><b>--fofa-user</b> FOFA_USER</dt> 
<dd>fofa user</dd> 
<dt><b>--fofa-token</b> FOFA_TOKEN</dt> 
<dd>fofa token</dd> 
<dt><b>--quake-token</b> QUAKE_TOKEN</dt> 
<dd>quake token</dd> 
<dt><b>--hunter-token</b> HUNTER_TOKEN</dt> 
<dd>hunter token</dd> 
<dt><b>--censys-uid</b> CENSYS_UID</dt> 
<dd>Censys uid</dd> 
<dt><b>--censys-secret</b> CENSYS_SECRET</dt> 
<dd>Censys secret</dd>
</dl> <h3>Modules:</h3>
<dl> 
 
<dd>Modules options</dd>
</dl>
<dl> 
<dt><b>--dork</b> DORK</dt> 
<dd>Zoomeye dork used for search</dd> 
<dt><b>--dork-zoomeye</b> DORK_ZOOMEYE</dt> 
<dd>Zoomeye dork used for search</dd> 
<dt><b>--dork-shodan</b> DORK_SHODAN</dt> 
<dd>Shodan dork used for search</dd> 
<dt><b>--dork-fofa</b> DORK_FOFA</dt> 
<dd>Fofa dork used for search</dd> 
<dt><b>--dork-quake</b> DORK_QUAKE</dt> 
<dd>Quake dork used for search</dd> 
<dt><b>--dork-hunter</b> DORK_HUNTER</dt> 
<dd>Hunter dork used for search</dd> 
<dt><b>--dork-censys</b> DORK_CENSYS</dt> 
<dd>Censys dork used for search</dd> 
<dt><b>--max-page</b> MAX_PAGE</dt> 
<dd>Max page used in search API</dd> 
<dt><b>--search-type</b> SEARCH_TYPE</dt> 
<dd>search type used in search API, web or host</dd> 
<dt><b>--vul-keyword</b> VUL_KEYWORD</dt> 
<dd>Seebug keyword used for search</dd> 
<dt><b>--ssv-id</b> SSVID</dt> 
<dd>Seebug SSVID number for target PoC</dd> 
<dt><b>--lhost</b> CONNECT_BACK_HOST</dt> 
<dd>Connect back host for target PoC in shell mode</dd> 
<dt><b>--lport</b> CONNECT_BACK_PORT</dt> 
<dd>Connect back port for target PoC in shell mode</dd> 
<dt><b>--tls</b></dt> 
<dd>Enable TLS listener in shell mode</dd> 
<dt><b>--comparison</b></dt> 
<dd>Compare popular web search engines</dd> 
<dt><b>--dork-b64</b></dt> 
<dd>Whether dork is in base64 format</dd>
</dl> <h3>Optimization:</h3>
<dl> 
 
<dd>Optimization options</dd>
</dl>
<dl> 
<dt><b>-o</b> OUTPUT_PATH, <b>--output</b> OUTPUT_PATH</dt> 
<dd>Output file to write (JSON Lines format)</dd> 
<dt><b>--plugins</b> PLUGINS</dt> 
<dd>Load plugins to execute</dd> 
<dt><b>--pocs-path</b> POCS_PATH</dt> 
<dd>User defined poc scripts path</dd> 
<dt><b>--threads</b> THREADS</dt> 
<dd>Max number of concurrent network requests (default 150)</dd> 
<dt><b>--batch</b> BATCH</dt> 
<dd>Automatically choose defalut choice without asking</dd> 
<dt><b>--requires</b></dt> 
<dd>Check install_requires</dd> 
<dt><b>--quiet</b></dt> 
<dd>Activate quiet mode, working without logger</dd> 
<dt><b>--ppt</b></dt> 
<dd>Hiden sensitive information when published to the network</dd> 
<dt><b>--pcap</b></dt> 
<dd>use scapy capture flow</dd> 
<dt><b>--rule</b></dt> 
<dd>export rules, default export request and response</dd> 
<dt><b>--rule-req</b></dt> 
<dd>only export request rule</dd> 
<dt><b>--rule-filename</b> RULE_FILENAME</dt> 
<dd>Specify the name of the export rule file</dd> 
<dt><b>--no-check</b></dt> 
<dd>Disable URL protocol correction and honeypot check</dd>
</dl> <h3>Poc options:</h3>
<dl> 
 
<dd>definition options for PoC</dd>
</dl>
<dl> 
<dt><b>--options</b></dt> 
<dd>Show all definition options</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run poc with verify mode, poc will be only used for vulnerability scanning.</p>
<p><i>% pocsuite -r poc_example.py -u http://example.com/ --verify</i></p>
<p>Run poc with attack mode, and it may allow hackers/researchers break into labs.</p>
<p><i>% pocsuite -r poc_example.py -u http://example.com/ --attack</i></p>
<p>Run poc with shell mode, if executed successfully, pocsuite will drop into interactive shell.</p>
<p><i>% pocsuite -r poc_example.py -u http://example.com/ --shell</i></p>
<p>Using multiple threads, the default number of threads is 150.</p>
<p><i>% pocsuite -r poc_example.py -u http://example.com/ --verify --threads 20</i></p>
<p>Scan multiple targets given in a textual file.</p>
<p><i>% pocsuite -r poc_example.py -f url.txt --verify</i></p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>pocsuite3</b> is maintained at: <br/> <i>https://pocsuite.org</i></p> <h2>VERSION</h2>
<p>This manual page documents pocsuite3 version 2.0.5</p> <h2>AUTHOR</h2>
<p>(c) 2014-present by Knownsec 404 Team <br/> &lt;404-team@knownsec.com&gt;</p>
<p>This program is free software; you may redistribute and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; Version 2 with the clarifications and exceptions described below. This guarantees your right to use, modify, and redistribute this software under certain conditions. If you wish to embed pocsuite3 technology into proprietary software, we sell alternative licenses (contact 404-team@knownsec.com).</p>
<p>Manual page started by 13ph03nix &lt;abcnsxyz@gmail.com&gt;</p>
