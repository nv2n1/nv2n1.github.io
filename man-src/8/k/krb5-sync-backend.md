---
title: "krb5-sync-backend(8)"
name: "krb5-sync-backend"
section: "8"
letter: "k"
url: "/docs/linux/man/8-krb5-sync-backend/"
description: "krb5-sync-backend – Manipulate Kerberos password and status change queue"
---

<p>krb5-sync-backend – Manipulate Kerberos password and status change queue</p> <h2>SYNOPSIS</h2>
<pre><code>krb5-sync-backend (help|manual)</code></pre><p>krb5-sync-backend (disable|enable) [-d queue] user</p><p>krb5-sync-backend list [-d queue]</p><p>krb5-sync-backend process [-s] [-d queue]</p><p>krb5-sync-backend password [-d queue] user ad &lt; password</p><p>krb5-sync-backend purge [-d queue] days</p><h2>DESCRIPTION</h2>
<p><b>krb5-sync-backend</b> provides an interface to the queue of pending password and account status changes written by either this utility or by the synchronization plugin after failures. It can queue account enables, disables, or password changes for Active Directory, list the queued actions, or process the queued actions with <b>krb5-sync</b> (telling it to take its action from a file).</p>
<p>The queue directory will contain files with names in the format:</p>

<pre>    &lt;username&gt;-&lt;domain&gt;-&lt;action&gt;-&lt;timestamp&gt;-&lt;count&gt;
</pre>
<p>where &lt;username&gt; is the name of the affected account (&quot;/&quot; will be replaced with &quot;.&quot; in the file name and the realm will be removed), &lt;domain&gt; is &quot;ad&quot;, &lt;action&gt; is either &quot;enable&quot; (used for both enabling and disabling accounts) or &quot;password&quot;, &lt;timestamp&gt; is a ISO 8601 timestamp in UTC, and &lt;count&gt; is a two-digit zero-padded number between 0 and 99 (so that we can handle multiple changes that arrive in the same second). Each file contains a queued change in the format described in <i>krb5-sync</i>(8).</p>
<p>Supported arguments to <b>krb5-sync-backend</b> are:</p>
<dl> 
<dt>disable <i>user</i></dt> 
<dd>Queue a disable action (in Active Directory, as that's the only system currently supported for enable and disable) for <i>user</i>.</dd> 
<dt>enable <i>user</i></dt> 
<dd>Queue an enable action (in Active Directory, as that's the only system currently supported for enable and disable) for <i>user</i>.</dd> 
<dt>help</dt> 
<dd>List the supported commands.</dd> 
<dt>list</dt> 
<dd>List the current contents of the queue.</dd> 
<dt>manual</dt> 
<dd>Display this documentation.</dd> 
<dt>process</dt> 
<dd>Process the queue. All queued actions will be sorted alphanumerically (which due to the timestamp means that all changes for a particular user of a particular type will be done in the order queued). <b>krb5-sync</b> will be called for each queued action, as long as it continues to succeed. If it fails for a queued action, all other actions sharing the same username, domain, and action will be skipped and queue processing will continue with the next action that differs in one of those three parameters.</dd> 
<dt>password <i>user</i> ad &lt; <i>password</i></dt> 
<dd>Queue a password change for <i>user</i> in Active Directory, setting their password to <i>password</i>. By default, <i>password</i> is read from standard input. It can also be passed as a command-line argument, but this is less secure since the password is then readable by anyone on the system who can see the command-line arguments of processes. <p>The entire standard input is taken as the password, including any trailing newlines, so be careful how the password is provided. If using something like <b>echo</b>, use &quot;echo -n&quot; or the &quot;\c&quot; flag, depending on your system.</p> </dd> 
<dt>purge <i>days</i></dt> 
<dd>Delete all queued actions last modified longer than <i>days</i> days ago. This can be used to clean up old failed change propagations in situations where accounts may be created or have password changes queued that are later removed and never created in other environments.</dd>
</dl> <h2>OPTIONS</h2>
<p>Options must be specified after the command.</p>
<dl> 
<dt><b>-d</b> <i>queue</i>, <b>--directory</b>=<i>queue</i></dt> 
<dd>Use <i>queue</i> as the queue directory instead of the default of <i>/var/spool/krb5-sync</i>. This also changes the lock file accordingly. This option is supported for all commands except &quot;help&quot; and &quot;manual&quot;.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>This option is only allowed for the &quot;process&quot; command. Filter out the output of <b>krb5-sync</b> to ignore common errors and success messages and only show uncommon errors. This option will filter out all output when <b>krb5-sync</b> is successful and will filter out error messages that normally indicate the account is missing in Active Directory. The regexes can be modified at the start of this script.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/sbin/krb5-sync</i></dt> 
<dd>The path to the <b>krb5-sync</b> utility. This may be changed at the top of this script.</dd> 
<dt><i>/var/spool/krb5-sync</i></dt> 
<dd>The default path to the queue. This must match the queue_dir parameter in <i>krb5.conf</i> used by the plugin. It can be changed at the top of this script.</dd> 
<dt><i>/var/spool/krb5-sync/.lock</i></dt> 
<dd>An empty file used for locking the queue. When writing to or querying the queue, <b>krb5-sync-backend</b> will open and lock this file with the Perl flock function, which normally calls <i><a href="/docs/linux/man/2-flock/">flock</a></i>(2). Any other queue writers need to use the same locking mechanism for safe operation.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007, 2008, 2010, 2012, 2013 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><i>krb5-sync</i>(8)</p>
<p>The current version of this program is available from its web page at &lt;http://www.eyrie.org/~eagle/software/krb5-sync/&gt;.</p>
