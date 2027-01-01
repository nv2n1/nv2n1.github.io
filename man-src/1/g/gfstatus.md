---
title: "gfstatus(1)"
name: "gfstatus"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfstatus/"
description: "gfstatus – display Gfarm configuration status"
---

<p>gfstatus – display Gfarm configuration status</p> <h2>SYNOPSIS</h2>
<p>gfstatus [-P path] [-d]</p><p>gfstatus [-P path] [-d | -M] [-l | -L]</p><p>gfstatus [-P path] [-d | -M] configuration_name...</p><p>gfstatus -Mm [-P path] [-d] configuration_directive...</p><p>gfstatus -V</p><h2>DESCRIPTION</h2>
<p>When no argument is specified, and neither -l nor -L option is specified, <b>gfstatus</b> displays information about the Gfarm file system.</p>
<p>When -l option is specified, configuration names are listed. When -L option is specified, configuration names and their values are listed. Both -l and -L options can be combined with the -M option to choose whether gfmd configuration or client configuration is listed. NOTE: Currently, only limited set of configuration names can be listed..</p>
<p>Example:</p>
 <pre>	$ gfstatus -L
	$ gfstatus -LM</pre> <p>When any configuration name is specified as an argument, <b>gfstatus</b> displays the current setting of the configuration. If -M option is specified, it asks gfmd about the setting, otherwise it displays the setting on localhost. NOTE: Currently, only limited set of configuration names can be specified.</p>
<p>Example:</p>
 <pre>	$ gfstatus -M digest</pre> <p>When -Mm option is specified, the <b>gfstatus</b> command treats its arguments as configuration directives which are same syntax with gfarm2.conf, and modifies the setting on gfmd. NOTE: Currently, only limited set of directives can be specified.</p>
<p>Example:</p>
 <pre>	$ gfstatus -Mm 'digest sha1'</pre> <h2>OPTIONS</h2>
<p><b>-d</b></p>
<p>Displays debug messages.</p>
<p><b>-l</b></p>
<p>Lists configuration names. This option can be used with the -M option.</p>
<p><b>-L</b></p>
<p>Lists configuration names and their values. This option can be used with the -M option.</p>
<p><b>-m</b></p>
<p>Modifies configuration setting. This option should be used with the -M option.</p>
<p><b>-M</b></p>
<p>Performs specified operation against gfmd.</p>
<p><b>-P</b> <i>path</i></p>
<p>Specifies a path name to specify a metadata server instead of the root metadata server.</p>
<p><b>-V</b></p>
<p>Displays Gfarm version.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p>
