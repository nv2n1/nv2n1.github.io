---

title: "tv_grab_is(1)"
name: "tv_grab_is"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_is/"
description: "tv_grab_is – Grab TV listings for Iceland."
---

<p>tv_grab_is – Grab TV listings for Iceland.</p> <h2>SYNOPSIS</h2>
<p>tv_grab_is --help</p><p>tv_grab_is [--config-file FILE] --configure [--gui OPTION]</p><p>tv_grab_is [--config-file FILE] [--output FILE] [--days N] [--offset N] [--quiet]</p><p>tv_grab_is --capabilities</p><p>tv_grab_is --version</p><h2>DESCRIPTION</h2>
<p>Output TV listings for several channels available in Iceland.</p>
<p>First run <b>tv_grab_is --configure</b> to choose, which channels you want to download. Then running <b>tv_grab_is</b> with no arguments will output listings in XML format to standard output.</p>
<p><b>--configure</b> Prompt for which channels, and write the configuration file.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_is.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--gui OPTION</b> Use this option to enable a graphical interface to be used. OPTION may be 'Tk', or left blank for the best available choice. Additional allowed values of OPTION are 'Term' for normal terminal output (default) and 'TermNoProgressBar' to disable the use of Term::ProgressBar.</p>
<p><b>--output FILE</b> Write to FILE rather than standard output.</p>
<p><b>--days N</b> Grab N days. The default is as many as the source carries.</p>
<p><b>--offset N</b> Start N days in the future. The default is to start from today.</p>
<p><b>--quiet</b> Suppress the progress messages normally written to standard error.</p>
<p><b>--capabilities</b> Show which capabilities the grabber supports. For more information, see &lt;http://wiki.xmltv.org/index.php/XmltvCapabilities&gt;</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--help</b> Print a help message and exit.</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5). =head1 AUTHOR</p>
<p>Yngvi Þór Sigurjónsson (yngvi@teymi.is). Heavily based on tv_grab_dk by Jesper Skov (jskov@zoftcorp.dk). tv_grab_dk originally based on tv_grab_nl by Guido Diepen and Ed Avis (ed@membled.com) and tv_grab_fi by Matti Airas.</p>
<p>Version 1.1, Eggert Thorlacius (eggert@thorlacius.com). Started out by replacing a couple of channels with XML feeds, but ended up by removing the sjonvarp.is code completely. Left in the &quot;xxx.sjonvarp.is&quot; XMLTV IDs for backwards compatibility.</p>
