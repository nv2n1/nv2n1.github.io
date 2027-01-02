---
title: "cfingerd.text(5)"
name: "cfingerd-text"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cfingerd-text/"
description: "cfingerd.text – cfingerd text rules"
---

<p>cfingerd.text – cfingerd text rules</p> <h2>EXPLANATION</h2>
<p><b>cfingerd</b> offers different commands that can be placed in text files to display corresponding information. Each command used with <b>cfingerd</b> in text files begins with a dollar-sign (or a &quot;$&quot;). This usually indicates to <b>cfingerd</b> that when it's displaying a file, it issues the command given directly after that character and inserts its output.</p>
<p>If you want to display a raw &quot;$&quot; sign, simply put two &quot;$&quot; signs together, or &quot;$$&quot;.</p>
<p>Text commands are only parsed if ALLOW_LINE_PARSING is enabled in /etc/cfingerd/cfingerd.conf(5). If it is disabled the text files will be sent as is, complete with any single or double dollar signs they may contain. <br/>
</p> <h2>TEXT COMMANDS</h2>
<p>The following is a list of text commands and what they do. They are checked case insensitively.</p>
<p><b>$CENTER</b> will display the entire contents of the line. This command must start at the beginning of the line. This is a very common command.</p>
<p><b>$DATE</b> displays the current system date in the format of MM/DD/YY.</p>
<p><b>$TIME</b> displays the current system time in the format HH:MM A/PM (timezone).</p>
<p><b>$IDENT</b> displays the identity of the current person fingering your system.</p>
<p><b>$COMPILE_DATETIME</b> displays the date and time of which the current issue of <b>cfingerd</b> was compiled on your system.</p>
<p><b>$VERSION</b> displays the current version of <b>cfingerd</b>.</p>
<p><b>$EXEC</b> executes the rest of the line as a system command and send the output to the fingering user. Pipes, parameters etc. are available. The <b>$EXEC</b> command must be on a line by itself in order to function properly. The command is executed as nobody.nogroup if used in a system file. If used in a user file (e.g. <i>.plan</i>) the command is executed as that particular user. <b>cfingerd</b> will fork() before executing the new command and will drop all priviledges so this is safe.</p>
<p>This feature is only available if <b>ALLOW_EXECUTION</b> is enabled in cfingerd.conf. The program may prodeuce a maximum of 10MB of output. <br/>
</p> <h2>CONTACTING</h2>
<p>If you like the software, and you want to learn more about the software, or want to see a feature added to it that isn't already here, then please write to cfingerd@infodrom.north.de. The project's webpage is at http://www.infodrom.north.de/cfingerd/ .</p> <h2>SEE ALSO</h2>
<p><b>cfingerd</b>(8), <b>cfingerd.conf</b>(5), <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1), <b>userlist</b>(1), any of the included docs with the standard cfingerd distribution.</p>
