---
title: "sreview-config(1)"
name: "sreview-config"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-config/"
description: "sreview-config – manage the SReview configuration"
---

<p>sreview-config – manage the SReview configuration</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-config --help|--config-file=FILE|--action=ACTION|--set=KEY|VALUE</code></pre><h2>DESCRIPTION</h2>
<p>sreview-config is used to manage the SReview configuration from the command line. It takes up to two options: the current configuration file to read defaults from, and the action to perform on that configuration file.</p>
<p>It can be used on upgrade of SReview to a newer version, to initialize the configuration with working settings, or to initialize the database.</p> <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Produce help output.</p> <h3><b>--config-file</b>=FILE</h3>
<p>Use &quot;FILE&quot; as the configuration file to read defaults from. If this parameter is not specified, then sreview-config will try the file &quot;config.pm&quot; in the directory pointed to by the &quot;SREVIEW_WDIR&quot; environment variable, followed by &quot;/etc/sreview/config.pm&quot;, and then fall back on the builtin defaults.</p> <h3><b>--set</b>=KEY=VALUE</h3>
<p>After reading the selected config file (see &quot;--config-file&quot;) and before performing the requested action, set the value of configuration setting &quot;KEY&quot; to &quot;VALUE&quot;.</p>
<p>This option can be repeated multiple times as needed.</p> <h3><b>--action</b>=ACTION</h3>
<p>Perform ACTION, which can be one of:</p>
<p><i>dump</i></p>
<p>Write the current configuration to standard output. <b>Note</b>: Do <i>not</i> redirect the output of this command to the active configuration file, since that will overwrite the active configuration file with empty data before it is read by &quot;sreview-config&quot;, which will not work. See &quot;update&quot; for that.</p>
<p><i>initdb</i></p>
<p>Read the configuration file, then initialize the database that is configured.</p>
<p>Note that this action is not strictly necessary; sreview-web will implicitly initialize and upgrade the database to the latest version at startup.</p>
<p><i>update</i></p>
<p>Read the configuration file, then rewrite it with new settings that are not found in the current configuration file, as well as incorporating configuration settings that were set with &quot;--set&quot;.</p>
<p>This is useful on upgrade of SReview, so that new configuration options can be added to the configuration file without loss of old options. It can also be used as a way to configure &quot;sreview&quot;.</p> <h3><b>--get</b>=KEY</h3>
<p>Get the value of KEY, in JSON format</p>
