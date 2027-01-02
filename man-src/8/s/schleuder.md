---
title: "schleuder(8)"
name: "schleuder"
section: "8"
letter: "s"
url: "/docs/linux/man/8-schleuder/"
description: "schleuder – an email hub for groups"
---

<p><b>schleuder</b> - an email hub for groups</p> <h2>SYNOPSIS</h2>
<p>schleuder work listaddress &lt; email</p><p>schleuder help</p><p>schleuder other-command [&lt;...&gt;]</p><p>For descriptions of the other commands see the output of the help-command.</p><p>This manual page is written for system administrators. For other information please read the Schleuder documentation online (SEE ALSO).</p><h2>DESCRIPTION</h2>
<p>Schleuder is an email hub for groups. Subscribers can communicate encryptedly and pseudonymously among themselves, receive emails from non-subscribers and send emails to non-subscribers via the list.</p>
<p>Schleuder takes care of all de- and encryption, stripping of headers, formatting conversions, etc. Further Schleuder can send out its own public key and receive administrative commands by email.</p>
<p>Email cryptography is handled by using GnuPG.</p> <h2>ENVIRONMENT</h2> <h3>Configuration</h3>
<p>Schleuder reads its basic settings from a file that it by default expects at &lt;/etc/schleuder/schleuder.yml&gt;. To make Schleuder read a different file set the environment variable <i>SCHLEUDER_CONFIG</i> to the path to your file when running schleuder. E.g.:</p>
<dl> 
 
<dd> <pre>SCHLEUDER_CONFIG=/usr/local/etc/schleuder.yml /path/to/bin/schleuder ...</pre> </dd> 
 

</dl>
<p>For explanations of the possible settings read the default config file.</p>
<p>The default settings for new lists are read from another config file. By default Schleuder looks at &lt;/etc/schleuder/list-defaults.yml&gt;. To make Schleuder read a different file set the environment variable <i>SCHLEUDER_LIST_DEFAULTS</i> analogous to above. The possible settings are explained in the default config file.</p> <h3>Connect to MTA</h3>
<p>Schleuder behaves like an email-filter: it reads email from standard-input, and reports errors to standard-error. If all goes well Schleuder closes the initial connection to the Mail Transport Agent (MTA) only after it sent out all outgoing emails.</p>
<p>In case of an error the MTA is expected to include Schleuder´s error message into a bounce-email that is sent back to the sender (this is default behaviour of most MTAs).</p>
<p>To connect the MTA with Schleuder it must pipe the incoming message into Schleuder´s STDIN, and give it two arguments: first one: &quot;work&quot;, second one: the full recipients email address.</p>
<p>For more information on how to integrate Schleuder with your existing mail setup, please read the Schleuder documentation online (<i>SEE ALSO</i>).</p> <h3>Data storage</h3>
<p>The keyrings for each list are standard GnuPG keyrings and sit in the filesystem under <i>lists_dir</i>/<i>hostname</i>/<i>listname</i>/ (<i>lists_dir</i> is read from schleuder.yml, by default it is &lt;/var/lib/schleuder/lists&gt;). They can be used manually using gpg2. Please be careful to maintain proper file permissions if you touch the files.</p>
<p>In the list-directory there’s also a list specific log-file (might be missing if the log-level is high and no error occurred yet).</p>
<p>Other logging is sent to syslog. Where that ends up depends on the operating system and the system administration.</p>
<p>All other list-related data is stored in the SQL-database. Most data is unserialized, only some values are JSON-encoded.</p> <h2>SPECIAL FEATURES</h2>
<p>Schleuder features some special functionality. For more detailed information read the Schleuder documentation online (<i>SEE ALSO</i>).</p> <h3>Getting the public key of a list</h3>
<p>Each Schleuder-list replies with its public key to any email sent to <i>listname-sendkey@hostname</i>. E.g. to receive the key for the contact address of the Schleuder project write an email to <br/> <i>team-sendkey@schleuder.org</i>.</p> <h3>Email commands</h3>
<p>Schleuder knows some special keywords that trigger different behaviour. You can e.g. subscribe someone, or resend an email to a non-subscriber using keywords.</p>
<p>Keywords require that:</p>
<ul> <li>they start the line and begin with &quot;x-&quot;,</li> <li>they are written into the beginning of the <i>first text-part</i> of the email (usually that’s just the normal body of the email),</li> <li>possible arguments must be written <i>on the same line</i> as the keyword (exceptions are mentioned in the descriptions below),</li> <li>the email must be <i>encrypted and signed</i> by a list-member’s key.</li>
</ul>
<dl> 
 

</dl>
<p>Keywords can be repeated within one email at will. Letter case doesn’t matter.</p>
<p>There are two types of keywords: those to enhance messages sent over the list (“list-keywords”), and those to request something from Schleuder (“request-keywords”).</p>
<p>Find detailed descriptions of all available keywords in the Schleuder documentation online (<i>SEE ALSO</i>).</p> <h3>Contact list-owner</h3>
<p>Write to <i>listname-owner@hostname</i> to contact the list-owner(s) even if you don´t know who they are. Use the list´s key to encrypt the email!</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Incoming email was processed without errors.</dd> 
<dt>1</dt> 
<dd>Internal failure in incoming email processing.</dd>
</dl> <h2>FILES</h2>
<ul> <li><b>/etc/schleuder/schleuder.yml</b>: default path of global Schleuder configuration</li> <li><b>/etc/schleuder/list-defaults.yml</b>: default path of default list settings</li> <li><b>/var/lib/schleuder/lists</b> default path of lists_dir</li> <li><b>&lt;lists_dir&gt;</b>/<b>&lt;hostname&gt;</b>/`<i>listname</i>: list internal data</li> <li><b>/var/log/schleuder</b>/<b>&lt;hostname&gt;</b>/<b>&lt;listname&gt;</b>/list.log`: log-file for list</li>
</ul>
<dl> 
 

</dl>
<p>All configuration files are formatted as YAML. See <i>http://www.yaml.org/</i> for more details.</p> <h2>BUGS</h2>
<p>Known bugs are listed on the Schleuder bugtracker at <i>https://0xacab.org/schleuder/schleuder</i></p> <h2>SEE ALSO</h2>
<p><b>schleuder-cli</b>(8), <b><a href="/docs/linux/man/7-gnupg/">gnupg</a></b>(7).</p>
<dl> 
<dt>Website of <b>schleuder</b></dt> 
<dd><i>https://schleuder.org/</i></dd> 
<dt>More extensive documentation for <b>schleuder</b></dt> 
<dd><i>https://schleuder.org/docs/</i></dd> 
<dt><b>schleuder-cli</b>, the command line interface for list-management</dt> 
<dd><i>https://0xacab.org/schleuder/schleuder-cli/</i></dd> 
<dt><b>schleuder-web</b>, the web interface for list-management</dt> 
<dd><i>https://0xacab.org/schleuder/schleuder-web/</i>  </dd>
</dl>
