---
title: "tv_grab_zz_sdjson(1)"
name: "tv_grab_zz_sdjson"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_zz_sdjson/"
description: "tv_grab_zz_sdjson – Grab TV listings from Schedules Direct SD-JSON service."
---

<p>tv_grab_zz_sdjson – Grab TV listings from Schedules Direct SD-JSON service.</p> <h2>SYNOPSIS</h2>
<p>tv_grab_zz_sdjson --help</p><p>tv_grab_zz_sdjson --info</p><p>tv_grab_zz_sdjson --version</p><p>tv_grab_zz_sdjson --capabilities</p><p>tv_grab_zz_sdjson --description</p><p>tv_grab_zz_sdjson [--config-file FILE] [--days N] [--offset N] [--output FILE] [--quiet] [--debug]</p><p>tv_grab_zz_sdjson --configure [--config-file FILE]</p><h2>DESCRIPTION</h2>
<p>This is an XMLTV grabber for the Schedules Direct (http://www.schedulesdirect.org) JSON API.</p> <h2>CONFIGURATION</h2>
<p>Run tv_grab_zz_sdjson with the --configure option to create a config file.</p>
<p>MythTV does not use the default XMLTV config file path. If using MythTV you should also specify the config file such as:</p>

<pre>    tv_grab_zz_sdjson --configure --config-file ~/.mythtv/source_name.xmltv
</pre>
<p>Doing the XMLTV config from within the MythTV GUI seems very flaky so you are probably better off configuring from the command line.</p> <h2>AUTHOR</h2>
<p>Kevin Groeneveld (kgroeneveld at gmail dot com)</p>
