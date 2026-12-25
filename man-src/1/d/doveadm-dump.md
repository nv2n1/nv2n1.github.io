---

title: "doveadm-dump(1)"
name: "doveadm-dump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-dump/"
description: "doveadm-dump – Dump the content of Dovecot's binary mailbox index/log"
---

<p><b>doveadm-dump</b> - Dump the content of Dovecot's binary mailbox index/log</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] dump [-t
    type] path [type-specific args]</code></pre><h2>DESCRIPTION</h2>
<p>Dovecot uses several binary index and log files in order to improve performance for accessing mails. For some mailbox formats, such as sdbox and mdbox, the index files are part of the format itself. For details about index files, see [[link,design_index_format_main].</p>
<p><b>doveadm dump</b> is used to show the contents of those mailbox index/log files, in human readable format. This is mainly useful for Dovecot developers when debugging some problem.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 
 <h2>OPTIONS</h2>
<p><b>-t</b> <i>type</i></p> <p>the file type of the file to be dumped. If the <i>type</i> was omitted, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) tries to detect the type of <i>path</i>.</p>
<p><i>type</i> can be:</p> <p><b>dbox</b> : =&gt; m.<i>n</i> (sdbox or mdbox mailbox file)</p>  <p><b>fts-expunge-log</b> : Dump the list of expunged mails in <i>dovecot-expunges.log</i>.</p>  <p><b>fts-flatcurve</b> : Dump the keywords indexed in <i>fts-flatcurve</i> indexes directory and their frequencies.</p>  <p><b>imap-compress</b> : Decompress an IMAP traffic log, which contains data compressed using the IMAP COMPRESSION extension.</p>  <p><b>dcrypt-file</b> : Dump metadata of a dcrypt encrypted file.</p>
<p><i>type-specific args</i></p> <p><b>private_key</b>=<i>/path</i> : to decrypt file contents.</p>  <p><b>password</b>=<i>secret</i> : to decrypt private key.</p> 
 <p><b>dcrypt-key</b> : Dump metadata of a dcrypt key.</p>
<p><i>type-specific args</i></p> <p><b>private_key</b>=<i>/path</i></p> <p>to decrypt file contents.</p> 
 <p><b>password</b>=<i>secret</i></p> <p>to decrypt private key.</p> 
 <p><b>dump</b>=<i>pem|dovecot|jwk</i></p> <p>to specify format to dump in.</p> 

 <p><b>index</b> : =&gt; dovecot.index, dovecot.map.index</p>
<p><i>type-specific args</i></p> <p><b>uid</b>=<i>number</i> : Dump only message with UID</p> 
 <p><b>log</b> : =&gt; dovecot.index.log, dovecot.map.index.log</p>  <p><b>mailboxlog</b> : =&gt; dovecot.mailbox.log</p>  <p><b>thread</b> : =&gt; dovecot.index.thread</p> 

 <h2>ARGUMENTS</h2>
<p><i>path</i></p> <p>The path to the corresponding dbox storage, index or log file. If only a directory is specified, doveadm tries to detect the type of files under it and dumps them.</p> 
 <h2>EXAMPLE</h2>
<p>Look at the contents of a mailbox's index:</p>
 <pre>doveadm dump ~/Maildir/.work/</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
