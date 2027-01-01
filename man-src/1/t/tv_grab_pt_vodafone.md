---
title: "tv_grab_pt_vodafone(1)"
name: "tv_grab_pt_vodafone"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_pt_vodafone/"
description: "tv_grab_pt_vodafone – Grab TV listings for Vodafone in Portugal"
---

<p>tv_grab_pt_vodafone – Grab TV listings for Vodafone in Portugal</p> <h2>SYNOPSIS</h2>
<p>tv_grab_pt_vodafone --help</p><p>tv_grab_pt_vodafone --configure [--config-file FILE]</p><p>tv_grab_pt_vodafone [--config-file FILE] [--days N] [--offset N] [--channel xmltvid,xmltvid,...] [--output FILE] [--quiet | --debug]</p><p>tv_grab_pt_vodafone --list-channels [--config-file FILE] [--output FILE] [--quiet | --debug]</p><h2>DESCRIPTION</h2>
<p>Output TV listings in XMLTV format for many stations available in Portugal. This program consumes the EPG service from &lt;https://vodafone.pt/&gt;.</p>
<p>First you must run <b>tv_grab_pt_vodafone --configure</b> to choose which stations you want to receive.</p>
<p>Then running <b>tv_grab_pt_vodafone</b> with no arguments will get listings for the stations you chose for the maximum 7 days, including today.</p> <h2>OPTIONS</h2>
<p><b>--configure</b> Prompt for which stations to download and write the configuration file.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_pt_vodafone.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--output FILE</b> When grabbing, write output to FILE rather than standard output.</p>
<p><b>--days N</b> When grabbing, grab N days rather than everything available.</p>
<p><b>--offset N</b> Start grabbing at today + N days.</p>
<p><b>--quiet</b> Only print error-messages on STDERR.</p>
<p><b>--debug</b> Provide more information on progress to STDERR to help in debugging.</p>
<p><b>--list-channels</b> Output a list of all channels that data is available for. The list is in xmltv-format.</p>
<p><b>--capabilities</b> Show which capabilities the grabber supports. For more information, see &lt;http://wiki.xmltv.org/index.php/XmltvCapabilities&gt;</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--help</b> Print a help message and exit.</p> <h2>ERROR HANDLING</h2>
<p>If the grabber fails to download data from Vodafone, it will print an error message to STDERR and then exit with a status code of 1 to indicate that the data is missing.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variable HOME can be set to change where configuration files are stored. All configuration is stored in $HOME/.xmltv/. On Windows, it might be necessary to set HOME to a path without spaces in it.</p> <h2>CREDITS</h2>
<p>Kevin Groeneveld (kgroeneveld at gmail dot com)</p>
<p>This grabber uses code from tv_grab_pt_meo by Karl Dietz, dekarl -at- users -dot- sourceforge -dot- net, and from tv_grab_zz_sdjson by Kevin Groeneveld, kgroeneveld -at- gmail -dot- com.</p>
<p>The original idea of this grabber came from higuita's shell script, see &lt;https://github.com/higuita/vodafone.pt-xmltv&gt;.</p>
<p>Special thanks to Vodafone for building a clean, fast, and public access API; much more reliable than Meo's open API (but sadly not as open) and much better than the lack of any API from NOS.</p> <h2>AUTHOR</h2>
<p>Nuno Sénica, nsenica -at- gmail -dot- com.</p> <h2>BUGS</h2>
<p>None known.</p>
