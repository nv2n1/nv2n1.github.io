---
title: "dirb(1)"
name: "dirb"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dirb/"
description: "dirb – Web Content Scanner"
---

<p>dirb – Web Content Scanner</p> <h2>SYNOPSIS</h2>
<pre><code>dirb &lt;url_base&gt; &lt;url_base&gt; [&lt;wordlist_file(s)&gt;] [options]</code></pre><h2>DESCRIPTION</h2>
<p>DIRB IS a Web Content Scanner. It looks for existing (and/or hidden) Web Objects. It basically works by launching a dictionary basesd attack against a web server and analizing the response.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a &lt;agent_string&gt;</b></dt> 
<dd>Specify your custom USER_AGENT. (Default is: &quot;Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1)&quot;)</dd> 
<dt><b>-b</b></dt> 
<dd>Don't squash or merge sequences of /../ or /./ in the given URL.</dd> 
<dt><b>-c &lt;cookie_string&gt;</b></dt> 
<dd>Set a cookie for the HTTP request.</dd> 
<dt><b>-E &lt;certificate&gt;</b></dt> 
<dd>Use the specified client certificate file.</dd> 
<dt><b>-f</b></dt> 
<dd>Fine tunning of NOT_FOUND (404) detection.</dd> 
<dt><b>-H &lt;header_string&gt;</b></dt> 
<dd>Add a custom header to the HTTP request.</dd> 
<dt><b>-i</b></dt> 
<dd>Use case-insensitive Search.</dd> 
<dt><b>-l</b></dt> 
<dd>Print &quot;Location&quot; header when found.</dd> 
<dt><b>-N &lt;nf_code&gt;</b></dt> 
<dd>Ignore responses with this HTTP code.</dd> 
<dt><b>-o &lt;output_file&gt;</b></dt> 
<dd>Save output to disk.</dd> 
<dt><b>-p &lt;proxy[:port]&gt;</b></dt> 
<dd>Use this proxy. (Default port is 1080)</dd> 
<dt><b>-P &lt;proxy_username:proxy_password&gt;</b></dt> 
<dd>Proxy Authentication.</dd> 
<dt><b>-r</b></dt> 
<dd>Don't Search Recursively.</dd> 
<dt><b>-R</b></dt> 
<dd>Interactive Recursion. (Ask in which directories you want to scan)</dd> 
<dt><b>-S</b></dt> 
<dd>Silent Mode. Don't show tested words. (For dumb terminals)</dd> 
<dt><b>-t</b></dt> 
<dd>Don't force an ending '/' on URLs.</dd> 
<dt><b>-u &lt;username:password&gt;</b></dt> 
<dd>Username and password to use.</dd> 
<dt><b>-v</b></dt> 
<dd>Show Also Not Existent Pages.</dd> 
<dt><b>-w</b></dt> 
<dd>Don't Stop on WARNING messages.</dd> 
<dt><b>-x &lt;extensions_file&gt;</b></dt> 
<dd>Amplify search with the extensions on this file.</dd> 
<dt><b>-X &lt;extensions&gt;</b></dt> 
<dd>Amplify search with this extensions.</dd> 
<dt><b>-z &lt;milisecs&gt;</b></dt> 
<dd>Amplify search with this extensions.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>brain</b>(x)</p>
