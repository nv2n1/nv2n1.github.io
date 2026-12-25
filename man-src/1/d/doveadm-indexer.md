---
title: "doveadm-indexer(1)"
name: "doveadm-indexer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-indexer/"
description: "doveadm-indexer – Commands related to managing the indexer process"
---

<p><b>doveadm-indexer</b> - Commands related to managing the indexer process</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] indexer
    command [OPTIONS] [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p><b>doveadm indexer</b> can be used to manage the indexer process.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-f</b> <i>formatter</i></p> <p>Specifies the <i>formatter</i> for formatting the output. Supported formatters are:</p>
<p><b>flow</b></p> <p>prints each line with <i>key</i><b>=</b><i>value</i> pairs.</p> 
<p><b>json</b></p> <p>prints a JSON array of JSON objects.</p> 
<p><b>pager</b></p> <p>prints each <i>key</i>: <i>value</i> pair on its own line and separates records with form feed character (<b>^L</b>).</p> 
<p><b>tab</b></p> <p>prints a table header followed by tab separated value lines.</p> 
<p><b>table</b></p> <p>prints a table header followed by adjusted value lines.</p> 

 <h2>COMMANDS</h2> <h3>indexer add</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] indexer add [<b>-h</b>] [<b>-n</b> <i>max_recent</i>] <i>user</i> <i>mailbox</i></p>
<p>Add indexing request for the given <i>user</i> and the <i>mailbox</i> to the indexer queue. It works the same as the <b>doveadm index -q</b> command.</p>
<p><b>-h</b></p> <p>Add the indexing request to the head of the queue. By default the request is added to the tail of the queue.</p> 

<p><b>-n</b> <i>max_recent</i></p> <p>An integer value, which specifies the maximum number of \Recent messages in mailboxes. If the mailbox contains more than <i>max_recent</i> messages with \Recent flag set, the mailbox will not be indexed. This may be useful to avoid unnecessary indexing for large mailboxes that are never opened.</p> 
 <h3>indexer remove</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] indexer remove <i>user_mask</i> [<i>mailbox_mask</i>]</p>
<p>Remove all indexer requests for the matching <i>user_mask</i> (and <i>mailbox_mask</i>). It's possible to use wildcards. Requests that are currently processed by indexer-worker are not listed; use <b>doveadm kick</b> instead to kick them.</p> <h3>indexer list</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] indexer list <i>user_mask</i></p>
<p>List all the queued indexing requests matching <i>user_mask</i>. It's possible to use wildcards. Requests that are currently processed by indexer-worker are not listed; use <b>doveadm who</b> instead to see them.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
