---

title: "tv_grab_huro(1)"
name: "tv_grab_huro"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_huro/"
description: "tv_grab_huro – Grab TV listings for Hungary."
---

<p>tv_grab_huro – Grab TV listings for Hungary.</p> <h2>SYNOPSIS</h2>
<p>tv_grab_huro --help</p><p>tv_grab_huro [--config-file FILE] --configure [--gui GUITYPE]</p><p>tv_grab_huro [--config-file FILE] [--output FILE] [--days N] [--offset N] [--slow] [--get-full-description] [--max-desc-length LENGTH] [--icons | (--local-icons DIRECTORY [--no-fetch-icons])] [--gui GUITYPE] [--quiet]</p><p>tv_grab_huro --list-channels [--icons | (--local-icons DIRECTORY [--no-fetch-icons])]</p><p>tv_grab_huro --capabilities</p><p>tv_grab_huro --version</p><h2>DESCRIPTION</h2>
<p>Output TV listings for several channels available in Hungary. The grabber relies on parsing HTML so it might stop working at any time.</p>
<p>First run <b>tv_grab_huro --configure</b> to choose, which channels you want to download. Then running <b>tv_grab_huro</b> with no arguments will output listings in XML format to standard output.</p>
<p><b>--configure</b> Prompt for which channels, and write the configuration file.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_huro.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--gui GUITYPE</b> Use this option to enable a graphical interface to be used. OPTION may be 'Tk', or left blank for the best available choice. Additional allowed values of OPTION are 'Term' for normal terminal output (default) and 'TermNoProgressBar' to disable the use of Term::ProgressBar.</p>
<p><b>--output FILE</b> Write to FILE rather than standard output.</p>
<p><b>--days N</b> Grab N days. The default is eight.</p>
<p><b>--offset N</b> Start N days in the future. The default is to start from today.</p>
<p><b>--quiet</b> Suppress the progress messages normally written to standard error.</p>
<p><b>--slow</b> Enables long strategy run: port.hu publishes only some (vital) information on the actual listing pages, the rest is shown in a separate popup window. If you'd like to parse the data from these popups as well, supply this flag. But consider that the grab process takes much longer when doing so, since many more web pages have to be retrieved.</p>
<p><b>--get-full-description</b> This is quite like <b>--slow</b> but doesn't always download data from popup window. Instead this is only requested if description in overview is truncated.</p>
<p><b>--list-channels</b> Write output giving &lt;channel&gt; elements for every channel available (ignoring the config file), but no programmes.</p>
<p><b>--capabilities</b> Show which capabilities the grabber supports. For more information, see &lt;http://wiki.xmltv.org/index.php/XmltvCapabilities&gt;</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--icons</b> and <b>--local-icons DIRECTORY</b> get the URL for channel-logos together with the channel-list. With <b>--icons</b> specified the logos(images) will be not fetched just their URL (http://...) will be written in the output XML. If called with <b>--local-icons</b>, the generated URL (file://...) will point to the the local directory DIRECTORY and all channel logos will be grabbed and saved under this place. Use <b>--no-fetch-icons</b> option to disable the icon fetching.</p>
<p><b>--max-desc-length LENGTH</b> can be used to maximize the length of the grabbed program long description. This can be useful if you have a viewer program (using this xmltv output), which can not be display userfriendly the description if it is more then LENGTH character.</p>
<p><b>--help</b> Print a help message and exit.</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHOR</h2>
<p>Attila Szekeres and Zsolt Varga. Based on tv_grab_fi by Matti Airas. Heavily patched and earlier maintained by Stefan siegl &lt;stesie@brokenpipe.de&gt;, reworked and now maintained by Balazs Molnar &lt;mbdev@freemail.hu&gt;.</p> <h2>BUGS</h2>
<p>The data source does not include full channels information and the channels are identified by short names rather than the RFC2838 form recommended by the XMLTV DTD.</p>
<p>This grabber no longer supports Romanian listings as of 2024. See &lt;https://github.com/XMLTV/xmltv/issues/227&gt;</p>
