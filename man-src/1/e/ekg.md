---

title: "ekg(1)"
name: "ekg"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ekg/"
description: "ekg – A Gadu-Gadu compatible client."
---

<p> ekg &#8211; A Gadu-Gadu compatible client.</p>
<h2>SYNOPSIS</h2>
<p> <code>ekg [</code> <code>options</code> <code>]</code> <code>[</code> <code>commands</code> <code>]</code> </p>
<h2>DESCRIPTION</h2>
<p> <code>ekg</code> is an experimental Gadu-Gadu client. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h&nbsp;[--help]</code></dt>
<dd> Shows command line options.</dd>
<dt><code>-u username&nbsp;[--user username]</code></dt>
<dd> Starts ekg with other By default config files are stored in ~/.gg/ (if there is a non-empty $CONFIG_DIR environment variable, ~/$CONFIG_DIR/gg/ is used instead); this option gives ability to create subdirectories structure with other setups.</dd>
<dt><code>-t theme&nbsp;[--theme theme]</code></dt>
<dd> Loads theme from the specified file.</dd>
<dt><code>-c file&nbsp;[--control-pipe file]</code></dt>
<dd> Creates a named pipe that can be used to control the client.</dd>
<dt><code>-n&nbsp;[--no-auto]</code></dt>
<dd> Don&#8217;t connect automagically. After starting program won&#8217;t automatically connect to the gg servers.</dd>
<dt><code>-N&nbsp;[--no-global-config]</code></dt>
<dd> Don&#8217;t load global configuration file (i.e. /etc/ekg.conf) after user&#8217;s one.</dd>
<dt><code>-a&nbsp;[--away[=description]]</code></dt>
<dd> After connecting sets the status to &quot;away&quot;.</dd>
<dt><code>-b&nbsp;[--back[=description]]</code></dt>
<dd> After connecting sets the status to &quot;back&quot;.</dd>
<dt><code>-i&nbsp;[--invisible[=description]]</code></dt>
<dd> After connecting sets the status to &quot;invisible&quot;.</dd>
<dt><code>-p&nbsp;[--private]</code></dt>
<dd> After connecting change to &quot;private mode&quot;.</dd>
<dt><code>-v&nbsp;[--version]</code></dt>
<dd> Prints the client and libgadu library version.</dd>
<dt><code>-f name&nbsp;[--frontend name]</code></dt>
<dd> Selects given user interface. </dd>
</dl>
