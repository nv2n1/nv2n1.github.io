---
title: "mh-alias(5)"
name: "mh-alias"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mh-alias/"
description: "mh-alias – format of nmh email-address alias files"
---

<p>mh-alias – format of nmh email-address alias files</p> <h2>DESCRIPTION</h2>
<p>Each line of an <b>nmh</b> alias file takes one of the following forms:</p>

<p><i>alias</i> <b>:</b> <i>address-group</i></p>

<p><i>alias</i> <b>;</b> <i>address-group</i></p>

<p><b>&lt;</b> <i>alias-file</i></p>

<p><b>;</b> | <b>:</b> | <b>#</b> <i>comment</i></p>
<p>where:</p>
 <pre><i>address-group</i>	:= <i>address-list</i>
			|  &lt; <i>file</i>
<i>address-list</i>	:= <i>address</i>
			|  <i>address-list</i>, <i>address</i></pre> <p>Continuation lines end with “\” followed by a newline character. This also applies to comment lines. Thus, the line following a “\”-terminated comment line is a continuation of that comment line.</p>
<p><i>Alias-file</i> and <i>file</i> are Unix file names. Alias file contents are case-insensitive, with the exception of filesystem path names.</p>
<p>If the line starts with a “&lt;”, the file named after the “&lt;” is read for more alias definitions. The reading is done recursively, so a “&lt;” may occur in the beginning of an alias file with the expected results.</p>
<p>If the <i>address-group</i> starts with a “&lt;”, the file named after the “&lt;” is read and its contents are added to the <i>address-list</i> for the alias.</p>
<p>In match, a trailing “*” on an alias will match just about anything appropriate.</p>
<p>An approximation of the way aliases are resolved at posting time is:</p>
<dl> 
<dt>1)</dt> 
<dd>Build a list of all addresses from the message to be delivered, eliminating duplicate addresses.</dd> 
<dt>2)</dt> 
<dd>For those addresses in the message that have no host specified, perform alias resolution.</dd> 
<dt>3)</dt> 
<dd>For each line in the alias file, compare “alias” against all of the existing addresses. If a match, remove the matched “alias” from the address list, and add each new address in the address-group to the address list if it is not already on the list. The alias itself is not usually output, rather the address-group that the alias maps to is output instead. If “alias” is terminated with a “;” instead of a “:”, then both the “alias” and the address are output in the correct format (with the alias quoted if necessary and the address wrapped in &lt;&gt;).</dd>
</dl>
<p>Since the <i>mh-alias</i> file is read line by line, forward references work, but backward references are not recognized.</p> <h3>Example Alias File</h3> <pre>&lt;/etc/nmh/BBoardAliases
sgroup: fred, fear, freida
fred: frated@UCI.example
b-people: Blind List: bill, betty
Unix-committee: &lt;unix.aliases
news.*: news</pre> <p>The first line says that more aliases should immediately be read from the file <b>/etc/nmh/BBoardAliases</b>. Next, “sgroup” is defined as an alias for three names, and one of them, “fred”, is a forward reference to another alias for “frated@UCI.example”.</p>
<p>The alias “b-people” is a blind list which includes the addresses “bill” and “betty”; the message will be delivered to those addresses, but the message header will show only “Blind List: ;” (not the addresses). The alias must not be terminated with, or contain, a semicolon. Note that blind lists are not supported with the <b>sendmail/pipe</b> mail transport method.</p>
<p>The definition of “Unix-committee” is given by reading the file <i>unix.aliases</i> in the user's <b>nmh</b> directory.</p>
<p>Lastly, “news.<i>anything</i>” is aliased to “news”; the full stop is just another literal character.</p> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Aliasfile:</dt> 
<dd>Default alias file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/nmh/MailAliases</dt> 
<dd>System-wide default alias file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ali/">ali</a></i>(1), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/1-whom/">whom</a></i>(1), <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3), <i><a href="/docs/linux/man/3-getpwent/">getpwent</a></i>(3), <i><a href="/docs/linux/man/8-post/">post</a></i>(8)</p> <h2>BUGS</h2>
<p>Although the forward-referencing semantics of mh-alias files prevent recursion, the <b>alias-file</b> directive may defeat this. Since the number of file descriptors is finite, such infinite recursion will terminate with a meaningless diagnostic when all the fds are used up.</p>
<p>Earlier versions of this man page showed a semicolon at the end of the blind list example. That caused the preceding alias to not be expanded. There must not be a semicolon at the end of, or within, the address group of a blind list. <b>post</b> will append the semicolon to the blind list name.</p>
