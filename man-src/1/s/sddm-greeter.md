---

title: "sddm-greeter(1)"
name: "sddm-greeter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sddm-greeter/"
description: "sddm-greeter – sddm display manager greeter"
---

<p>sddm-greeter - sddm display manager greeter</p> <h2>SYNOPSIS</h2>
<pre><code>sddm-greeter [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>sddm is a display and login manager based on Qt technologies.</p>
<p>Using QtQuick and QML, designers are given the ability to easily create pleasant, modern looking interfaces for sddm.</p>
<p>sddm-greeter is an auxiliary process that displays the greeter, a graphical user interface to perform the authentication and select the session to run.</p>
<p>It is launched by the sddm daemon, end users are not meant to run it.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--theme <i>PATH</i></b></dt> 
<dd>Specify theme full path.</dd> 
<dt><b>--socket <i>NAME</i></b></dt> 
<dd>Specify the socket used to communicate with sddm daemon.</dd>
</dl><dl> 
<dt><b>--test-mode</b></dt> 
<dd>Start greeter in test mode.</dd> 
<dt><b>--help<i>,</i><b> -h</b></b></dt> 
<dd>Show help message and exit.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><b>/usr/lib/sddm/sddm.conf.d</b></b></dt> 
<dd>System configuration directory</dd> 
<dt><b><b>/etc/sddm.conf.d</b></b></dt> 
<dd>Local configuration directory</dd> 
<dt><b><b>/etc/sddm.conf</b></b></dt> 
<dd>Local configuration file for compatibility</dd> 
<dt><b><b>/usr/share/sddm/themes</b></b></dt> 
<dd>Where sddm looks for themes</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sddm/">sddm</a></b>(1), <b><a href="/docs/linux/man/5-sddm-conf/">sddm.conf</a></b>(5)</p>
<p>The full documentation for sddm is available at &lt;https://github.com/sddm/sddm&gt;</p>
