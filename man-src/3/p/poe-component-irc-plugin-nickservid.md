---
title: "POE::Component::IRC::Plugin::NickServID(3)"
name: "poe-component-irc-plugin-nickservid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-nickservid/"
description: "POE::Component::IRC::Plugin::NickServID – A PoCo-IRC plugin which identifies with NickServ when needed"
---

<p>POE::Component::IRC::Plugin::NickServID – A PoCo-IRC plugin which identifies with NickServ when needed</p> <h2>SYNOPSIS</h2>
<pre><code> use POE::Component::IRC::Plugin::NickServID;
 $irc-&gt;plugin_add( 'NickServID', POE::Component::IRC::Plugin::NickServID-&gt;new(
     Password =&gt; 'opensesame'
 ));</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::NickServID is a POE::Component::IRC plugin. It identifies with NickServ on connect and when you change your nick, if your nickname matches the supplied password.</p>
<p><b>Note</b>: If you have a cloak and you don't want to be seen without it, make sure you don't join channels until after you've identified yourself. If you use the AutoJoin plugin, it will be taken care of for you.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Arguments:</p>
<p>'Password', the NickServ password.</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's <b>plugin_add()</b> method.</p> <h2>OUTPUT EVENTS</h2> <h3>&quot;irc_identified&quot;</h3>
<p>This event will be sent when you have identified with NickServ. No arguments are passed with it.</p> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
