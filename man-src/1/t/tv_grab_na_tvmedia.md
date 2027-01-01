---
title: "tv_grab_na_tvmedia(1)"
name: "tv_grab_na_tvmedia"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_na_tvmedia/"
description: "tv_grab_na_tvmedia – Grab TV listings for North America."
---

<p>tv_grab_na_tvmedia – Grab TV listings for North America.</p> <h2>SYNOPSIS</h2>
<p>tv_grab_na_tvmedia --help</p><p>tv_grab_na_tvmedia --configure [--config-file FILE]</p><p>tv_grab_na_tvmedia [--config-file FILE] [--days N] [--offset N] [--output FILE] [--quiet]</p><p>tv_grab_na_tvmedia --list-channels [--config-file FILE] [--output FILE] [--quiet]</p><h2>DESCRIPTION</h2>
<p>Outputs TV listings in XMLTV format for stations available in North America. Data is provided by TVMedia Inc.</p>
<p>The grabber requires an _active_ subscription to XMLTVListings.com, as well as at least one lineup selected from your account page. Then you can run <b>tv_grab_na_tvmedia --configure</b> to set your API key and which lineup you want to receive.</p>
<p>Then running <b>tv_grab_na_tvmedia</b> with no arguments will get listings for all the channels you in your lineup, as you configured on XMLTVListings.com</p> <h2>OPTIONS</h2>
<p><b>--configure</b> Prompt for which stations to download and write the configuration file.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_na_tvmedia.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--output FILE</b> When grabbing, write output to FILE rather than standard output.</p>
<p><b>--days N</b> When grabbing, grab N days rather than 5.</p>
<p><b>--offset N</b> Start grabbing at today + N days. Also supports negative offset for past listings.</p>
<p><b>--quiet</b> Only print error-messages on STDERR.</p>
<p><b>--debug</b> Provide more information on progress to stderr to help in debugging.</p>
<p><b>--list-channels</b> Output a list of all channels that data is available <br/> for. The list is in xmltv-format.</p>
<p><b>--capabilities</b> Show which capabilities the grabber supports. For more information, see &lt;http://wiki.xmltv.org/index.php/XmltvCapabilities&gt;</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--help</b> Print a help message and exit.</p> <h2>ERROR HANDLING</h2>
<p>If the grabber fails to download data, it will print an errormessage to STDERR and then exit with a status code of 1 to indicate that the data is missing.</p> <h2>CREDITS</h2>
<p>Grabber written by Matthew April on behalf of TVMedia.ca This documentation copied from tv_grab_cz, This code modified from tv_grab_cz, by Mattias Holmlund, mattias -at- holmlund -dot- se.</p> <h2>BUGS</h2>
<p>None known.</p>
