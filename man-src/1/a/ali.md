---

title: "ali(1)"
name: "ali"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ali/"
description: "ali – list nmh mail aliases"
---

<p>ali – list nmh mail aliases</p> <h2>SYNOPSIS</h2>
<pre><code>ali [-help] [-version] [-alias aliasfile] [-list | -nolist] [-user | -nouser] [aliases ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ali</b> searches the named mail alias files for each of the given <i>aliases</i>. It creates a list of addresses for those <i>aliases</i>, and writes that list on standard output. If no arguments are given, <b>ali</b> outputs all alias entries.</p>
<p>By default, when an alias expands to multiple addresses, the addresses are separated by commas and printed on as few lines as possible. If the <b>-list</b> switch is specified, and an address expands to multiple addresses, each address will appear on a separate line.</p>
<p>The <b>-user</b> switch directs <b>ali</b> to perform its processing in an inverted fashion: instead of listing the addresses that each given alias expands to, <b>ali</b> will list the aliases that expand to each given address.</p>
<p>The files specified by the profile entry “<i>Aliasfile</i>” and any additional alias files given by the <b>-alias</b> <i>aliasfile</i> switch will be read. Each <i>alias</i> is processed as described in <i><a href="/docs/linux/man/5-mh-alias/">mh-alias</a></i>(5).</p> <h2>FILES</h2>
<p>Alias files are looked up in multiple locations: if the pathname is absolute or starts with “<i>.</i>” or “<i>..</i>” it is accessed directly; otherwise tilde expansion is done on usernames, then files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory</dd> 
<dt>Aliasfile:</dt> 
<dd>For a default alias file</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-alias/">mh-alias</a></i>(5)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>aliasfile</dt> 
<dd>/etc/nmh/MailAliases</dd> 
<dt>-nolist</dt> 
 
<dt>-nouser</dt> 

</dl> <h2>CONTEXT</h2>
<p>None</p>
