---
title: "smokeping_install(7)"
name: "smokeping_install"
section: "7"
letter: "s"
url: "/docs/linux/man/7-smokeping_install/"
description: "smokeping_install – How to install SmokePing"
---

<p>smokeping_install – How to install SmokePing</p> <h2>OVERVIEW</h2>
<p>This document explains how to setup SmokePing at your site.</p> <h2>DESCRIPTION</h2> <h3>Prerequisites</h3>
<p>SmokePing does not stand alone. It relies on various other tools and services being present. Apart from a Unix OS and a working Perl installation you need the following components:</p>
<dl> 
<dt>RRDtool 1.2.x or later</dt> 
<dd>Smokeping uses RRDtool for logging and graphing. If your linux distro provides an rrdtool package with perl support, use this. If you want to get the latest and greatest version, compile your own: &lt;http://oss.oetiker.ch/rrdtool/&gt; <p>Ubuntu:</p>  <pre> sudo apt install rrdtool librrds-perl libssl-dev
    </pre> <p>RedHat:</p>  <pre> sudo yum install rrdtool perl-rrdtool openssl-devel
    </pre> </dd> 
<dt>FPing (optional)</dt> 
<dd>Go to &lt;http://www.fping.org/&gt; to grab a copy. <p>Note that fping must be installed setuid root. It seems that older versions of fping report round trip times in 0.1 milliseconds instead of 1 milliseconds as advertised ... SmokePing tries to figure this out. It tells you when it starts ... let me know if it gets it wrong.</p> </dd> 
<dt>EchoPing (Optional)</dt> 
<dd>&lt;https://github.com/bortzmeyer/echoping/&gt; <p>You need this to run the EchoPing probes</p> </dd> 
<dt>Curl (Optional)</dt> 
<dd>&lt;http://curl.haxx.se/&gt; <p>You need this for the Curl probe.</p> </dd> 
<dt>dig (Optional)</dt> 
<dd>&lt;http://www.isc.org/sw/bind/&gt; <p>You need this for the DNS probe.</p> </dd> 
<dt>SSH (Optional)</dt> 
<dd>&lt;http://www.openssh.org/&gt; <p>You need this for the SSH probe.</p> </dd> 
<dt>Webserver</dt> 
<dd>&lt;http://httpd.apache.org/&gt; <p>Well I won't get much into this. The important thing is, to have a webserver which allows you to run CGI and preferably FastCGI scripts. If you are using Apache I strongly recommend using the <i>suexec</i> system for running CGI scripts as a particular user.</p> <p>See &lt;http://httpd.apache.org/mod_fcgid/mod/mod_fcgid.html&gt; and &lt;http://httpd.apache.org/docs/2.2/mod/mod_suexec.html&gt; for more information on this.</p> </dd> 
<dt>Perl 5.10.1 or later.</dt> 
<dd>If you still have an older version, maybe have a look at perlbrew. <p>Ubuntu:</p>  <pre> sudo apt install perl
    </pre> <p>RedHat:</p>  <pre> sudo yum install perl-core
    </pre> </dd>
</dl> <h3>Installation</h3>
<p>Once the tools listed above are in place, you can start setting up SmokePing itself. Unpack the tar archive and run the included configure script:</p>

<pre> ./configure --prefix=/opt/smokeping
</pre>
<p>Configure will verify that all the required perl modules are available. If some are missing it will tell you to run the module build script. Just follow the instructions on screen and then run configure again. Once it completes, you can run</p>

<pre> make install
</pre>
<p>to finish your setup.</p> <h3>Configuration</h3>
<p>Use the <i>etc/config.dist</i> file as a template to create your own smokeping configuration file. See smokeping_config for details.</p>
<dl> 
<dt>Installing the webinterface</dt> 
<dd>Copy the content of the <i>PREFIX/htdocs</i> directory to the place where your webserver expects its data. Maybe to <i>/var/www/smokeping</i>. <p>Edit the <i>smokeping.fcgi</i> script to point to your smokeping_cgi script.</p> <p>If you have no FastCGI support in your webserver, you may want to use the <i>smokeping.cgi</i> script.</p> </dd> 
<dt><i>etc/basepage.html</i></dt> 
<dd>Edit the html template to your liking. Please do not remove the link to the SmokePing counter and my name from the template. The content of the template will be rendered by smokeping.cgi. This means that all embedded links must be relative to smokeping.cgi. If you are using HTTP authentication, then the template variable &quot;authuser&quot; will be populated from the $ENV{REMOTE_USER} environment variable.</dd> 
<dt><i>etc/smokemail</i></dt> 
<dd>If you are going to use the <b>DYNAMIC</b> IP support, customize the contents of this file.</dd>
</dl> <h3>Starting the Smokeping Daemon</h3>
<p>With all the scaffolding in place, you can now launch the smokeping daemon and have it gather data for you. First you may want to run it in debug mode to see what it is doing</p>

<pre> ./bin/smokeping --config=/opt/smokeping/etc/config --debug
</pre>
<p>once all is well, start it up as a daemon. I would recommend you enable the logfile option so that you can see if it runs into trouble.</p>

<pre> ./bin/smokeping --config=/opt/smokeping/etc/config --logfile=smoke.log
</pre>
<p>Once the system works, you may want to put a SmokePing startup script into your <i>/etc/init.d</i> tree. Check out smokeping for further information.</p>
<p>You can now open the smokeping.cgi webpage to look at your data.</p>
<p>See the smokeping_cgi documentation on how to setup the smokeping web interface.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, 2011 by Tobias Oetiker. All right reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
