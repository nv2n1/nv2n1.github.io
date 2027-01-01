---
title: "update-java-alternatives(8)"
name: "update-java-alternatives"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-java-alternatives/"
description: "update-java-alternatives – update alternatives for jre/sdk installations"
---

<p>update-java-alternatives – update alternatives for jre/sdk installations</p> <h2>SYNOPSIS</h2>
<pre><code>update-java-alternatives [--jre] [--plugin] [-v|--verbose]
-l|--list [&lt;jname&gt;]
-s|--set &lt;jname&gt;
-a|--auto
-h|-?|--help</code></pre><h2>DESCRIPTION</h2>
<p>update-java-alternatives updates all alternatives belonging to one runtime or development kit for the Java language. A package does provide these information of its alternatives in /usr/lib/jvm/.&lt;jname&gt;.jinfo.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l|--list [&lt;jname&gt;]</b></dt> 
<dd>List all installed packages (or just &lt;jname&gt;) providing information to set a bunch of java alternatives. Verbose output shows each alternative provided by the packages.</dd> 
<dt><b>-a|--auto</b></dt> 
<dd>Switch all alternatives of registered jre/sdk installations to automatic mode.</dd> 
<dt><b>-s|--set &lt;jname&gt;</b></dt> 
<dd>Set all alternatives of the registered jre/sdk installation to the program path provided by the &lt;jname&gt; installation.</dd> 
<dt><b>--jre</b></dt> 
<dd>Limit the actions to alternatives belong to a runtime environment, not a development kit.</dd> 
<dt><b>--jre-headless</b></dt> 
<dd>Limit the actions to alternatives belong to the headless part of a runtime environment.</dd> 
<dt><b>--plugin</b></dt> 
<dd>Limit the actions to alternatives providing browser plugins.</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-v|--verbose</b></dt> 
<dd>Verbose output.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/jvm/.*.jinfo</i></dt> 
<dd>A text file describing a jre/sdk installation. Consists of some variables of the form &lt;var&gt;=&lt;value&gt; and a list of alternatives of the form jre|jdk &lt;name&gt; &lt;path&gt;.  </dd>
</dl> <h2>AUTHOR</h2>
<p>update-java-alternatives and this manual page was written by Matthias Klose &lt;doko@ubuntu.com&gt;.</p>
