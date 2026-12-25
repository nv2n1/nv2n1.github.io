---

title: "postcat(1)"
name: "postcat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postcat/"
description: "postcat – show Postfix queue file contents"
---

<p>postcat – show Postfix queue file contents</p> <h2>SYNOPSIS</h2>
<pre><code>postcat [-bdefhnoqv] [-c config_dir] [files...]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postcat/">postcat</a></b>(1) command prints the contents of the named <i>files</i> in human-readable form. The files are expected to be in Postfix queue file format. If no <i>files</i> are specified on the command line, the program reads from standard input.</p>
<p>By default, <b><a href="/docs/linux/man/1-postcat/">postcat</a></b>(1) shows the envelope and message content, as if the options <b>-beh</b> were specified. To view message content only, specify <b>-bh</b> (Postfix 2.7 and later).</p>
<p>Options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Show body content. The <b>-b</b> option starts producing output at the first non-header line, and stops when the end of the message is reached. <p>This feature is available in Postfix 2.7 and later.</p> </dd> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>The <b>main.cf</b> configuration file is in the named directory instead of the default configuration directory.</dd> 
<dt><b>-d</b></dt> 
<dd>Print the decimal type of each record.</dd> 
<dt><b>-e</b></dt> 
<dd>Show message envelope content. <p>This feature is available in Postfix 2.7 and later.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Prepend the file name to each output line. <p>This feature is available in Postfix 3.10 and later.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Show message header content. The <b>-h</b> option produces output from the beginning of the message up to, but not including, the first non-header line. <p>This feature is available in Postfix 2.7 and later.</p> </dd> 
<dt><b>-o</b></dt> 
<dd>Print the queue file offset of each record.</dd> 
<dt><b>-q</b></dt> 
<dd>Search the Postfix queue for the named <i>files</i> instead of taking the names literally. <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>Print records in file order, don't follow pointer records. <p>This feature is available in Postfix 3.7 and later.</p> </dd> 
<dt><b>-s </b><i>offset</i></dt> 
<dd>Skip to the specified queue file offset. <p>This feature is available in Postfix 3.7 and later.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd>
</dl> <h2>DIAGNOSTICS</h2><p>Problems are reported to the standard error stream.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files.</dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd>
</dl> <h2>FILES</h2>
<pre>/var/spool/postfix, Postfix queue directory</pre> <h2>SEE ALSO</h2>
<pre>postconf(5), Postfix configuration</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
