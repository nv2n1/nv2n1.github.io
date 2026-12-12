---

title: "mulk(1)"
name: "mulk"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mulk/"
description: "mulk – Non-interactive multi-connection network downloader with image filtering and Metalink support."
---

<p> mulk &#8211; Non-interactive multi-connection network downloader with image filtering and Metalink support.</p>
<h2>SYNOPSIS</h2>
<p> <code>mulk [OPTION]&#8230; [URL]&#8230; </code></p>
<h2>DESCRIPTION</h2>
<p> Multi-connection command line tool for downloading Internet sites with image filtering and Metalink support. Similar to wget and cURL, but it manages up to 50 simultaneous and parallel links. Main features are: HTML code parsing, recursive fetching, Metalink retrieving, segmented download and image filtering by width and height. It is based on libcurl, libtidy and libxml2. </p>
<h2>GENERAL OPTIONS</h2>
<dl>
<dt>--version</dt>
<dd> Show <code>Mulk</code> version number.</dd>
<dt>-h, --help</dt>
<dd> Show this help message.</dd>
<dt>-q, --quiet</dt>
<dd> Quiet (no output).</dd>
<dt>-v, --verbose</dt>
<dd> Verbosity enabled.</dd>
<dt>-d, --depth</dt>
<dd> Link depth when downloading Internet sites.</dd>
<dt>-t, --option-file</dt>
<dd> Text file with list of options. The file accepts only long options without &#8216;&#8211;&#8216;. The lines starting with &#8216;#&#8217; are skipped.</dd>
<dt>-f, --url-file</dt>
<dd> Text file with list of URLs to download. The lines starting with &#8216;#&#8217; are skipped.</dd>
<dt>-l, --metalink-file</dt>
<dd> Metalink XML file to download.</dd>
<dt> --metalink-location</dt>
<dd> Location origin of the file to download.</dd>
<dt> --metalink-os</dt>
<dd> Operating system of the file to download.</dd>
<dt>-r, --report-file</dt>
<dd> Generate a report in a text file.</dd>
<dt>-c, --report-csv-file</dt>
<dd> Generate a report in a CSV file.</dd>
<dt>-p, --max-sim-conns-per-host</dt>
<dd> Maximum simultaneous connections per each host (default = 2, max value = 5).</dd>
<dt>-m, --max-sim-conns</dt>
<dd> Maximum simultaneous connections (default = 50, maxvalue = 50).</dd>
<dt>-x, --disable-site-save</dt>
<dd> Don&#8217;t save whole site tree to disk (enabled by default).</dd>
<dt>-g, --save-gif-image</dt>
<dd> Save only GIF images.</dd>
<dt>-n, --save-png-image</dt>
<dd> Save only PNG images.</dd>
<dt>-j, --save-jpeg-image</dt>
<dd> Save only JPEG images.</dd></dl>
<h2>IMAGE OPTIONS (active only with -g, -n or -j)</h2>
<dl>
<dt> --min-image-width WIDTH</dt>
<dd> Minimum image width.</dd>
<dt> --max-image-width WIDTH</dt>
<dd> Maximum image width.</dd>
<dt> --min-image-height HEIGHT</dt>
<dd> Minimum image height.</dd>
<dt> --max-image-height HEIGHT</dt>
<dd> Maximum image height.</dd>
<dt> --output-dir OUTPUTDIR</dt>
<dd> Output directory to save images.</dd></dl>
<h2>BUGS</h2>
<p> <code>Please report any bugs using the bug reporting form on the</code> <code>Mulk</code> web site: <code><a rel="nofollow" href="http://sourceforge.net/projects/mulk">http://sourceforge.net/projects/mulk</a></code> </p>
<h2>SEE ALSO</h2>
<p> Additional information and the latest version is available at the web site: <code><a rel="nofollow" href="http://sourceforge.net/projects/mulk">http://sourceforge.net/projects/mulk</a></code> </p>
<h2>AUTHOR</h2>
<p> Emanuele Bovisio &lt;pocoyo [at] users.sourceforge.net&gt; wrote this manpage. </p>
<p> <code>Mulk</code> was written by Emanuele Bovisio. </p>
