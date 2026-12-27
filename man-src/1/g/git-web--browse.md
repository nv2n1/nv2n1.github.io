---
title: "git-web--browse(1)"
name: "git-web--browse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-web--browse/"
description: "git-web--browse – Git helper script to launch a web browser"
---

<p>git-web--browse – Git helper script to launch a web browser</p> <h2>SYNOPSIS</h2>
<pre><code>git web--browse [&lt;options&gt;] (&lt;URL&gt;|&lt;file&gt;)...</code></pre><h2>DESCRIPTION</h2>
<p>This script tries, as much as possible, to display the URLs and FILEs that are passed as arguments, as HTML pages in new tabs on an already opened web browser.</p>
<p>The following browsers (or commands) are currently supported:</p>

<p>•firefox (this is the default under X Window when not using KDE)</p>

<p>•iceweasel</p>

<p>•seamonkey</p>

<p>•iceape</p>

<p>•chromium (also supported as chromium-browser)</p>

<p>•google-chrome (also supported as chrome)</p>

<p>•konqueror (this is the default under KDE, see <i>Note about konqueror</i> below)</p>

<p>•opera</p>

<p>•w3m (this is the default outside graphical environments)</p>

<p>•elinks</p>

<p>•links</p>

<p>•lynx</p>

<p>•dillo</p>

<p>•open (this is the default under Mac OS X GUI)</p>

<p>•start (this is the default under MinGW)</p>

<p>•cygstart (this is the default under Cygwin)</p>

<p>•xdg-open</p>
<p>Custom commands may also be specified.</p> <h2>OPTIONS</h2>
<p>-b &lt;browser&gt;, --browser=&lt;browser&gt;</p>
<p>Use the specified browser. It must be in the list of supported browsers.</p>
<p>-t &lt;browser&gt;, --tool=&lt;browser&gt;</p>
<p>Same as above.</p>
<p>-c &lt;conf.var&gt;, --config=&lt;conf.var&gt;</p>
<p>CONF.VAR is looked up in the Git config files. If it’s set, then its value specifies the browser that should be used.</p> <h2>CONFIGURATION VARIABLES</h2> <h3>CONF.VAR (from -c option) and web.browser</h3>
<p>The web browser can be specified using a configuration variable passed with the -c (or --config) command-line option, or the <b>web.browser</b> configuration variable if the former is not used.</p> <h3>browser.&lt;tool&gt;.path</h3>
<p>You can explicitly provide a full path to your preferred browser by setting the configuration variable <b>browser.</b><i>&lt;tool&gt;</i><b>.path</b>. For example, you can configure the absolute path to firefox by setting <i>browser.firefox.path</i>. Otherwise, <i>git web--browse</i> assumes the tool is available in PATH.</p> <h3>browser.&lt;tool&gt;.cmd</h3>
<p>When the browser, specified by options or configuration variables, is not among the supported ones, then the corresponding <b>browser.</b><i>&lt;tool&gt;</i><b>.cmd</b> configuration variable will be looked up. If this variable exists then <i>git web--browse</i> will treat the specified tool as a custom command and will use a shell eval to run the command with the URLs passed as arguments.</p> <h2>NOTE ABOUT KONQUEROR</h2>
<p>When <i>konqueror</i> is specified by a command-line option or a configuration variable, we launch <i>kfmclient</i> to try to open the HTML man page on an already opened konqueror in a new tab if possible.</p>
<p>For consistency, we also try such a trick if <i>browser.konqueror.path</i> is set to something like <b>A_PATH_TO/konqueror</b>. That means we will try to launch <b>A_PATH_TO/kfmclient</b> instead.</p>
<p>If you really want to use <i>konqueror</i>, then you can use something like the following:</p>
 <pre>        [web]
                browser = konq
        [browser &quot;konq&quot;]
                cmd = A_PATH_TO/konqueror</pre>  <h3>Note about git-config --global</h3>
<p>Note that these configuration variables should probably be set using the <b>--global</b> flag, for example like this:</p>
 <pre>$ git config --global web.browser firefox</pre> 
<p>as they are probably more user specific than repository specific. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more information about this.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
