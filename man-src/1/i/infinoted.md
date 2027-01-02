---
title: "infinoted(1)"
name: "infinoted"
section: "1"
letter: "i"
url: "/docs/linux/man/1-infinoted/"
description: "infinoted – dedicated server for the infinote protocol (e.g. Gobby)"
---

<p>infinoted – dedicated server for the infinote protocol (e.g. Gobby)</p> <h2>SYNOPSIS</h2>
<pre><code>infinoted-0.7 [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>infinoted</b> is a dedicated server which allows clients to edit plain text documents and source files collaboratively over a network. Changes to the documents are synchronized instantly to the other clients.</p>
<p>This server supports the infinote protocol as implemented by libinfinity. Example clients include Gobby 0.5.x, Kobby and a special plugin for gedit. It is <b>not</b> compatible to the older libobby protocol.</p>
<p>It comes with a list of plugins like autosave, dbus integration and others. For a complete list see https://github.com/gobby/gobby/wiki/Dedicated%20Server. The default plugin is note-text. It needs to be added along with any other plugins that one might want to enable.</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-c</b>, <b>--config-file</b>=<i>CONFIG-FILE</i></dt> 
<dd>Load the given configuration file instead of looking at the standard locations.</dd> 
<dt><b>-k</b>, <b>--key-file</b>=<i>KEY-FILE</i></dt> 
<dd>The server's private key</dd> 
<dt><b>-c</b>, <b>--certificate-file</b>=<i>CERTIFICATE-FILE</i></dt> 
<dd>The server's certificate</dd> 
<dt><b>--certificate-chain</b></dt> 
<dd>The certificate chain to the root certificate, if not included in the file given in --certificate-file.</dd> 
<dt><b>--create-key</b></dt> 
<dd>Creates a new random private key</dd> 
<dt><b>--create-certificate</b></dt> 
<dd>Creates a new self-signed certificate using the given key</dd> 
<dt><b>-p</b>, <b>--port-number</b>=<i>PORT</i></dt> 
<dd>The port number to listen on</dd> 
<dt><b>--listen-address</b>=<i>ADDRESS</i></dt> 
<dd>The IP address to listen on</dd> 
<dt><b>--security-policy</b>=<i>no-tls</i>|allow-tls|require-tls</dt> 
<dd>How to decide whether to use TLS</dd> 
<dt><b>-r</b>, <b>--root-directory</b>=<i>DIRECTORY</i></dt> 
<dd>A directory to save the document tree into in infinoted-xml format. This is the location where the tree is kept persistently so that it is available again after server restart. Usually, documents are saved in this tree 60 seconds after the last user left the session. In addition to this, when the autosave plugin is enabled, it is possible to save sessions into the tree periodically. The default directory is ~/.infinote.</dd> 
<dt><b>--plugins</b>=<i>PLUGIN</i></dt> 
<dd>Additional plugin to load. Repeat the option on the command-line to specify multiple plugins and semi-colons in the configuration file. Plugin options can be configured in the configuration file (one section for each plugin), or with the --plugin-parameter option.</dd> 
<dt><b>--plugin-parameter</b>=<i>PLUGIN:KEY:VALUE</i></dt> 
<dd>Sets the option KEY for plugin PLUGIN to the given VALUE. Normally, plugin options are specified in the configuration file, but this command line option allows one to set or override plugin options on the command line.</dd> 
<dt><b>-P</b>, <b>--password</b>=<i>PASSWORD</i></dt> 
<dd>Require given password on connections</dd> 
<dt><b>--pam-service</b>=<i>SERVICE</i></dt> 
<dd>Authenticate clients against given pam service on connection</dd> 
<dt><b>--pam-allow-user</b>=<i>USERS</i></dt> 
<dd>Users allowed to connect after pam authentication. Separate entries with semicolons.</dd> 
<dt><b>--pam-allow-group</b>=<i>GROUPS</i></dt> 
<dd>Group allowed to connect after pam authentication. Separate entries with semicolons.</dd> 
<dt><b>-d</b>, <b>--daemonize</b></dt> 
<dd>Daemonize the server</dd> 
<dt><b>-D</b>, <b>--kill-daemon</b></dt> 
<dd>Kill a running daemon</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p><b>infinoted</b> and <b>libinfinity</b> were written by Armin Burgmeier &lt;armin@arbur.net&gt;</p>
