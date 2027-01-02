---
title: "Rex::Commands::PkgConf(3)"
name: "rex-commands-pkgconf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-pkgconf/"
description: "Rex::Commands::PkgConf – Configure packages"
---

<p>Rex::Commands::PkgConf – Configure packages</p> <h2>DESCRIPTION</h2>
<p>With this module you can configure packages. Currently it only supports Debian (using debconf), but it is designed to be extendable.</p> <h2>SYNOPSIS</h2>
<pre><code> my %options = get_pkgconf('postfix');
 say $options{'postfix/relayhost'}-&gt;{value};
 # Only obtain one value
 my %options = get_pkgconf('postfix', 'postfix/relayhost');
 say $options{'postfix/relayhost'}-&gt;{value};
 # Set options
 set_pkgconf("postfix", [
    {question =&gt; 'chattr', type =&gt; 'boolean', value =&gt; 'false'},
    {question =&gt; 'relayhost', type =&gt; 'string', value =&gt; 'relay.example.com'},
 ]);
 # Don't update if it's already set
 set_pkgconf("mysql-server-5.5", [
    {question =&gt; 'mysql-server/root_password', type =&gt; 'string', value =&gt; 'mysecret'},
    {question =&gt; 'mysql-server/root_password_again', type =&gt; 'string', value =&gt; 'mysecret'},
 ], no_update =&gt; 1);</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>get_pkgconf($package, [$question])</h3>
<p>Use this to query existing package configurations.</p>
<p>Without a question specified, it will return all options for the specified package as a hash.</p>
<p>With a question specified, it will return only that option</p>
<p>Each question is returned with the question as the key, and the value as a hashref. The hashref contains the keys: question, value and already_set. already_set is true if the question has already been answered.</p>

<pre> # Only obtain one value
 my %options = get_pkgconf('postfix', 'postfix/relayhost');
 say $options{'postfix/relayhost'}-&gt;{question};
 say $options{'postfix/relayhost'}-&gt;{value};
 say $options{'postfix/relayhost'}-&gt;{already_set};
</pre> <h3>set_pkgconf($package, $values, [%options])</h3>
<p>Use this to set package configurations.</p>
<p>At least the package name and values must be specified. Values must be an array ref, with each item containing a hashref with the attributes specified that are required by the package configuration program.</p>
<p>For example, for debconf, this must be the question, the type and answer. In this case, the types can be any accetable debconf type: string, boolean, select, multiselect, note, text, password.</p>
<p>Optionally the option &quot;no_update&quot; may be true, in which case the question will not be updated if it has already been set.</p>
<p>See the synopsis for examples.</p>
