---
title: "edu-sync-cli-add(1)"
name: "edu-sync-cli-add"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edu-sync-cli-add/"
description: "edu-sync-cli add – Adds a new account to the configuration"
---

<p>edu-sync-cli add – Adds a new account to the configuration</p> <h2>SYNOPSIS</h2>
<pre><code>edu-sync-cli add [OPTIONS] &lt;URL&gt; &lt;PATH&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Adds a new account to the configuration</p> <h3>Arguments:</h3>
<dl> 
 
<dd>&lt;URL&gt;</dd> 
 
<dd>The URL of the Moodle instance</dd> 
 
<dd>&lt;PATH&gt;</dd> 
 
<dd>The path to download resources to</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-u</b>, <b>--username</b> &lt;USERNAME&gt;</p>
<dl> 
 
<dd>The username of the account.</dd> 
 
<dd>If set, you will be prompted the corresponding password which will be used to retrieve the token. If unset, you must supply the token yourself.</dd> 
 
<dd>Find the token on your Moodle instance's website in your user account settings as the security key for the Moodle mobile web service. If you cannot find it, make sure that your Moodle instance supports the Moodle mobile web service, which is also required for the official Moodle app. The token is being saved your config file.</dd>
</dl>
<p><b>-l</b>, <b>--lang</b> &lt;LANG&gt;</p>
<dl> 
 
<dd>A language to force for resource retrieval</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
