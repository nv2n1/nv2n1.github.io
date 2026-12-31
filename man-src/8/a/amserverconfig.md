---
title: "amserverconfig(8)"
name: "amserverconfig"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amserverconfig/"
description: "amserverconfig – program to setup initial Amanda configuration"
---

<p>amserverconfig – program to setup initial Amanda configuration</p> <h2>SYNOPSIS</h2>
<pre><code>amserverconfig config [--template template] [--no-vtape] [--tapetype tapetype] [--tpchanger tpchanger] [--tapedev tapedev] [--changerfile changerfile] [--changerdev changerdev] [--labelstr labelstr] [--mailto mailto] [--dumpcycle dumpcycle] [--runspercycle runspercycle] [--runtapes runtapes] [--tapecycle tapecycle] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>After Amanda rpms are successfully installed, <b>amserverconfig</b> will setup initial Amanda configuration files. It will create /var/lib/amanda/guntar-lists directory if one does not exist. <b>amserverconfig</b> does not change existing Amanda configurations. <b>amserverconfig</b> must be run by user backup.</p> <h2>OPTIONS</h2>
<p>Options may be abbreviated, as long as the abbreviation is not ambiguous. Option argument can either separated by '=' or a space. Example: --templ=harddisk --tapedev /dev/nst0</p>
<p><b>amserverconfig</b> builds a new &quot;config&quot; Amanda configuration. Customize the configuration with the options below.</p>
<p><b>--template template</b></p>
<p>build Amanda configuration with pre-configured template files. Currently, <b>harddisk</b>, <b>single-tape</b>, <b>tape-changer</b> and <b>S3</b> are the valid inputs for this option. Pre-configured template files can be found in /var/lib/amanda/template.d. This option may be combined with other options.</p><p>If tape-changer is chosen for this option, program mtx is required. <b>amserverconfig</b> will search for mtx in the following directory: &quot;/usr/sbin&quot;, &quot;/usr/local/sbin&quot;, &quot;/usr/local/bin&quot;, &quot;/usr/bin&quot;, &quot;/bin&quot; and backup's PATH.</p>
<p>If harddisk is chosen and --no-vtape is not specified, <b>amserverconfig</b> will create and label virtual tape file://var/lib/amanda/vtapes/$config.</p> <p><b>--no-vtape</b></p>
<p>Do not create virtual tapes in the harddisk template case.</p>
<p><b>--tapedev tapedev</b></p>
<p>The path name of non-rewinding tape device. default [file://var/lib/amanda/vtapes/$config]</p>
<p><b>--tpchanger tpchanger</b></p>
<p>The name of the tape changer. default [chg-disk]</p>
<p><b>--changerdev changerdev</b></p>
<p>A tape changer configuration parameter. default [/dev/null]</p>
<p><b>--changerfile changerfile</b></p>
<p>A tape changer configuration parameter. default [/etc/amanda/$config/changer.conf]</p>
<p><b>--labelstr labelstr</b></p>
<p>The tape label constraint regular expression. default [^$config-[0-9][0-9]*$]</p><p>If this option is used with --template=harddisk, only alphanumeric string is supported.</p> <p><b>--tapetype tapetype</b></p>
<p>The type of tape drive associated with tapedev or tpchanger. default [HARDDISK]</p>
<p><b>--mailto mailto</b></p>
<p>A space separated list of recipients for mail reports. default [backup]</p>
<p><b>--dumpcycle dumpcycle</b></p>
<p>The number of days in the backup cycle. default [1week]</p>
<p><b>--runspercycle runspercycle</b></p>
<p>The number of days in the backup cycle. default [5]</p>
<p><b>--runtapes runtapes</b></p>
<p>The maximum number of tapes used in a single run. default [1]</p>
<p><b>--tapecycle tapecycle</b></p>
<p>The size of tape rotation. default [25]</p>
<p><b>--help</b></p>
<p>Display usage.</p> <h2>FILES</h2>
<p><b>/var/lib/amanda/template.d</b></p>
<p>Amanda configuration template files install location</p>
<p><b>/var/lib/amanda</b></p>
<p>backup home directory</p>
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
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/8-amaddclient/">amaddclient</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Kevin Till</b> &lt;kevin.till@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
