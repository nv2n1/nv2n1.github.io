---
title: "script-email(8)"
name: "script-email"
section: "8"
letter: "s"
url: "/docs/linux/man/8-script-email/"
description: "script-email – Amanda script to send email notifications"
---

<p>script-email – Amanda script to send email notifications</p> <h2>DESCRIPTION</h2>
<p>script-email is an Amanda script implementing the Script API. It should not be run by users directly. It sends a notification email to the addresses specified in the MAILTO property.</p> <h2>PROPERTIES</h2>
<p>This section lists the properties that control script-email's functionality. See <b><a href="/docs/linux/man/7-amanda-scripts/">amanda-scripts</a></b>(7) for information on the Script API, script configuration.</p>
<p>MAILTO</p> <p>List of email addresses that will receive an email on command execution. It is a multi-valued property:</p>
<pre>  property &quot;MAILTO&quot; &quot;amanda@domain.com&quot; &quot;sysadmin@domain.com&quot; &quot;amandauser@domain.com&quot;</pre> <h2>EXAMPLE</h2>
<p>In this example, script-email is scheduled to be run before the DLE, on the server. The unqualified email address <i>amanda</i> will be passed to the email system unchanged. The script is then attached to a dumptype, which can then be specified for any DLEs which require notification.</p>
<pre> define script-tool pre-email {
   comment &quot;email me before this DLE is backed up&quot;
   plugin  &quot;script-email&quot;
   execute-on pre-dle-backup
   execute-where server
   property &quot;mailto&quot; &quot;amanda&quot;
 }
 define dumptype user-tar-email {
   user-tar
   script &quot;pre-email&quot;
 }</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-scripts/">amanda-scripts</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
