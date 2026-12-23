---

title: "updmap-user(1)"
name: "updmap-user"
section: "1"
letter: "u"
url: "/docs/linux/man/1-updmap-user/"
description: "updmap – manage TeX font maps updmap-sys – manage TeX font maps, system-wide updmap-user - manage TeX font maps, per-user"
---

<p>updmap – manage TeX font maps <br/> updmap-sys - manage TeX font maps, system-wide <br/> updmap-user - manage TeX font maps, per-user</p> <h2>SYNOPSIS</h2>
<pre><code>updmap [-user|-sys] [OPTION] ...
    [COMMAND]
  
  updmap-user [OPTION] ... [COMMAND]
  
  updmap-sys [OPTION] ... [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>updmap version r77314 (2026-01-09 17:20:28 +0100)</p>
<p>Update the default font map files used by pdftex and dvipdfm(x) (pdftex.map), dvips (psfonts.map), and optionally pxdvi, as determined by all configuration files updmap.cfg (usually the ones returned by running &quot;kpsewhich <b>--all</b> updmap.cfg&quot;, but see below).</p>
<p>Among other things, these map files are used to determine which fonts should be used as bitmaps and which as outlines, and to determine which font files are included, typically subsetted, in the PDF or PostScript output.</p>
<p>These maps are for fonts installed within the TeX hierarchy, and are not related to any system font lookups. They are primarily used for Type 1 fonts, though a few OpenType and TrueType fonts are involved also.</p>
<p>updmap-sys (or updmap <b>-sys</b>) is intended to affect the system-wide configuration, while updmap-user (or updmap <b>-user</b>) affects personal configuration files only, overriding the system files.</p>
<p>As a consequence, once updmap-user has been run, even a single time, running updmap-sys no longer has any effect. updmap-sys issues a warning about this, since it is rarely desirable. See https://tug.org/texlive/scripts-sys-user.html for details.</p>
<p>By default, the TeX filename database (ls-R) is also updated; use <b>--nohash</b> to skip that step.</p>
<p>The updmap system is regrettably complicated, for both inherent and historical reasons. A general overview:</p>
<p>- updmap.cfg files are mainly about listing other files, namely the</p>
<div>font-specific .maps, in which each line gives information about a different TeX (.tfm) font.</div>
<p>- updmap reads the updmap.cfg files and then concatenates the</p>
<div>contents of those .map files into the main output files, generically named: psfonts.map for dvips, and pdftex.map for pdftex and dvipdfmx.</div>
<p>- The updmap.cfg files themselves are created and updated at package</p>
<div>installation time, by the system installer or the package manager or by hand, and not (by default) by updmap.</div> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cnffile</b> FILE</dt> 
<dd>read FILE for the updmap configuration (can be given multiple times, in which case all the files are used)</dd> 
<dt><b>--dvipdfmxoutputdir</b> DIR</dt> 
<dd>specify output directory (dvipdfm(x) syntax)</dd> 
<dt><b>--dvipsoutputdir</b> DIR</dt> 
<dd>specify output directory (dvips syntax)</dd> 
<dt><b>--pdftexoutputdir</b> DIR</dt> 
<dd>specify output directory (pdftex syntax)</dd> 
<dt><b>--pxdvioutputdir</b> DIR</dt> 
<dd>specify output directory (pxdvi syntax)</dd> 
<dt><b>--outputdir</b> DIR</dt> 
<dd>specify output directory (for all files)</dd> 
<dt><b>--[no-]copy</b></dt> 
<dd>create generic files as copies (default); with <b>-no-copy</b>, create symlinks</dd> 
<dt><b>--force</b></dt> 
<dd>recreate files even if config hasn't changed</dd> 
<dt><b>--nomkmap</b></dt> 
<dd>do not recreate map files</dd> 
<dt><b>--nohash</b></dt> 
<dd>do not run mktexlsr (a.k.a. texhash)</dd> 
<dt><b>--sys</b></dt> 
<dd>affect system-wide files (equivalent to updmap-sys)</dd> 
<dt><b>--user</b></dt> 
<dd>affect personal files (equivalent to updmap-user)</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>only show the configuration, no output</dd> 
<dt><b>--quiet</b>, <b>--silent</b></dt> 
<dd>reduce verbosity</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>show this message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show version information and exit</dd> 
<dt><b>--showoption</b> OPTION</dt> 
<dd>show the current setting of OPTION</dd> 
<dt><b>--showoptions</b> OPTION</dt> 
<dd>show possible settings for OPTION</dd> 
<dt><b>--setoption</b> OPTION VALUE</dt> 
<dd>set OPTION to value; option names below</dd> 
<dt><b>--setoption</b> OPTION=VALUE</dt> 
<dd>as above, just different syntax</dd> 
<dt><b>--enable</b> MAPTYPE MAPFILE</dt> 
<dd>add &quot;MAPTYPE MAPFILE&quot; to updmap.cfg, where MAPTYPE is Map, MixedMap, or KanjiMap</dd> 
<dt><b>--enable</b> Map=MAPFILE</dt> 
<dd>add &quot;Map MAPFILE&quot; to updmap.cfg</dd> 
<dt><b>--enable</b> MixedMap=MAPFILE</dt> 
<dd>add &quot;MixedMap MAPFILE&quot; to updmap.cfg</dd> 
<dt><b>--enable</b> KanjiMap=MAPFILE</dt> 
<dd>add &quot;KanjiMap MAPFILE&quot; to updmap.cfg</dd> 
<dt><b>--disable</b> MAPFILE</dt> 
<dd>disable MAPFILE, of whatever type</dd> 
<dt><b>--listmaps</b></dt> 
<dd>list all maps (details below)</dd> 
<dt><b>--listavailablemaps</b></dt> 
<dd>list available maps (details below)</dd> 
<dt><b>--syncwithtrees</b></dt> 
<dd>disable unavailable map files in updmap.cfg</dd>
</dl>
<p>The main output:</p>
<div>The main output of updmap is the files containing the individual font map lines which the drivers (dvips, pdftex, etc.) read to handle fonts. 
 
The map files for dvips (psfonts.map) and pdftex and dvipdfmx (pdftex.map) are written to TEXMFVAR/fonts/map/updmap/{dvips,pdftex}/. 
 
In addition, information about Kanji fonts is written to TEXMFVAR/fonts/map/updmap/dvipdfmx/kanjix.map, and optionally to TEXMFVAR/fonts/map/updmap/pxdvi/xdvi-ptex.map. These are for Kanji only and are not like other map files. dvipdfmx reads pdftex.map for the map entries for non-Kanji fonts. 
 
If no option is given, so the invocation is just &quot;updmap-user&quot; or &quot;updmap-sys&quot;, these output files are always recreated. 
 
Otherwise, if an option such as <b>--enable</b> or <b>--disable</b> is given, the output files are recreated if the list of enabled map files (from updmap.cfg) has changed. The <b>--force</b> option overrides this, always recreating the output files.</div>
<p>Explanation of the map types:</p>
<div>The normal type is Map. 
 
The only difference between Map and MixedMap is that MixedMap entries are not added to psfonts_pk.map. The purpose is to help users with devices that render Type 1 outline fonts worse than mode-tuned Type 3 bitmap fonts. So, MixedMap is used for fonts that are available as both Type 1 and Metafont. 
 
KanjiMap entries are added to psfonts_t1.map and kanjix.map.</div>
<p>Explanation of the OPTION names for <b>--showoptions</b>, <b>--showoption</b>, <b>--setoption</b>:</p>
<dl> 
<dt>dvipsPreferOutline</dt> 
<dd>true,false (default true)</dd>
<dd>Whether dvips uses bitmaps or outlines, when both are available.</dd></dl>
<dl> 
<dt>dvipsDownloadBase35</dt> 
<dd>true,false (default true)</dd>
<dd>Whether dvips includes the standard 35 PostScript fonts in its output.</dd></dl>
<dl> 
<dt>pdftexDownloadBase14</dt> 
<dd>true,false (default true)</dd>
<dd>Whether pdftex includes the standard 14 PDF fonts in its output.</dd></dl>
<dl> 
<dt>pxdviUse</dt> 
<dd>true,false (default false)</dd>
<dd>Whether maps for pxdvi (Japanese-patched xdvi) are under updmap's control.</dd></dl>
<dl> 
<dt>jaEmbed</dt> 
<dd>(any string)</dd> 
<dt>jaVariant</dt> 
<dd>(any string)</dd> 
<dt>scEmbed</dt> 
<dd>(any string)</dd> 
<dt>tcEmbed</dt> 
<dd>(any string)</dd> 
<dt>koEmbed</dt> 
<dd>(any string)</dd>
<dd>See below.</dd></dl>
<dl> 
<dt>LW35</dt> 
<dd>URWkb,URW,ADOBEkb,ADOBE (default URWkb)</dd>
<dd>Adapt the font and file names of the standard 35 PostScript fonts.</dd></dl>
<dl> 
<dt>URWkb</dt> 
<dd> <pre>URW fonts with &quot;berry&quot; filenames    (e.g. uhvbo8ac.pfb)</pre> </dd> 
<dt>URW</dt> 
<dd> <pre>URW fonts with &quot;vendor&quot; filenames   (e.g. n019064l.pfb)</pre> </dd> 
<dt>ADOBEkb</dt> 
<dd>Adobe fonts with &quot;berry&quot; filenames (e.g. phvbo8an.pfb)</dd> 
<dt>ADOBE</dt> 
<dd>Adobe fonts with &quot;vendor&quot; filenames (e.g. hvnbo___.pfb)</dd>
<dd>These options are only read and acted on by updmap; dvips, pdftex, etc., do not know anything about them. They work by changing the default map file which the programs read, so they can be overridden by specifying command-line options or configuration files to the programs, as explained at the beginning of updmap.cfg.</dd> 
 
<dd>The options jaEmbed and jaVariant (formerly kanjiEmbed and kanjiVariant) specify special replacements in the map lines. If a map contains the string @jaEmbed@, then this will be replaced by the value of that option; similarly for jaVariant. In this way, users of Japanese TeX can select different fonts to be included in the final output. The counterpart for Simplified Chinese, Traditional Chinese and Korean fonts are scEmbed, tcEmbed and koEmbed respectively.</dd></dl> <h2>ENVIRONMENT</h2>
<p>Explanation of trees and files normally used:</p>
<div>If <b>--cnffile</b> is specified on the command line (can be given multiple times), its value(s) is(are) used. Otherwise, updmap reads all the updmap.cfg files found by running `kpsewhich <b>-all</b> updmap.cfg', in the order returned by kpsewhich (which is the order of trees defined in texmf.cnf). 
 
In either case, if multiple updmap.cfg files are found, all the maps mentioned in all the updmap.cfg files are merged. 
 
Thus, if updmap.cfg files are present in all trees, and the default layout is used as shipped with TeX Live on Debian, the following files are read, in the given order. 
 
 <pre>For updmap-sys:
TEXMFSYSCONFIG <i>/etc/texmf/web2c/updmap.cfg</i>
TEXMFSYSVAR    <i>/var/lib/texmf/web2c/updmap.cfg</i>
TEXMFLOCAL     <i>/usr/local/share/texmf/web2c/updmap.cfg</i>
TEXMFDEBIAN    <i>/usr/share/texmf/web2c/updmap.cfg</i>
TEXMFDIST      <i>/usr/share/texlive/texmf/web2c/updmap.cfg</i></pre>  
 
 <pre>For updmap-user:
TEXMFCONFIG    $HOME/.texmf-config/web2c/updmap.cfg
TEXMFVAR       $HOME/.texmf-var/web2c/updmap.cfg
TEXMFHOME      <i>$HOME/texmf/web2c/updmap.cfg</i>
TEXMFSYSCONFIG <i>/etc/web2c/updmap.cfg</i>
TEXMFSYSVAR    <i>/var/lib/texmf/web2c/updmap.cfg</i>
TEXMFLOCAL     <i>/usr/local/share/texmf/web2c/updmap.cfg</i>
TEXMFDEBIAN    <i>/usr/share/texmf/web2c/updmap.cfg</i>
TEXMFDIST      <i>/usr/share/texlive/texmf/web2c/updmap.cfg</i></pre>  
 
 <pre></pre>  
 
According to the actions, updmap might write to one of the given files or create a new updmap.cfg, described further below.</div>
<p>Where and which updmap.cfg changes are saved:</p>
<div>When no options are given, the updmap.cfg file(s) are only read, not written. It's when an option <b>--setoption</b>, <b>--enable</b> or <b>--disable</b> is specified that an updmap.cfg needs to be updated. In this case: 
 
1) If config files are given on the command line, then the first one given is used to save any such changes. 
 
2) If the config files are taken from kpsewhich output, then the algorithm is more complex: 
 
2a) If <i>$TEXMFCONFIG/web2c/updmap.cfg</i> or <i>$TEXMFHOME/web2c/updmap.cfg</i> appears in the list of used files, then the one listed first by kpsewhich <b>--all</b> (equivalently, the one returned by kpsewhich updmap.cfg), is used. 
 
2b) If neither of the above two are present and changes are made, a new config file is created in <i>$TEXMFCONFIG/web2c/updmap.cfg</i>. 
 
In general, the idea is that if the user cannot write to a given config file, a higher-level one can be used. That way, the distribution's settings can be overridden system-wide using TEXMFLOCAL, and system settings can be overridden again in a particular user's TEXMFHOME or TEXMFCONFIG.</div>
<p>Resolving multiple definitions of a font:</p>
<div>If a font is defined in more than one map file, then the definition coming from the first-listed updmap.cfg is used. If a font is defined multiple times within the same map file, one is chosen arbitrarily. In both cases a warning is issued.</div>
<p>Disabling maps:</p>
<div>updmap.cfg files with higher priority (listed earlier) can disable maps mentioned in lower priority (listed later) updmap.cfg files by writing, e.g., 
 
#! Map mapname.map 
 
or 
 
#! MixedMap mapname.map</div>
<dl> 
<dt>in the higher-priority updmap.cfg file.</dt> 
<dd>(The #! must be at the</dd>
<dd>beginning of the line, with at least one space or tab afterward, and whitespace between each word on the list.)</dd> 
 
<dd>As an example, suppose you have a copy of MathTime Pro fonts and want to disable the Belleek version of the fonts; that is, disable the map belleek.map. You can create the file <i>$TEXMFCONFIG/web2c/updmap.cfg</i> with the content</dd> 
 
<dd>#! Map belleek.map Map mt-plus.map Map mt-yy.map</dd> 
 
<dd>and call updmap.</dd></dl>
<p>Listing of maps:</p>
<div>The two options <b>--listmaps</b> and <b>--listavailablemaps</b> list all maps defined in any of the updmap.cfg files (for <b>--listmaps</b>), and only those actually found on the system (for <b>--listavailablemaps</b>). The output format is one line per font map, with the following fields separated by tabs: map, type (Map, MixedMap, KanjiMap), status (enabled, disabled), origin (the updmap.cfg file where it is mentioned, or 'builtin' for the three basic maps). 
 
In the case of <b>--listmaps</b> there can be one additional fields (again separated by tab) containing '(not available)' for those map files that cannot be found.</div>
<p>updmap-user vs. updmap-sys:</p>
<div>When updmap-sys is run, TEXMFSYSCONFIG and TEXMFSYSVAR are used instead of TEXMFCONFIG and TEXMFVAR, respectively. This is the primary difference between updmap-sys and updmap-user. 
 
Other locations may be used if you give them on the command line, or these trees don't exist, or you are not using the original TeX Live.</div>
<p>To see the precise locations of the various files that will be read and written, give the <b>-n</b> option (or read the source).</p> <h2>EXAMPLES</h2>
<p>The log file is written to TEXMFVAR/web2c/updmap.log.</p>
<p>For step-by-step instructions on making new fonts known to TeX, read https://tug.org/fonts/fontinstall.html. For even more terse instructions, read the beginning of the main updmap.cfg file.</p>
<p>Executable location: ../../../../texk/texlive/../../../../Master/texmf-dist/scripts/texlive/updmap.pl</p> <h2>FILES</h2>
<p>Configuration and input files:</p>
<dl> 
<dt><i>updmap.cfg</i></dt> 
<dd>Main configuration file. In <i>texmf-dist/web2c</i> by default, but may be located elsewhere depending on your distribution. Each texmf tree read should have its own <i>updmap.cfg</i>.</dd> 
<dt><i>dvips35.map</i></dt> 
<dd>Map file for standard 35 PostScript fonts for use with <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1).</dd> 
<dt><i>pdftex35.map</i></dt> 
<dd>Map file for standard 35 PostScript fonts for use with <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1).</dd> 
<dt><i>ps2pk35.map</i></dt> 
<dd>Map file for standard 35 PostScript fonts for use with <b><a href="/docs/linux/man/1-ps2pk/">ps2pk</a></b>(1).</dd>
</dl>
<p>Output files:</p>
<dl> 
<dt><i>psfonts.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). Same as <i>psfonts_t1.map</i> if option <b>dvipsPreferOutline</b> active, else as <i>psfonts_pk.map</i>.</dd> 
<dt><i>psfonts_pk.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). Without information from MixedMap files. (Setting of <b>dvipsPreferOutline</b> ignored.)</dd> 
<dt><i>psfonts_t1.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). With information from MixedMap files. (Setting of <b>dvipsPreferOutline</b> ignored.)</dd> 
<dt><i>download35.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). Always downloads the standard 35 fonts. (Setting of <b>dvipsDownloadBase35</b> ignored.)</dd> 
<dt><i>builtin35.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). Never downloads the standard 35 fonts. (Setting of <b>dvipsDownloadBase35</b> ignored.)</dd> 
<dt><i>pdftex.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1). Same as <i>pdftex_dl14.map</i> if option <b>pdftexDownloadBase14</b> active, else as <i>pdftex_ndl14.map</i>.</dd> 
<dt><i>pdftex_dl14.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1). Always downloads the standard 14 fonts.</dd> 
<dt><i>pdftex_ndl14.map</i></dt> 
<dd>For <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1). Never downloads the standard 14 fonts.</dd> 
<dt><i>ps2pk.map</i></dt> 
<dd>Similar to <i>psfonts.map</i> file, but forces all fonts to be downloaded, so this map file can be used with <b><a href="/docs/linux/man/1-xdvi/">xdvi</a></b>(1) and <b><a href="/docs/linux/man/1-ps2pk/">ps2pk</a></b>(1).</dd>
</dl>
<p>Configuration files for <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1):</p>
<dl> 
<dt><i>config.builtin35</i></dt> 
<dd>Loads <i>builtin35.map</i> instead of <i>psfonts.map</i>.</dd> 
<dt><i>config.download35</i></dt> 
<dd>Loads <i>download35.map</i> instead of <i>psfonts.map</i>.</dd> 
<dt><i>config.outline</i></dt> 
<dd>Loads <i>psfonts_t1.map</i> instead of <i>psfonts.map</i>.</dd> 
<dt><i>config.pdf</i></dt> 
<dd>Loads <i>psfonts_t1.map</i> instead of <i>psfonts.map</i> and has additional settings for PDF generation.</dd> 
<dt><i>config.pk</i></dt> 
<dd>Loads <i>psfonts_pk.map</i> instead of <i>psfonts.map</i>.</dd> 
<dt><i>config.www</i></dt> 
<dd>Loads <i>psfonts_t1.map</i> instead of <i>psfonts.map</i>. (For compatibility with old versions.)</dd> 
<dt><i>config.gstopk</i></dt> 
<dd>Loads <i>psfonts_t1.map</i> instead of <i>psfonts.map</i>.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to: tex-live@tug.org <br/> TeX Live home page: &lt;https://tug.org/texlive/&gt;</p>
