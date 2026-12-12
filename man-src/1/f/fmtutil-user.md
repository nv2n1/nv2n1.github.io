---

title: "fmtutil-user(1)"
name: "fmtutil-user"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fmtutil-user/"
description: "fmtutil – manage TeX formats and Metafont bases, per-user fmtutil-sys – manage TeX formats and Metafont bases, system-wide mktexfmt – create a TeX format or Metafont base"
---

<p> fmtutil &#8211; manage TeX formats and Metafont bases, per-user<br/>
 fmtutil-sys &#8211; manage TeX formats and Metafont bases, system-wide<br/>
 mktexfmt &#8211; create a TeX format or Metafont base </p>
<h2>SYNOPSIS</h2>
<p> <code>fmtutil</code> [<i>-user|-sys</i>] [<i>OPTION</i>] &#8230; [<i>COMMAND</i>]<br/>
 <code>fmtutil-sys</code> [<i>OPTION</i>] &#8230; [<i>COMMAND</i>]<br/>
 <code>fmtutil-user</code> [<i>OPTION</i>] &#8230; [<i>COMMAND</i>]<br/>
 <code>mktexfmt</code> <i>FORMAT.fmt|BASE.base|FMTNAME</i></p>
<h2>DESCRIPTION</h2>
<p> fmtutil version r59143 (2021-05-09 04:23:44 +0200) </p>
<p> Rebuild and manage TeX fmts and Metafont bases, collectively called &quot;formats&quot; here. (MetaPost no longer uses the past-equivalent &quot;mems&quot;.) </p>
<p> If not operating in mktexfmt mode, exactly one command must be given, filename suffixes should generally not be specified, no non-option arguments are allowed, and multiple formats can be generated. </p>
<p> If the command name ends in mktexfmt, only one format can be created. The only options supported are <code>--help</code> and <code>--version</code>, and the command line must be either a format name, with extension, or a plain name that is passed as the argument to <code>--byfmt</code> (see below). The full name of the generated file (if any) is written to stdout, and nothing else. The system directories are used if they are writable, else the user directories. </p>
<p> By default, the return status is zero if all formats requested are successfully built, else nonzero.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--sys</code></dt>
<dd> use TEXMFSYS{VAR,CONFIG}</dd>
<dt><code>--user</code></dt>
<dd> use TEXMF{VAR,CONFIG}</dd>
<dt><code>--cnffile</code> FILE</dt>
<dd> read FILE instead of fmtutil.cnf (can be given multiple times, in which case all the files are used)</dd>
<dt><code>--dry-run</code>, <code>-n</code></dt>
<dd> don&#8217;t actually build formts</dd>
<dt><code>--fmtdir</code> DIR</dt>
<dd> write formats under DIR instead of TEXMF[SYS]VAR</dd>
<dt><code>--no-engine-subdir</code></dt>
<dd> don&#8217;t use engine-specific subdir of the fmtdir</dd>
<dt><code>--no-error-if-no-format</code></dt>
<dd> exit successfully if no format is selected</dd>
<dt><code>--no-error-if-no-engine</code>=<i>ENGINE1</i>,ENGINE2,&#8230;</dt>
<dd> exit successfully even if a required ENGINE</dd>
<dd> is missing, if it is included in the list.</dd>
<dt><code>--no-strict</code></dt>
<dd> exit successfully even if a format fails to build</dd>
<dt><code>--nohash</code></dt>
<dd> don&#8217;t update ls-R files</dd>
<dt><code>--recorder</code></dt>
<dd> pass the <code>-recorder</code> option and save .fls files</dd>
<dt><code>--refresh</code></dt>
<dd> recreate only existing format files</dd>
<dt><code>--status-file</code> FILE</dt>
<dd> append status information about built formats to FILE</dd>
<dt><code>--quiet</code></dt>
<dd> be silent</dd>
<dt><code>--catcfg</code></dt>
<dd> (does nothing, exists for compatibility)</dd>
<dt><code>--dolinks</code></dt>
<dd> (does nothing, exists for compatibility)</dd>
<dt><code>--force</code></dt>
<dd> (does nothing, exists for compatibility)</dd>
<dt><code>--test</code></dt>
<dd> (does nothing, exists for compatibility)</dd></dl>
<h3>Commands:</h3>
<dl>
<dt><code>--all</code></dt>
<dd> recreate all format files</dd>
<dt><code>--missing</code></dt>
<dd> create all missing format files</dd>
<dt><code>--byengine</code> ENGINE</dt>
<dd> (re)create formats built with ENGINE</dd>
<dt><code>--byfmt</code> FORMAT</dt>
<dd> (re)create format FORMAT</dd>
<dt><code>--byhyphen</code> HYPHENFILE</dt>
<dd> (re)create formats that depend on HYPHENFILE</dd>
<dt><code>--enablefmt</code></dt>
<dd> FORMAT[/ENGINE] enable FORMAT, as built with ENGINE</dd>
<dt><code>--disablefmt</code> FORMAT[/ENGINE]</dt>
<dd> disable FORMAT, as built with ENGINE If multiple formats have the same name and</dd>
<dd> different engines, <i>/ENGINE</i> specifier is required.</dd>
<dt><code>--listcfg</code></dt>
<dd> list (enabled and disabled) configurations, filtered to available formats</dd>
<dt><code>--showhyphen</code> FORMAT</dt>
<dd> print name of hyphen file for FORMAT</dd>
<dt><code>--version</code></dt>
<dd> show version information and exit</dd>
<dt><code>--help</code></dt>
<dd> show this message and exit</dd></dl>
<h2>ENVIRONMENT</h2>
<p> Explanation of trees and files normally used:</p>
<dl>
<dd> If <code>--cnffile</code> is specified on the command line (possibly multiple times), its value(s) are used. Otherwise, fmtutil reads all the fmtutil.cnf files found by running &quot;kpsewhich <code>-all</code> fmtutil.cnf&quot;, in the order returned by kpsewhich. Files specified via <code>--cnffile</code> are first tried to be loaded directly, and if not found and the file names don&#8217;t contain directory parts, are searched via kpsewhich.</dd>
<dd> In any case, if multiple fmtutil.cnf files are found, all the format definitions found in all the fmtutil.cnf files are merged.</dd>
<dd> Thus, if fmtutil.cnf files are present in all trees, and the default layout is used as shipped with TeX Live, the following files are read, in the given order. </dd>
<pre>
<dd>For fmtutil-sys:
TEXMFSYSCONFIG <i>$TEXLIVE/YYYY/texmf-config/web2c/fmtutil.cnf</i>
TEXMFSYSVAR    <i>$TEXLIVE/YYYY/texmf-var/web2c/fmtutil.cnf</i>
TEXMFLOCAL     <i>$TEXLIVE/texmf-local/web2c/fmtutil.cnf</i>
TEXMFDIST      <i>$TEXLIVE/YYYY/texmf-dist/web2c/fmtutil.cnf</i>
</dd><dd>For fmtutil-user:
TEXMFCONFIG    $HOME/.texliveYYYY/texmf-config/web2c/fmtutil.cnf
TEXMFVAR       $HOME/.texliveYYYY/texmf-var/web2c/fmtutil.cnf
TEXMFHOME      <i>$HOME/texmf/web2c/fmtutil.cnf</i>
TEXMFSYSCONFIG <i>$TEXLIVE/YYYY/texmf-config/web2c/fmtutil.cnf</i>
TEXMFSYSVAR    <i>$TEXLIVE/YYYY/texmf-var/web2c/fmtutil.cnf</i>
TEXMFLOCAL     <i>$TEXLIVE/texmf-local/web2c/fmtutil.cnf</i>
TEXMFDIST      <i>$TEXLIVE/YYYY/texmf-dist/web2c/fmtutil.cnf</i>
</dd><dd>(where YYYY is the TeX Live release version).
</pre>
</dd><dd> According to the actions, fmtutil might update one of the existing cnf files or create a new fmtutil.cnf, as described below.</dd></dl>
<p> Where format files are written:</p>
<dl>
<dd> By default, format files are (re)written in <i>$TEXMFSYSVAR/ENGINE</i> by fmtutil-sys, and <i>$TEXMFVAR/ENGINE</i> by fmtutil-user, where <i>/ENGINE</i> is a subdirectory named for the engine used, such as &quot;pdftex&quot;.</dd>
<dd> For mktexfmt, TEXMFSYSVAR is used if it is writable, else TEXMFVAR.</dd>
<dd> If the <code>--fmtdir</code>=<i>DIR</i> option is specified, DIR is used instead of TEXMF[SYS]VAR, but the <i>/ENGINE</i> subdir is still used by default.</dd>
<dd> In all cases, if the <code>--no-engine-subdir</code> option is specified, the <i>/ENGINE</i> subdir is omitted.</dd></dl>
<p> Where configuration changes are saved:</p>
<dl>
<dd> If config files are given on the command line, then the first one given will be used to save any changes from <code>--enable</code> or <code>--disable</code>.</dd>
<dd> If the config files are taken from kpsewhich output, then the algorithm is more complicated:</dd>
<dd> 1) If <i>$TEXMFCONFIG/web2c/fmtutil.cnf</i> or <i>$TEXMFHOME/web2c/fmtutil.cnf</i> appears in the list of used files, then the one listed first by kpsewhich <code>--all</code> (equivalently, the one returned by &quot;kpsewhich fmtutil.cnf&quot;), is used.</dd>
<dd> 2) If neither of the above two are present and changes are made, a new config file is created in <i>$TEXMFCONFIG/web2c/fmtutil.cnf</i>.</dd>
<dd> In general, the idea is that if a given config file is not writable, a higher-level one can be used. That way, the distribution&#8217;s settings can be overridden system-wide using TEXMFLOCAL, and system settings can be overridden again in a particular user&#8217;s TEXMFHOME or TEXMFCONF.</dd></dl>
<p> Resolving multiple definitions of a format:</p>
<dl>
<dd> If a format is defined in more than one config file, then the definition coming from the first-listed fmtutil.cnf is used.</dd></dl>
<p> Disabling formats:</p>
<dl>
<dd> fmtutil.cnf files with higher priority (listed earlier) can disable formats in lower priority (listed later) fmtutil.cnf files by writing a line like this in the higher-priority fmtutil.cnf file:</dd>
<dd> #! &lt;fmtname&gt; &lt;enginename&gt; &lt;hyphen&gt; &lt;args&gt;</dd>
<dd> The #! must be at the beginning of the line, with at least one space or tab afterward, and there must be whitespace between each word on the list.</dd>
<dd> For example, you can disable the luajitlatex format by creating the file <i>$TEXMFCONFIG/web2c/fmtutil.cnf</i> with the line</dd>
<dd> #! luajitlatex luajittex language.dat,language.dat.lua lualatex.ini</dd>
<dd> (As it happens, the luajittex-related formats are precisely why the <code>--no-error-if-no-engine</code> option exists, since luajittex cannot be compiled on all platforms. So this is not needed.)</dd></dl>
<p> fmtutil-user (fmtutil <code>-user</code>) vs. fmtutil-sys (fmtutil <code>-sys</code>):</p>
<dl>
<dd> When fmtutil-sys is run or the command line option <code>-sys</code> is used, TEXMFSYSCONFIG and TEXMFSYSVAR are used instead of TEXMFCONFIG and TEXMFVAR, respectively. This is the primary difference between fmtutil-sys and fmtutil-user.</dd>
<dd> See <a rel="nofollow" href="https://tug.org/texlive/scripts-sys-user.html">https://tug.org/texlive/scripts-sys-user.html</a> for details.</dd>
<dd> Other locations may be used if you give them on the command line, or these trees don&#8217;t exist, or you are not using the original TeX Live.</dd></dl>
<p> Supporting development binaries:</p>
<dl>
<dd> If an engine name ends with &quot;-dev&quot;, formats are created in the respective directory with the <code>-dev</code> stripped. This allows for easily running development binaries in parallel with the released binaries.</dd></dl>
<h2>REPORTING BUGS</h2>
<p> Report bugs to: tex-live [at] tug.org<br/>
 TeX Live home page: &lt;<a rel="nofollow" href="https://tug.org/texlive/">https://tug.org/texlive/</a>&gt; </p>
