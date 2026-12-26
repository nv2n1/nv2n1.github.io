---

title: "docker-container-attach(1)"
name: "docker-container-attach"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-attach/"
description: "docker-container-attach – Attach local standard input, output, and error streams to a running container"
---

<p>docker-container-attach – Attach local standard input, output, and error streams to a running container</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container attach [OPTIONS] CONTAINER</code></pre><h2>DESCRIPTION</h2>
<p>The <b>docker attach</b> command allows you to attach to a running container using the container's ID or name, either to view its ongoing output or to control it interactively. You can attach to the same contained process multiple times simultaneously, screen sharing style, or quickly view the progress of your detached process.</p>

<p>To stop a container, use <b>CTRL-c</b>. This key sequence sends <b>SIGKILL</b> to the container. You can detach from the container (and leave it running) using a configurable key sequence. The default sequence is <b>CTRL-p CTRL-q</b>. You configure the key sequence using the <b>--detach-keys</b> option or a configuration file. See <b>config-json(5)</b> for documentation on using a configuration file.</p>

<p>It is forbidden to redirect the standard input of a <b>docker attach</b> command while attaching to a TTY-enabled container (i.e., launched with <b>-i</b> and <b>-t</b>).</p>

  <h2>Attaching to a container</h2>
<p>In this example the top command is run inside a container from an ubuntu image, in detached mode, then attaches to it, and then terminates the container with <b>CTRL-c</b>:</p>

<pre>$ docker run -d --name topdemo alpine top -b
$ docker attach topdemo
Mem: 2395856K used, 5638884K free, 2328K shrd, 61904K buff, 1524264K cached
CPU:   0% usr   0% sys   0% nic  99% idle   0% io   0% irq   0% sirq
Load average: 0.15 0.06 0.01 1/567 6
PID  PPID USER     STAT   VSZ %VSZ CPU %CPU COMMAND
1     0 root     R     1700   0%   3   0% top -b
^C
</pre>
 <h2>Override the detach sequence</h2>
<p>Use the <b>--detach-keys</b> option to override the Docker key sequence for detach. This is useful if the Docker default sequence conflicts with key sequence you use for other applications. There are two ways to define your own detach key sequence, as a per-container override or as a configuration property on your entire configuration.</p>

<p>To override the sequence for an individual container, use the <b>--detach-keys</b>=<i>key</i> flag with the <b>docker attach</b> command. The format of the <i>key</i> is either a letter [a-Z], or the <b>ctrl</b>-<i>value</i>, where <i>value</i> is one of the following:</p>
<ul> <li><b>a-z</b> (a single lowercase alpha character )</li> <li><b>@</b> (at sign)</li> <li><b>[</b> (left bracket)</li> <li>*<i>\\*</i> (two backward slashes)</li> <li><b>_</b> (underscore)</li> <li><b>^</b> (caret)  </li>
</ul>
<p>These <b>a</b>, <b>ctrl-a</b>, <b>X</b>, or *<i>ctrl-\*</i> values are all examples of valid key sequences. To configure a different configuration default key sequence for all containers, see <b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b>.</p>

 <h2>OPTIONS</h2>
<p><b>--detach-keys</b>=&quot;&quot; 	Override the key sequence for detaching a container</p>

<p><b>--no-stdin</b>[=false] 	Do not attach STDIN</p>

<p><b>--sig-proxy</b>[=true] 	Proxy all received signals to the process</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
