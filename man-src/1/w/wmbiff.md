---
title: "wmbiff(1)"
name: "wmbiff"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmbiff/"
description: "WMBiff – A dockable Mailbox Monitor"
---

<p>WMBiff – A dockable Mailbox Monitor</p>
 <h2>SYNOPSIS</h2>
<pre><code>wmbiff [-display &lt;display name&gt;] [-geometry +XPOS+YPOS] [-c &lt;filename&gt;] [-h] [-v] [-debug] [-fg &lt;foreground-color&gt;] [-bg &lt;background-color&gt;] [-hi &lt;highlight-color&gt;] [-font &lt;X11 font&gt;|default] [-o] [+w]</code></pre><h2>DESCRIPTION</h2>
<p>WMbiff displays the status of up to five mailboxes. It shows the number of new mail messages, if any, otherwise 0. In classic mode instead of 0 it shows the total number of messages. It also has mail retrieval capabilities, and can be configured to do this automatically. At the moment, UNIX-style, maildir, POP3, APOP and IMAP4 mailboxes are supported.</p>
<p>The mailboxes are displayed in 5 different lines, each one with its own description of up to five chars. If no mail is present in a given mailbox, WMbiff will display the total number of mails in cyan. If there's new mail in the box, the number of new messages will be displayed in yellow. When new mail arrives, this number will optionally flash for a small period of time, and also optionally, a command can be executed on mail arrival (for example, opening your mail reader or playing a sound file).</p>
<p>Pressing mouse button 1 will execute a command, defined in the user's config file. Mouse button 3 will execute a command to fetch mail, if defined. To restart wmbiff, press mouse button 1 while holding control and shift keys, or send it SIGUSR1.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-display &lt;display name&gt;</b></dt> 
<dd>Use an alternate X Display.</dd> 
<dt><b>-geometry &lt;geometry&gt;</b></dt> 
<dd>Initial window position.</dd> 
<dt><b>-c &lt;filename&gt;</b></dt> 
<dd>Use specified configuration file instead of ~/.wmbiffrc.</dd> 
<dt><b>-debug</b></dt> 
<dd>Print verbose log of progress.</dd> 
<dt><b>-fg &lt;color&gt;</b></dt> 
<dd>Use specified X11 color for foreground. Implies -font default, unless overridden.</dd> 
<dt><b>-bg &lt;color&gt;</b></dt> 
<dd>Use specified X11 color for background. Implies -font default, unless overridden.</dd> 
<dt><b>-hi &lt;color&gt;</b></dt> 
<dd>Use specified X11 color for new mail counters. Implies -font default, unless overridden.</dd> 
<dt><b>-font &lt;font&gt;</b></dt> 
<dd>Use specified X11 font instead of the LED pixmap. This may be more readable or suitable for some non-US characters. The special font &quot;default&quot; tells wmbiff to use a compile time default.</dd> 
<dt><b>-skip-certificate-check</b></dt> 
<dd>When using TLS (IMAPS), keep going, even if the server's certificate is invalid. Invalid certificates have expired, have a different hostname than you connected to, are corrupt, or have been revoked. Do not use this option unless wmbiff fails and suggests it to you, and even then, be careful and consider alerting your mail system administrator first. The need to use this option is a sign of server misconfiguration.</dd> 
<dt><b>-relax</b></dt> 
<dd>Assume the configuration is correct, parse it without paranoia, and assume hostnames are okay.</dd> 
<dt><b>-o</b></dt> 
<dd>Enable classical mode look and behaviour: shows the number of new mail messages, if any, or the total number of messages. This option also enables the special keyword &quot;beep&quot; (disabled by default).</dd> 
<dt><b>+w</b></dt> 
<dd>Do not use the &quot;withdrawn&quot; state: the wmbiff window will not be captured as an icon and placed in the dock, but will instead have its own window. This option starts with a '+' for consistency with other software programs: many use '-w' to mean the opposite.  </dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports or suggestions to the Window Maker Development Mailing List &lt;wmaker-dev@googlegroups.com&gt;. Consider attaching a transcript of your session, generated using:</p>
<p>wmbiff -debug | tee wmbiff-log</p><p>Be sure to remove any instances of your password.</p> <h2>FILES</h2>
<dl> 
<dt><i>~/.wmbiffrc</i></dt> 
<dd>peruser wmbiff configuration file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Jordi Mallach &lt;jordi@sindominio.net&gt;, originally for the Debian system (but may be used by others). <br/> WMBiff was first maintained by Gennady Belyakov. Since January 2001 it is maintained group of people that have added lots of new features to the original program. Please see the README document for a list of all the people involved.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b>wmbiffrc</b>(5)</dt> 

</dl>
<p><i>/usr/share/doc/wmbiff/examples/sample.wmbiffrc</i> (or equivalent for your system)</p>
