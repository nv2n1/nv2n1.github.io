---

title: "apt-mirror(1)"
name: "apt-mirror"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apt-mirror/"
description: "apt-mirror – apt sources mirroring tool"
---

<p>apt-mirror – apt sources mirroring tool</p> <h2>SYNOPSIS</h2>
<pre><code>apt-mirror [configfile]</code></pre><h2>DESCRIPTION</h2>
<p>A small and efficient tool that lets you mirror a part of or the whole Debian GNU/Linux distribution or any other apt sources.</p>
<p>Main features: <br/> * It uses a config similar to APT's <i>sources.list</i> <br/> * It's fully pool compliant <br/> * It supports multithreaded downloading <br/> * It supports multiple architectures at the same time <br/> * It can automatically remove unneeded files <br/> * It works well on an overloaded Internet connection <br/> * It never produces an inconsistent mirror including while mirroring <br/> * It works on all POSIX compliant systems with Perl and wget</p> <h2>COMMENTS</h2>
<p>apt-mirror uses <i>/etc/apt/mirror.list</i> as a configuration file. By default it is tuned to official Debian or Ubuntu mirrors. Change it for your needs.</p>
<p>After you setup the configuration file you may run as root:</p>

<pre>    # su - apt-mirror -c apt-mirror
</pre>
<p>Or uncomment the line in <i>/etc/cron.d/apt-mirror</i> to enable daily mirror updates.</p> <h2>FILES</h2>
<p><i>/etc/apt/mirror.list</i> <br/> Main configuration file</p>
<p><i>/etc/cron.d/apt-mirror</i> <br/> Cron configuration template</p>
<p><i>/var/spool/apt-mirror/mirror</i> <br/> Mirror places here</p>
<p><i>/var/spool/apt-mirror/skel</i> <br/> Place for temporarily downloaded indexes</p>
<p><i>/var/spool/apt-mirror/var</i> <br/> Log files placed here. URLs and MD5 checksums also here.</p> <h2>CONFIGURATION EXAMPLES</h2>
<p>The mirror.list configuration supports many options, the file is well commented explaining each option. Here are some sample mirror configuration lines showing the various supported ways:</p>
<p>Normal: deb http://example.com/debian stable main contrib non-free</p>
<p>Arch Specific: (many other architectures are supported) deb-powerpc http://example.com/debian stable main contrib non-free</p>
<p>HTTP and FTP Auth or non-standard port: deb http://user:pass@example.com:8080/debian stable main contrib non-free</p>
<p>HTTPS with sending Basic HTTP authentication information (plaintext username and password) for all requests: (this was default behaviour of Wget 1.10.2 and prior and is needed for some servers with new version of Wget) set auth_no_challenge 1 deb https://user:pass@example.com:443/debian stable main contrib non-free</p>
<p>HTTPS without checking certificate: set no_check_certificate 1 deb https://example.com:443/debian stable main contrib non-free</p>
<p>Source Mirroring: deb-src http://example.com/debian stable main contrib non-free</p> <h2>AUTHORS</h2>
<p>Dmitry N. Hramtsov &lt;hdn@nsu.ru&gt; Brandon Holtsclaw &lt;me@brandonholtsclaw.com&gt;</p>
