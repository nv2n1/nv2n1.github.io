---

title: "defaults(1)"
name: "defaults"
section: "1"
letter: "d"
url: "/docs/linux/man/1-defaults/"
description: "defaults – read or modify GNUstep user defaults"
---

<p>defaults – read or modify GNUstep user defaults</p>
 <h2>SYNOPSIS</h2>
<pre><code>defaults [ action ]</code></pre><h2>DESCRIPTION</h2>
<p>The 'defaults' command lets you to read and modify a user's defaults.</p>
<p>This program replaces the old NeXTstep style dread, dwrite, and dremove programs.</p>
<p>If you have access to another user's defaults database, you may include '-u username' before any other options to use that user's database rather than your own.</p>
<p>defaults read [ domain [ key] ]</p>
<dl> 
 
<dd>read the named default from the specified domain. If no 'key' is given - read all defaults from the domain. If no 'domain' is given - read all defaults from all domains. A domain is either an application name, or &quot;NSGlobalDomain&quot;, for system level defauts. (Running programs can access two other domains, &quot;NSArgumentDomain&quot;, for command line arguments, &quot;NSRegistrationDomain&quot;, a second-chance domain in which &quot;defaults for defaults&quot; can be registered, and possibly domains for specific locales.)</dd>
</dl>
<p>defaults readkey key</p>
<dl> 
 
<dd>read the named default from all domains.</dd>
</dl>
<p>defaults write domain key value</p>
<dl> 
 
<dd>write 'value' as default 'key' in the specified domain. 'value' must be a property list in single quotes.</dd>
</dl>
<p>defaults write domain dictionary</p>
<dl> 
 
<dd>write 'dictionary' as a replacement for the specified domain. 'dictionary' must be a property list in single quotes.</dd>
</dl>
<p>defaults write</p>
<dl> 
 
<dd>reads standard input for defaults in the format produced by 'defaults read' and writes them to the database.</dd>
</dl>
<p>defaults delete [ domain [ key] ]</p>
<dl> 
 
<dd>remove the specified default(s) from the domain. If no 'key' is given - delete the entire domain.</dd>
</dl>
<p>defaults delete</p>
<dl> 
 
<dd>read standard input for a series of lines containing pairs of domains and keys for defaults to be deleted.</dd>
</dl>
<p>defaults domains</p>
<dl> 
 
<dd>lists the domains in the database (one per line)</dd>
</dl>
<p>defaults find word</p>
<dl> 
 
<dd>searches domain names, default names, and default value strings for those equal to the specified word and lists them on standard output.</dd>
</dl>
<p>defaults plist</p>
<dl> 
 
<dd>output some information about property lists</dd>
</dl>
<p>defaults help</p>
<dl> 
 
<dd>list options for the defaults command.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/GNUstep/Defaults/.GNUstepDefaults</dt> 
<dd>holds defaults for a user  </dd>
</dl> <h2>BUGS</h2>
<p>None known.</p>
 <h2>DIAGNOSTICS</h2>
<p>Hopefully self-explanatory.</p>
 <h2>HISTORY</h2>
<p>The 'defaults' command appeared in OpenStep and combined the capabilities of the earlier NeXTstep commands 'dread', 'dwrite', and 'dremove'.</p>
<p>The GNUstep version was written in 1998.</p><p>This manual page first appeared in gnustep-base 1.9.2 (March 2004).</p> <h2>AUTHORS</h2>
<p><b>defaults</b> was written by Richard Frith-Macdonald &lt;rfm@gnu.org&gt;</p>
