---

title: "docker-latest-start(1)"
name: "docker-latest-start"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-latest-start/"
description: "docker-start – Start one or more containers"
---

<p> docker-start &#8211; Start one or more containers </p>
<h2>SYNOPSIS</h2>
<p> <code>docker start</code> [<code>-a</code>|<code>--attach</code>] [<code>--detach-keys</code>[=<i>[]</i>]] [<code>--help</code>] [<code>-i</code>|<code>--interactive</code>] CONTAINER [CONTAINER&#8230;] </p>
<h2>DESCRIPTION</h2>
<p> Start one or more containers. </p>
<h2>OPTIONS</h2>
<p> <code>-a</code>, <code>--attach</code>=<i>true</i>|<i>false</i><br/>
Attach container&#8217;s STDOUT and STDERR and forward all signals to the<br/>
process. The default is&nbsp;<i>false</i>. </p>
<p> <code>--detach-keys</code>=&quot;&quot;<br/>
Override the key sequence for detaching a container. Format is a single character&nbsp;[a-Z]&nbsp;or ctrl-&lt;value&gt;&nbsp;where&nbsp;&lt;value&gt;&nbsp;is one of: a-z,&nbsp;@,&nbsp;^,&nbsp;[, , or&nbsp;_. </p>
<p> <code>--help</code><br/>
&nbsp;&nbsp;Print usage statement </p>
<p> <code>-i</code>, <code>--interactive</code>=<i>true</i>|<i>false</i><br/>
Attach container&#8217;s STDIN. The default is&nbsp;<i>false</i>. </p>
<h2>See also</h2>
<p> <code><a href="/docs/linux/man/1-docker-stop/">docker-stop</a>(1)</code> to stop a container. </p>
<h2>HISTORY</h2>
<p> April 2014, Originally compiled by William Henry (whenry at redhat dot com) based on docker.com source material and internal work. June 2014, updated by Sven Dowideit &lt;SvenDowideit [at] home.org.au&gt; </p>
