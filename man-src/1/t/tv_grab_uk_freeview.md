---
title: "tv_grab_uk_freeview(1)"
name: "tv_grab_uk_freeview"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_uk_freeview/"
description: "tv_grab_uk_freeview – Grab TV listings for UK (Freeview)."
---

<p>tv_grab_uk_freeview – Grab TV listings for UK (Freeview).</p> <h2>SYNOPSIS</h2>
<p>tv_grab_uk_freeview --help</p><p>tv_grab_uk_freeview [--config-file FILE] --configure [--gui OPTION]</p><p>tv_grab_uk_freeview [--config-file FILE] [--output FILE] [--days N] [--offset N] [--fast] [--quiet] [--debug]</p><p>tv_grab_uk_freeview --list-channels [--config-file FILE] [--output FILE] [--quiet] [--debug]</p><h2>DESCRIPTION</h2>
<p>Output TV listings for channels available on Freeview (UK).</p>
<p>First run <b>tv_grab_uk_freeview --configure</b> to choose, which channels you want to download. Then running <b>tv_grab_uk_freeview</b> with no arguments will output listings in XML format to standard output.</p>
<p>Channel ids will be output either as the Freeview channel number (e.g. 101 for BBC One HD) or as the internal channel id (e.g. 17536 for BBC One HD). You can set this option during --configure.</p>
<p><b>--configure</b> Prompt for which channels, and write the configuration file.</p>
<p><b>--gui OPTION</b> Use this option to enable a graphical interface to be used. OPTION may be 'Tk', or left blank for the best available choice. Additional allowed values of OPTION are 'Term' for normal terminal output (default) and 'TermNoProgressBar' to disable the use of Term::ProgressBar.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_uk_freeview.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--days N</b> Grab N days. The default is 7 days.</p>
<p><b>--offset N</b> Start N days in the future. The default is to start from today.</p>
<p><b>--fast</b> Only fetch summary information for each programme. This is only title, start/stop times, episode number.</p>
<p><b>--output FILE</b> Write to FILE rather than standard output.</p>
<p><b>--quiet</b> Suppress the progress messages normally written to standard error.</p>
<p><b>--debug</b> Provide more information on progress to standard error to help in debugging.</p>
<p><b>--list-channels</b> Output a list (in xmltv format) of all channels that can be fetched.</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--help</b> Print a help message and exit.</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHOR</h2>
<p>Geoff Westcott, February 2024</p> <h2>BUGS</h2>
<p>None known.</p>
