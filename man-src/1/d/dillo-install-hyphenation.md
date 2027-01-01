---
title: "dillo-install-hyphenation(1)"
name: "dillo-install-hyphenation"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dillo-install-hyphenation/"
description: "dillo – web browser"
---

<p>dillo – web browser</p> <h2>SYNOPSIS</h2>
<pre><code>dillo [OPTION]... [--] [URL|FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Dillo is a lightweight graphical web browser that aims to be secure. It handles HTTP internally, and FILE, FTP, and DATA URIs are handled through a plugin system (dpi). In addition, <i>EXPERIMENTAL</i> HTTPS support can be enabled. Both FTP and Dillo's download manager use the <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) downloader.</p>
<p>Dillo displays HTML, text, PNG, JPEG, GIF, SVG and WebP files. It handles cookies, HTTP authentication (basic and digest), proxying (basic), and some CSS.</p>
<p>Framesets are displayed as links to frames, and there is currently no support for javascript or video.</p>
<p>In order to use the hyphenation feature, pattern files from CTAN need to be installed to <i>/usr/lib/dillo/hyphenation/</i>. This can be done with the script <i>dillo-install-hyphenation</i>. Call it with ISO-639-1 language codes as arguments, or without arguments to get more help.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--fullwindow</b></dt> 
<dd>Start in full window mode: hide address bar, navigation buttons, menu, and status bar.</dd> 
<dt><b>-g</b>, <b>-geometry </b><i>GEO</i></dt> 
<dd>Set initial window position where <i>GEO</i> is <i>W</i><b>x</b><i>H</i>[{<b>+-</b>}<i>X</i>{<b>+-</b>}<i>Y</i>].</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help text and exit.</dd> 
<dt><b>-l</b>, <b>--local</b></dt> 
<dd>Don't load images or stylesheets, or follow redirections, for these FILEs or URLs. This is intended for use with HTML email.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version info and exit.</dd> 
<dt><b>-x</b>, <b>--xid </b><i>XID</i></dt> 
<dd>Open first Dillo window in an existing window whose window ID is <i>XID</i>.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>No error.</dd> 
<dt><b>1</b></dt> 
<dd>Internal error.</dd> 
<dt><b>2</b></dt> 
<dd>Error in command line arguments.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME </b>(or <b>HOMEDRIVE </b>and <b>HOMEPATH </b>on Cygwin)</dt> 
<dd>User's home directory.</dd> 
<dt><b>http_proxy</b></dt> 
<dd>URL of proxy to send HTTP/HTTPS traffic through.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>dpid</i></dt> 
<dd>Dillo plugin daemon</dd> 
<dt><i>dpidc</i></dt> 
<dd>Control program for dpid.</dd> 
<dt><i>~/.dillo/bm.txt</i></dt> 
<dd>User bookmarks</dd> 
<dt><i>~/.dillo/certs/</i></dt> 
<dd>Saved certificates for HTTPS.</dd> 
<dt><i>~/.dillo/cookies.txt</i></dt> 
<dd>Stored cookies</dd> 
<dt><i>~/.dillo/cookiesrc</i></dt> 
<dd>Cookie settings</dd> 
<dt><i>~/.dillo/dillorc</i></dt> 
<dd>Configuration file.</dd> 
<dt><i>~/.dillo/domainrc</i></dt> 
<dd>Rules for cross-domain requests.</dd> 
<dt><i>~/.dillo/dpid_comm_keys</i></dt> 
<dd>Keys used in dpi daemon communication.</dd> 
<dt><i>~/.dillo/dpidrc</i></dt> 
<dd>Contains name of directory containing dpis, and associates dpi files with protocols.</dd> 
<dt><i>~/.dillo/keysrc</i></dt> 
<dd>Keybindings.</dd> 
<dt><i>~/.dillo/style.css</i></dt> 
<dd>User style sheet.</dd> 
<dt><i>/usr/lib/dillo/hyphenation/</i></dt> 
<dd>Hyphenation pattern files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wget/">wget</a></b>(1)</p>
<p>Dillo website: <b>https://dillo-browser.org/</b></p>
