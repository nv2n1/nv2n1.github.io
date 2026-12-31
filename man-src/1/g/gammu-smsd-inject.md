---

title: "gammu-smsd-inject(1)"
name: "gammu-smsd-inject"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gammu-smsd-inject/"
description: "gammu-smsd-inject – Inject messages into queue of SMS daemon for Gammu"
---

<p>gammu-smsd-inject – Inject messages into queue of SMS daemon for Gammu</p> <h2>SYNOPSIS</h2>
<pre><code>gammu-smsd-inject [OPTION]... MESSAGETYPE RECIPIENT [MESSAGE_PARAMETER]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gammu-smsd-inject</b> command.</p>
<p><b>gammu-smsd-inject</b> is a program that enqueues message in Gammu SMS Daemon, which will be later sent by the daemon using connected GSM modem.</p>
<p>Support for this program depends on features available in currently used SMSD service backend, however currently it is supported by all of them.</p>
<p>Program accepts following options (please note that long options might be not accepted on some platforms):</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Shows help.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Shows version information and compiled in features.</dd>
</dl><dl> 
<dt><b>-c, --config=file</b></dt> 
<dd>Configuration file to use, default is /etc/gammu-smsdrc, on Windows there is no default and configuration file path has to be always specified.</dd>
</dl><dl> 
<dt><b>-l, --use-log</b></dt> 
<dd>Use logging as configured in config file.</dd>
</dl><dl> 
<dt><b>-L, --no-use-log</b></dt> 
<dd>Do not use logging as configured in config file (default).</dd>
</dl><p>For description of message types and their parameters, please check documentation for <b>gammu savesms</b>.</p> <h2>EXAMPLES</h2>
<p>To check it out, you need to have configuration file for SMSD, see SMSD Configuration File for more details about it.</p>
<p>Inject text message up to standard 160 chars:</p> 
<pre>echo &quot;All your base are belong to us&quot; | gammu-smsd-inject TEXT 123456
</pre>
<p>or</p> 
<pre>gammu-smsd-inject TEXT 123456 -text &quot;All your base are belong to us&quot;
</pre>
<p>Inject unicode text message:</p> 
<pre>gammu-smsd-inject TEXT 123456 -unicode -textutf8 &quot;Zkouška sirén&quot;
</pre>
<p>Use <b>-textutf8</b> for UTF-8 text supplied by applications or services, where the locale inherited by <b>gammu-smsd-inject</b> might not be configured.</p>
<p>Inject long text message:</p> 
<pre>echo &quot;All your base are belong to us&quot; | gammu-smsd-inject TEXT 123456 -len 400
</pre>
<p>or</p> 
<pre>gammu-smsd-inject TEXT 123456 -len 400 -text &quot;All your base are belong to us&quot;
</pre>
<p>or</p> 
<pre>gammu-smsd-inject EMS 123456 -text &quot;All your base are belong to us&quot;
</pre>
<p>Inject some funky message with predefined sound and animation from 2 bitmaps:</p> 
<pre>gammu-smsd-inject EMS 123456 -text &quot;Greetings&quot; -defsound 1 -text &quot;from Gammu&quot; -tone10 axelf.txt -animation 2 file1.bmp file2.bmp
</pre>
<p>Inject protected message with ringtone:</p> 
<pre>gammu-smsd-inject EMS 123456 -protected 2 -variablebitmaplong ala.bmp -toneSElong axelf.txt -toneSE ring.txt
</pre>
<p>Inject USSD query:</p> 
<pre>gammu-smsd-inject USSD '*101#'
</pre>
<h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
