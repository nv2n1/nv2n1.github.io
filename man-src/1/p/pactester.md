---
title: "pactester(1)"
name: "pactester"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pactester/"
description: "pactester – Tool to test proxy auto-config (pac) files."
---

<p>pactester – Tool to test proxy auto-config (pac) files.</p> <h2>SYNOPSIS</h2>
<p>pactester &lt;-p pacfile&gt; &lt;-u url&gt; [-h host] [-c client_ip] [-e]</p><p>pactester &lt;-p pacfile&gt; &lt;-f urlslist&gt; [-c client_ip] [-e]</p><h2>DESCRIPTION</h2>
<p>pactester is a tool to test proxy auto-config (pac) files. It returns the proxy config string for the given URL and the pac file. pactester uses pacparser C library for most of its functionality.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p pacfile</b></dt> 
<dd>PAC file to test. Specify &quot;-&quot; to read from the standard input.</dd> 
<dt><b>-u url</b></dt> 
<dd>URL to test the PAC file for.</dd> 
<dt><b>-h host</b></dt> 
<dd>Host part of the URL. If not specified, it's determined from the URL.</dd> 
<dt><b>-c client_ip</b></dt> 
<dd>Client's IP address (as returned by the function myIpAddress() in PAC files). If not specified, it defaults to the IP address of the machine on which this tool is running.</dd> 
<dt><b>-e</b></dt> 
<dd>Enable Microsoft PAC extensions (dnsResolveEx, myIpAddressEx, isResolvableEx).</dd> 
<dt><b>-f urlslist</b></dt> 
<dd>A file containing the list of URLs to be tested. This is good for testing a PAC file against a set of URLs.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To find out the proxy config string for the pac file &quot;wpad.dat&quot; and the URL &quot;http://www.google.com&quot;:</p>
<p>$ pactester -p wpad.dat -u http://www.google.com</p>
<p>For a client with IP address 10.0.12.123:</p>
<p>$ pactester -p wpad.dat -c 10.0.12.123 -u http://www.google.com</p>
<p>For a pac file hosted at http://wpad/wpad.dat:</p>
<p>$ curl -s http://wpad/wpad.dat | pactester -p - -u http://google.com</p> <h2>BUGS</h2>
<p>If you have come across a bug in pactester, please submit a bug report at http://github.com/manugarg/pacparser/issues.</p> <h2>AUTHOR</h2>
<p>Written by Manu Garg (http://www.manugarg.com).</p> <h2>RESOURCES</h2>
<p>Homepage: http://github.com/manugarg/pacparser.</p>
