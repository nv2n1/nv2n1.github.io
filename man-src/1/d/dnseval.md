---
title: "dnseval(1)"
name: "dnseval"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnseval/"
description: "dnseval: – bulk ping utility that sends an arbitrary DNS query to a list of DNS servers"
---

<p>dnseval: – bulk ping utility that sends an arbitrary DNS query to a list of DNS servers</p> <h2>DESCRIPTION</h2>
<p>dnseval is a bulk ping utility that sends an arbitrary DNS query to a given list of DNS servers. This script is meant for comparing response time of multiple DNS servers at once</p> <h2>USAGE</h2>
<p>usage: dnseval [-h] [-f server-list] [-c count] [-t type] [-w wait] hostname</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>show this help</dd> 
<dt><b>-f</b> <b>--file</b></dt> 
<dd>dns server list to use (default: system resolvers)</dd> 
<dt><b>-c</b> <b>--count</b></dt> 
<dd>number of requests to send (default: 10)</dd> 
<dt><b>-w</b> <b>--wait</b></dt> 
<dd>maximum wait time for a reply (default: 5)</dd> 
<dt><b>-t</b> <b>--type</b></dt> 
<dd>DNS request record type (default: A)</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>show this help</dd> 
<dt><b>-f</b> <b>--file</b></dt> 
<dd>dns server list to use (default: system resolvers)</dd> 
<dt><b>-c</b> <b>--count</b></dt> 
<dd>number of requests to send (default: 10)</dd> 
<dt><b>-w</b> <b>--wait</b></dt> 
<dd>maximum wait time for a reply (default: 5)</dd> 
<dt><b>-t</b> <b>--type</b></dt> 
<dd>DNS request record type (default: A)</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for dnseval can be found at https://dnsdiag.org/</p>
