---
title: "amaddclient(8)"
name: "amaddclient"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amaddclient/"
description: "amaddclient – program to add client to an existing Amanda configuration"
---

<p>amaddclient – program to add client to an existing Amanda configuration</p> <h2>SYNOPSIS</h2>
<pre><code>amaddclient --config config ||
--client client name ||
--diskdev directory to backup [--m] [--dumptype string] [--includefile string] [--includelist string] [--excludefile string] [--excludelist string] [--user string] [--auth string] [--gnutar_list_dir string] [--amandates string] [--no-client-update] [--batch] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>After Amanda rpms are successfully installed and <b>amserverconfig</b> is run, <b>amaddclient</b> will add client to the Amanda configuration. <b>amaddclient</b> create or update Amanda <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) file and create or update /var/lib/amanda/.amandahosts file on the server.</p>
<p>If --no-client-update is not specified, <b>amaddclient</b> will attempt to update or create /var/lib/amanda/.amandahost, amanda-client.conf and gnutar-lists on the client. (See <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) and <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) for detail.)</p>
<p><b>amaddclient</b> must be run by user backup.</p>
<p>--config, --client and --diskdev must be specified.</p> <h2>OPTIONS</h2> <p>Options may be abbreviated, as long as the abbreviation is not ambiguous. Option argument can either separated by '=' or a space. Example: --conf=v253, --client client8.zmanda.com</p> <p><b>--config config</b></p>
<p>Amanda configuration which this program will add the client to.</p>
<p><b>--client client</b></p>
<p>The name of the client machine to add. FQDN name recommended.</p>
<p><b>--diskdev diskdev</b></p>
<p>Directory for this Amanda configuration to backup.</p>
<p><b>--m</b></p>
<p>Modify existing entry in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) file.</p><p>Note: if <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) file has been modified manually, this option might not work.</p> <p><b>--dumptype dumptype</b></p>
<p>dumptype to use. Dumptype must be defined in /etc/amanda/template.d/dumptypes or /etc/amanda/$config/amanda.conf file. Default: [user-tar]</p>
<p><b>--user string</b></p>
<p>name of user using <b>amrecover</b> on the client, default is root.</p>
<p><b>--auth string</b></p>
<p>authentication method to use when running <b>amrecover</b> from the client , default is bsdtcp.</p>
<p><b>--gnutar_list_dir string</b></p>
<p>directory where gnutar keep its state file on the client. Absolute path required. Default is /var/lib/amanda/gnutar-lists. If --no-client-update is not set, this program will attempt to create the directory on the client.</p>
<p><b>--amandates string</b></p>
<p>file where amanda keep the date of each dumplevel on the client, default is /etc/amandates.</p>
<p><b>--batch</b></p>
<p>Turn on batch mode when copying files to the client, default is off</p>
<p><b>--no-client-update</b></p>
<p>If this option is set, <b>amaddclient</b> will not attempt to update/create .amandahosts, amanda-client.conf and gnutar-lists file on the client.</p>
<p><b>--help</b></p>
<p>Display usage.</p>
 <p>If any of the following four options are used, <b>amaddclient</b> will extend the dumptype definition to an in-line definition in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) file.</p> <p><b>--includefile string</b></p>
<p>string is a glob expression</p>
<p><b>--includelist string</b></p>
<p>string is a file name on the client containing glob expressions. Specify either --includefile or --includelist.</p>
<p><b>--excludefile string</b></p>
<p>string is a glob expression</p>
<p><b>--excludelist string</b></p>
<p>string is a file name on the client containing glob expressions. Specify either --excludefile or --excludelist.</p> <h2>FILES</h2>
<p><b>/var/lib/amanda/template.d</b></p>
<p>Amanda configuration template files install location</p>
<p><b>/var/lib/amanda</b></p>
<p>backup home directory</p>
<p><b>/var/lib/amanda/.amandahosts</b></p>
<p>Amanda authentication file.</p>
<p><b>/var/lib/amanda/gnutar-lists</b></p>
<p>A directory which contains backup timestamp and list of files backed up.</p>
<p><b>/etc/amanda/$config</b></p>
<p>Amanda configuration files location for $config(e.g: DailySet1).</p>
<p><b>/etc/amanda/template.d</b></p>
<p>A directory contains dumptypes and tapetypes files used by all Amanda configurations.</p>
<p><b>/etc/amandates</b></p>
<p>Amanda file on the client. It keeps track of structures of previous dumps.</p>
<p><b>/tmp/amanda</b></p>
<p>directory contains Amanda debug log files.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, 1 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/8-amserverconfig/">amserverconfig</a></b>(8), <b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1), <b><a href="/docs/linux/man/1-ssh-add/">ssh-add</a></b>(1), <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Kevin Till</b> &lt;kevin.till@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
