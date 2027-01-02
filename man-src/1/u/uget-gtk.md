---
title: "uget-gtk(1)"
name: "uget-gtk"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uget-gtk/"
description: "uget-gtk – a download manager that uses gtk+2, and libcurl"
---

<p>uget-gtk – a download manager that uses gtk+2, and libcurl</p> <h2>SYNOPSIS</h2>
<pre><code>uget-gtk [options] [URL]</code></pre><h2>DESCRIPTION</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Show help options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options.</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>add download directly. Don't show dialog.</dd> 
<dt><b>--category-index</b>=<i>N</i></dt> 
<dd>add download to Nth category. (default <b>-1</b>)</dd> 
<dt><b>--folder</b>=<i>FOLDER</i></dt> 
<dd>placed download file in FOLDER.</dd> 
<dt><b>--filename</b>=<i>FILE</i></dt> 
<dd>set download filename to FILE.</dd> 
<dt><b>--user</b>=<i>USER</i></dt> 
<dd>set both ftp and http user to USER.</dd> 
<dt><b>--password</b>=<i>PASS</i></dt> 
<dd>set both ftp and http password to PASS.</dd> 
<dt><b>--proxy-type</b>=<i>N</i></dt> 
<dd>set proxy type to N. (0=Don't use)</dd> 
<dt><b>--proxy-host</b>=<i>HOST</i></dt> 
<dd>set proxy host to HOST.</dd> 
<dt><b>--proxy-port</b>=<i>PORT</i></dt> 
<dd>set proxy port to PORT.</dd> 
<dt><b>--proxy-user</b>=<i>USER</i></dt> 
<dd>set USER as proxy username.</dd> 
<dt><b>--proxy-password</b>=<i>PASS</i></dt> 
<dd>set PASS as proxy password.</dd> 
<dt><b>--http-user</b>=<i>USER</i></dt> 
<dd>set http user to USER.</dd> 
<dt><b>--http-password</b>=<i>PASS</i></dt> 
<dd>set http password to PASS.</dd> 
<dt><b>--http-referer</b>=<i>URL</i></dt> 
<dd>include `Referer: URL' header in HTTP request.</dd> 
<dt><b>--http-cookie-data</b>=<i>STRING</i></dt> 
<dd>load cookies from STRING.</dd> 
<dt><b>--http-cookie-file</b>=<i>FILE</i></dt> 
<dd>load cookies from FILE.</dd> 
<dt><b>--http-post-data</b>=<i>STRING</i></dt> 
<dd>use the POST method; send STRING as the data.</dd> 
<dt><b>--http-post-file</b>=<i>FILE</i></dt> 
<dd>use the POST method; send contents of FILE</dd> 
<dt><b>--ftp-user</b>=<i>USER</i></dt> 
<dd>set ftp user to USER.</dd> 
<dt><b>--ftp-password</b>=<i>PASS</i></dt> 
<dd>set ftp password to PASS.</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd>
</dl> <h2>AUTHOR</h2>
<p><b>uget</b> was written by Raymond Huang &lt;plushuang at users.sourceforge.net&gt;,and this manual page was originally written by Dennis Craven &lt;dcraven@gmail.com&gt;</p>
