---
title: "fdm(1)"
name: "fdm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdm/"
description: "fdm – fetch and deliver mail"
---

<p><code>fdm</code> – fetch and deliver mail</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fdm</code></td> <td>[<code>-hklmnqv</code>] [<code>-a</code> <var>account</var>] [<code>-D</code> <var>name</var>=<var>value</var>] [<code>-f</code> <var>conffile</var>] [<code>-u</code> <var>user</var>] [<code>-x</code> <var>account</var>] [<code>fetch</code> | <code>poll</code> | <code>cache</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>fdm</code> program fetches mail from a POP3 or IMAP server or from <code>stdin</code> and delivers it based on a ruleset in the configuration file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>name</var></dt> 
<dd>Process only the specified account. This option may appear multiple times. The account name may include shell glob characters to match multiple accounts.</dd> 
<dt><code>-D</code> <var>name</var>=<var>value</var></dt> 
<dd>This option defines a macro for use when parsing the configuration file. The macro name must be prefixed with <code>$</code> or <code>%</code> to specify a string or numeric macro. This option may appear multiple times.</dd> 
<dt><code>-f</code> <var>conffile</var></dt> 
<dd>Specify the configuration file location. Default is ~/.fdm.conf, or /etc/fdm.conf if that doesn't exist.</dd> 
<dt><code>-h</code></dt> 
<dd>Look at the <code>HOME</code> environment variable to ascertain the user's home directory.</dd> 
<dt><code>-k</code></dt> 
<dd>Keep all mail after delivery, regardless of whether it matches a <code>drop</code> action. Note that mails kept in this way will be refetched by <code>fdm</code> if it is run again on the same account.</dd> 
<dt><code>-l</code></dt> 
<dd>Log using <a href="/docs/linux/man/3-syslog/">syslog</a>(3) rather than to <code>stderr</code>.</dd> 
<dt><code>-m</code></dt> 
<dd>Ignore the lock file and run regardless of other instances of <code>fdm</code>.</dd> 
<dt><code>-n</code></dt> 
<dd>Do not process any accounts, just verify the configuration file syntax and exit.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode. Only print errors.</dd> 
<dt><code>-u</code> <var>user</var></dt> 
<dd>Specify the default user for delivery. This overrides the <code>default-user</code> option in the configuration file.</dd> 
<dt><code>-v</code></dt> 
<dd>Request verbose logging. This option may be specified multiple times. <code>-vv</code> will print information on configuration (useful with <code>-n</code>). <code>-vvvv</code> duplicates all traffic to and from remote servers to <code>stdout</code>. This feature is disabled when using the <code>-l</code> flag.</dd> 
<dt><code>-x</code> <var>name</var></dt> 
<dd>Exclude the named account. Multiple <code>-x</code> options may be specified. As with <code>-a</code>, shell glob characters may be used.</dd> 
<dt><code>fetch</code> | <code>poll</code> | <code>cache</code></dt> 
<dd>The <code>fetch</code> command instructs <code>fdm</code> to fetch and deliver messages. The <code>poll</code> command polls the accounts in the configuration file and reports a message count for each. <code>cache</code> allows <code>fdm</code> cache files to be manipulated: see the next section.</dd>
</dl> <h2>CACHE COMMANDS</h2>
<p>The following cache manipulation commands are supported:</p>
<dl> 
<dt><code>cache</code> <code>add</code> <var>path</var> <var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>cache</code> <code>remove</code> <var>path</var> <var>string</var></dt> 
<dd>Add or remove <var>string</var> as a key in the cache at <var>path</var>.</dd> 
<dt><code>cache</code> <code>list</code> [<var>path</var>]</dt> 
<dd>List the number of keys in the specified cache, or if <var>path</var> is omitted, in all caches declared in the configuration file.</dd> 
<dt><code>cache</code> <code>dump</code> <var>path</var></dt> 
<dd>Dump the contents of the cache <var>path</var> to <code>stdout</code>. Each key is printed followed by a space and the timestamp as Unix time.</dd> 
<dt><code>cache</code> <code>clear</code> <var>path</var></dt> 
<dd>Delete all keys from the cache at <var>path</var>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.fdm.conf</dt> 
<dd>default <code>fdm</code> configuration file</dd> 
<dt>/etc/fdm.conf</dt> 
<dd>default system-wide configuration file</dd> 
<dt>~/.fdm.lock</dt> 
<dd>default lock file</dd> 
<dt>/var/db/fdm.lock</dt> 
<dd>lock file for root user</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mail/">mail</a>(1), fdm.conf(5), sendmail(8)</p> <h2>AUTHORS</h2>
<p>Nicholas Marriott &lt;<a href="mailto:nicholas.marriott@gmail.com">nicholas.marriott@gmail.com</a>&gt;</p>
