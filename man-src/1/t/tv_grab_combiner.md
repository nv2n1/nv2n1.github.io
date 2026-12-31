---

title: "tv_grab_combiner(1)"
name: "tv_grab_combiner"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_combiner/"
description: "tv_grab_combiner – Grab listings by combining data from several grabbers."
---

<p>tv_grab_combiner – Grab listings by combining data from several grabbers.</p> <h2>SYNOPSIS</h2>
<p>tv_grab_combiner --help</p><p>tv_grab_combiner --configure [--config-file FILE]</p><p>tv_grab_combiner [--config-file FILE] [--days N] [--offset N] [--output FILE] [--quiet]</p><h2>DESCRIPTION</h2>
<p>Output TV and listings in XMLTV format by combining data from several other grabbers.</p>
<p>First you must run <b>tv_grab_combiner --configure</b> to choose which grabbers you want to grab data with and how these grabbers should be configured.</p>
<p>Then you can run <b>tv_grab_combiner</b> with the --days and --offset options to grab data. Omitting these options will use the default values for these parameters for each grabber. Since these defaults differs between grabbers, you might end up with data for different periods of time for different channels.</p> <h2>OPTIONS</h2>
<p><b>--configure</b> Prompt for which grabbers to use, how these grabbers shall be configured and write the configuration file.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_combiner.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--output FILE</b> When grabbing, write output to FILE rather than standard output.</p>
<p><b>--days N</b> When grabbing, grab N days rather than 5.</p>
<p><b>--offset N</b> Start grabbing at today + N days. N may be negative.</p>
<p><b>--quiet</b> Suppress the progress-bar normally shown on standard error.</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--help</b> Print a help message and exit.</p> <h2>ERROR HANDLING</h2>
<p>If any of the called grabbers exit with an error, tv_grab_combiner will exit with a status code of 1 to indicate that the data is incomplete. If any grabber produces output that is not well-formed xml, the output from that grabber will be ignored and tv_grab_combiner will exit with a status code of 1.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variable HOME can be set to change where configuration files are stored. All configuration is stored in $HOME/.xmltv/.</p> <h2>AUTHOR</h2>
<p>Mattias Holmlund, mattias -at- holmlund -dot- se.</p>
