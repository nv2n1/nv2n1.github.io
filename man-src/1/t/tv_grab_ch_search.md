---

title: "tv_grab_ch_search(1)"
name: "tv_grab_ch_search"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_ch_search/"
description: "tv_grab_ch_search – Grab TV listings for Switzerland (from tv.search.ch webpage)."
---

<p>tv_grab_ch_search – Grab TV listings for Switzerland (from tv.search.ch webpage).</p> <h2>SYNOPSIS</h2>
<p>tv_grab_ch_search --help</p><p>tv_grab_ch_search [--config-file FILE] --configure [--gui OPTION]</p><p>tv_grab_ch_search [--config-file FILE] [--output FILE] [--quiet] [--days N] [--offset N]</p><p>tv_grab_ch_search --list-channels</p><p>tv_grab_ch_search --capabilities</p><p>tv_grab_ch_search --version</p><h2>DESCRIPTION</h2>
<p>Output TV listings for several channels available in Switzerland and (partly) central Europe. The data comes from tv.search.ch. The grabber relies on parsing HTML so it might stop working at any time.</p>
<p>First run <b>tv_grab_ch_search --configure</b> to choose, which channels you want to download. Then running <b>tv_grab_ch_search</b> with no arguments will output listings in XML format to standard output.</p>
<p><b>--configure</b> Ask for each available channel whether to download and write the configuration file.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_ch_search.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--gui OPTION</b> Use this option to enable a graphical interface to be used. OPTION may be 'Tk', or left blank for the best available choice. Additional allowed values of OPTION are 'Term' for normal terminal output (default) and 'TermNoProgressBar' to disable the use of Term::ProgressBar.</p>
<p><b>--output FILE</b> Write to FILE rather than standard output.</p>
<p><b>--days N</b> Grab N days. The default is fourteen.</p>
<p><b>--offset N</b> Start N days in the future. The default is to start from now on (= zero).</p>
<p><b>--quiet</b> Suppress the progress messages normally written to standard error.</p>
<p><b>--list-channels</b> Write output giving &lt;channel&gt; elements for every channel available (ignoring the config file), but no programmes.</p>
<p><b>--capabilities</b> Show which capabilities the grabber supports. For more information, see &lt;http://wiki.xmltv.org/index.php/XmltvCapabilities&gt;</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--help</b> print a help message and exit.</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHORS</h2>
<p>Daniel Bittel &lt;betlit@gmx.net&gt;. Inspired by tv_grab_ch by Stefan Siegl. Patric Mueller &lt;bhaak@gmx.net&gt;. Markus Keller &lt;markus.kell.r@gmail.com&gt;.</p> <h2>BUGS</h2>
<p>If you happen to find a bug, you're requested to send a mail to one of the XMLTV mailing lists, see webpages at http://sourceforge.net/projects/xmltv/.</p>
