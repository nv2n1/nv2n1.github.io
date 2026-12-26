---

title: "mail(1)"
name: "mail"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mail/"
description: "mail.mailutils – process mail messages"
---

<p>mail.mailutils – process mail messages</p> <h2>SYNOPSIS</h2>
<pre><code>mail.mailutils [OPTION...] [address...]
  
  mail.mailutils [OPTION...] [OPTION...] [file]
  
  mail.mailutils [OPTION...] --file [OPTION...]
    [file]
  
  mail.mailutils [OPTION...] --file=file
  [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>GNU mail <b>--</b> process mail messages. If <b>-f</b> or <b>--file</b> is given, mail operates on the mailbox named by the first argument, or the user's mbox, if no argument given.</p>
<dl> 
<dt><b>-A</b>, <b>--attach</b>=<i>FILE</i></dt> 
<dd>attach FILE</dd>
</dl>
<p><b>-a</b>, <b>--append</b>=<i>HEADER</i>: VALUE append given header to the message being sent</p>
<dl> 
<dt><b>--[no-]alternative</b></dt> 
<dd>force multipart/alternative content type</dd> 
<dt><b>--attach-fd</b>=<i>FD</i></dt> 
<dd>attach from file descriptor FD</dd> 
<dt><b>--content-filename</b>=<i>NAME</i></dt> 
<dd>set the Content-Disposition filename parameter for the next <b>--attach</b> option</dd> 
<dt><b>--content-name</b>=<i>NAME</i></dt> 
<dd>set the Content-Type name parameter for the next <b>--attach</b> option</dd> 
<dt><b>--content-type</b>=<i>TYPE</i></dt> 
<dd>set content type for subsequent <b>--attach</b> options</dd> 
<dt><b>-E</b>, <b>--exec</b>=<i>COMMAND</i></dt> 
<dd>execute COMMAND</dd> 
<dt><b>-e</b>, <b>--exist</b></dt> 
<dd>return true if mail exists</dd> 
<dt><b>--encoding</b>=<i>NAME</i></dt> 
<dd>set encoding for subsequent <b>--attach</b> options</dd> 
<dt><b>-F</b>, <b>--byname</b></dt> 
<dd>save messages according to sender</dd> 
<dt><b>-H</b>, <b>--headers</b></dt> 
<dd>write a header summary and exit</dd> 
<dt><b>-i</b>, <b>--ignore</b></dt> 
<dd>ignore interrupts</dd> 
<dt><b>-M</b>, <b>--[no-]mime</b></dt> 
<dd>compose MIME messages</dd> 
<dt><b>-N</b>, <b>--nosum</b></dt> 
<dd>do not display initial header summary</dd> 
<dt><b>-n</b>, <b>--norc</b></dt> 
<dd>do not read the system mailrc file</dd> 
<dt><b>-p</b>, <b>--print</b>, <b>--read</b></dt> 
<dd>print all mail to standard output</dd> 
<dt><b>-q</b>, <b>--quit</b></dt> 
<dd>cause interrupts to terminate program</dd> 
<dt><b>-r</b>, <b>--return-address</b>=<i>ADDRESS</i></dt> 
<dd>use address as the return address when sending mail</dd> 
<dt><b>-s</b>, <b>--subject</b>=<i>SUBJ</i></dt> 
<dd>send a message with the given SUBJECT</dd> 
<dt><b>--[no-]skip-empty-attachments</b></dt> 
<dd>skip attachments with empty body</dd> 
<dt><b>-t</b>, <b>--to</b></dt> 
<dd>read recipients from the message header</dd> 
<dt><b>-u</b>, <b>--user</b>=<i>USER</i></dt> 
<dd>operate on USER's mailbox</dd>
<dd>Global debugging settings</dd></dl>
<dl> 
<dt><b>--debug-level</b>=<i>LEVEL</i></dt> 
<dd>set Mailutils debugging level</dd>
</dl>
<p><b>--[no-]debug-line-info</b> show source info with debugging messages</p>
<dl> 
<dt><b>-M</b>, <b>--mailer</b>=<i>MAILER</i></dt> 
<dd>use specified URL as the default mailer</dd>
<dd>Configuration handling</dd></dl>
<dl> 
<dt><b>--config-file</b>=<i>FILE</i></dt> 
<dd>load this configuration file; implies <b>--no-config</b></dd> 
<dt><b>--config-lint</b></dt> 
<dd>check configuration file syntax and exit</dd> 
<dt><b>--config-verbose</b></dt> 
<dd>verbosely log parsing of the configuration files</dd> 
<dt><b>--no-config</b></dt> 
<dd>do not load site and user configuration files</dd> 
<dt><b>--no-site-config</b></dt> 
<dd>do not load site-wide configuration file</dd> 
<dt><b>--no-user-config</b></dt> 
<dd>do not load user configuration file</dd> 
<dt><b>--set</b>=<i>PARAM=VALUE</i></dt> 
<dd>set configuration parameter</dd>
<dd>Informational options</dd></dl>
<dl> 
<dt><b>--config-help</b></dt> 
<dd>show configuration file summary</dd> 
<dt><b>--show-config-options</b></dt> 
<dd>show compilation options</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-mailutils@gnu.org&gt;. <br/> GNU Mailutils home page: &lt;http://mailutils.org&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2025 Free Software Foundation, inc. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The complete GNU mailutils documentation is maintained as a Texinfo manual. If the <b>mailutils-doc</b> package is installed, the command</p>
<dl> 
 
<dd><b>info mailutils</b></dd>
</dl>
<p>should give you access to the complete manual. <br/> You can also find this manual online in the GNU mailutils webpage: <br/> https://www.gnu.org/software/mailutils/manual/index.html. <br/> Please note this manpage was automatically generated by the Debian mailutils packagers. Do not file bugs for its content to the GNU Mailutils upstream authors.</p>
