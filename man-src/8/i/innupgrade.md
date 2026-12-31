---
title: "innupgrade(8)"
name: "innupgrade"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innupgrade/"
description: "innupgrade – Upgrade INN configuration files"
---

<p>innupgrade – Upgrade INN configuration files</p> <h2>SYNOPSIS</h2>
<p>innupgrade directory</p><p>innupgrade [-t type] -f file</p><h2>DESCRIPTION</h2>
<p><b>innupgrade</b> is intended to be run during a major upgrade of INN to fix the configuration files with any required changes. If given a directory, it will scan that directory for any files that it has updates defined for, try to perform those updates, and replace the files with updated versions if applying the updates resulted in any changes. The old versions of the files will be saved with a &quot;.OLD&quot; extension.</p>
<p>If the <b>-f</b> flag is used, only that file will be updated. If the file name doesn't match the standard file name of an INN configuration file, the optional <b>-t</b> flag may be given to specify the type. See &quot;EXAMPLES&quot; for an example of this.</p>
<p>Currently, <b>innupgrade</b> knows how to apply the following updates:</p>
<dl> 
<dt><i>incoming.conf</i></dt> 

</dl> <ul> <li>Rename <i>nolist</i> and <i>noresendid</i> to respectively <i>list</i> and <i>resendid</i>. Invert the related boolean values (since INN 2.7).</li> <li>Comment removed <i>comment</i> and <i>email</i> parameters (since INN 2.7).</li>
</ul> 
<dl> 
<dt><i>inn.conf</i></dt> 

</dl> <ul> <li>Quote values with whitespace and comment out keys with no values, required for the change in configuration parsers introduced in INN 2.4. The new format is not backward compatible with the previous parser, since the previous parser will include the double-quotes in the value of the parameter.</li> <li>Add the <i>hismethod</i> parameter if not found (introduced in INN 2.4, with the default value &quot;hisv6&quot;).</li> <li>Rename <i>nntpactsync</i> to <i>incominglogfrequency</i> (since INN 2.5). Rename <i>addnntppostingdate</i> and <i>addnntppostinghost</i> to respectively <i>addinjectiondate</i> and <i>addinjectionpostinghost</i> (since INN 2.6).</li> <li>Remove the <i>refusecybercancels</i> and <i>verifycancels</i> parameters (since INN 2.7).</li> <li>If the <i>overview.fmt</i> file exists, its content is merged in the <i>extraoverviewadvertised</i> and <i>extraoverviewhidden</i> parameters introduced in INN 2.5. The file is then renamed to <i>overview.fmt.OLD</i>.</li> <li>If the <i>sasl.conf</i> file exists, its content is merged in the <i>tlscapath</i>, <i>tlscafile</i>, <i>tlscertfile</i> and <i>tlskeyfile</i> parameters introduced in INN 2.5. The file is then renamed to <i>sasl.conf.OLD</i>.</li>
</ul> 
<dl> 
<dt><i>inn-secrets.conf</i></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Create a non-world-readable <i>inn-secrets.conf</i> file in <i>pathetc</i>, if not already existing (new in INN 2.7).</dd>
</dl> 
<dl> 
<dt><i>newsfeeds</i></dt> 

</dl> <ul> <li>Replace the use of <b>startinnfeed</b> with the appropriate direct invocation of <b>innfeed</b> or <b>imapfeed</b> (<b>startinnfeed</b> was removed in INN 2.5).</li> <li>Replace the use of <b>filechan</b> with <b>buffchan</b> in unbuffered mode (<b>filechan</b> was removed in INN 2.7).</li>
</ul> 
<dl> 
<dt><i>readers.conf</i></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Rename <i>require_ssl</i> to <i>require_encryption</i> (since INN 2.7).</dd>
</dl> 
<p>A few obsolete programs or configuration files are renamed with a &quot;.OLD&quot; extension by <b>innupgrade</b>. Obsolete man pages are directly removed.</p>
<p>Normally, <b>innupgrade</b> should be run at least on the <i>pathetc</i> directory after any upgrade of INN other than a patch release (any upgrade that changes the first or second version numbers). This may occur automatically during the upgrade process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Only act on <i>file</i> rather than working on an entire directory.</dd> 
<dt><b>-t</b> <i>type</i></dt> 
<dd>For a file specified with <b>-f</b>, parse it and upgrade it as if it were named <i>type</i>. Used for upgrading files with the same syntax as normal INN configuration files but with different names. Only makes sense in combination with <b>-f</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Upgrade any configuration files found in <i>pathetc</i> and append a &quot;.OLD&quot; extension to obsolete files in <i>pathetc</i>:</p>

<pre>    innupgrade &lt;pathetc in inn.conf&gt;
</pre>
<p>Upgrade only <i>/news/etc/inn.conf</i>:</p>

<pre>    innupgrade -f /news/etc/inn.conf
</pre>
<p>Upgrade a file named <i>inn-special.conf</i> that should have the same syntax as <i>inn.conf</i>:</p>

<pre>    innupgrade -t inn.conf -f inn-special.conf
</pre>
<p>Any upgrade rules that apply to <i>inn.conf</i> will be applied to the alternate file.</p> <h2>HISTORY</h2>
<p>Written by Russ Allbery &lt;eagle@eyrie.org&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-incoming-conf/">incoming.conf</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), inn-secrets.conf(5), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>
