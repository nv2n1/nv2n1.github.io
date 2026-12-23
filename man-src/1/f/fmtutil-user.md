---

title: "fmtutil-user(1)"
name: "fmtutil-user"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fmtutil-user/"
description: "fmtutil – manage TeX formats and Metafont bases, per-user fmtutil-sys – manage TeX formats and Metafont bases, system-wide mktexfmt - create a TeX format or Metafont base"
---

<p>fmtutil – manage TeX formats and Metafont bases, per-user <br/> fmtutil-sys - manage TeX formats and Metafont bases, system-wide <br/> mktexfmt - create a TeX format or Metafont base</p> <h2>SYNOPSIS</h2>
<pre><code>fmtutil [-user|-sys] [OPTION] ...
    [COMMAND]
  
  fmtutil-sys [OPTION] ... [COMMAND]
  
  fmtutil-user [OPTION] ... [COMMAND]
  
  mktexfmt FORMAT.fmt|BASE.base|FMTNAME</code></pre><h2>DESCRIPTION</h2>
<p>fmtutil version r77314 (2026-01-09 17:20:28 +0100)</p>
<p>Rebuild and manage TeX fmts and Metafont bases, collectively called &quot;formats&quot; here. (MetaPost no longer uses the past-equivalent &quot;mems&quot;.)</p>
<p>If not operating in mktexfmt mode, exactly one command must be given, filename suffixes should generally not be specified, no non-option arguments are allowed, and multiple formats can be generated.</p>
<p>If the command name ends in mktexfmt, only one format can be created. The only options supported are <b>--help</b> and <b>--version</b>, and the command line must be either a format name, with extension, or a plain name that is passed as the argument to <b>--byfmt</b> (see below). The full name of the generated file (if any) is written to stdout, and nothing else. The system directories are used if they are writable, else the user directories.</p>
<p>By default, the return status is zero if all formats requested are successfully built, else nonzero.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--sys</b></dt> 
<dd>use TEXMFSYS{VAR,CONFIG}</dd> 
<dt><b>--user</b></dt> 
<dd>use TEXMF{VAR,CONFIG}</dd> 
<dt><b>--cnffile</b> FILE</dt> 
<dd>read FILE instead of fmtutil.cnf (can be given multiple times, in which case all the files are used)</dd> 
<dt><b>--dry-run</b>, <b>-n</b></dt> 
<dd>don't actually build formts</dd> 
<dt><b>--fmtdir</b> DIR</dt> 
<dd>write formats under DIR instead of TEXMF[SYS]VAR</dd> 
<dt><b>--no-engine-subdir</b></dt> 
<dd>don't use engine-specific subdir of the fmtdir</dd> 
<dt><b>--no-error-if-no-format</b></dt> 
<dd>exit successfully if no format is selected</dd> 
<dt><b>--no-error-if-no-engine</b>=<i>ENGINE1</i>,ENGINE2,...</dt> 
<dd>exit successfully even if a required ENGINE</dd>
<dd>is missing, if it is included in the list.</dd></dl>
<dl> 
<dt><b>--no-strict</b></dt> 
<dd>exit successfully even if a format fails to build</dd> 
<dt><b>--nohash</b></dt> 
<dd>don't update ls-R files</dd> 
<dt><b>--recorder</b></dt> 
<dd>pass the <b>-recorder</b> option and save .fls files</dd> 
<dt><b>--refresh</b></dt> 
<dd>recreate only existing format files</dd> 
<dt><b>--status-file</b> FILE</dt> 
<dd>append status information about built formats to FILE</dd> 
<dt><b>--quiet</b></dt> 
<dd>be silent</dd> 
<dt><b>--catcfg</b></dt> 
<dd>(does nothing, exists for compatibility)</dd> 
<dt><b>--dolinks</b></dt> 
<dd>(does nothing, exists for compatibility)</dd> 
<dt><b>--force</b></dt> 
<dd>(does nothing, exists for compatibility)</dd> 
<dt><b>--test</b></dt> 
<dd>(does nothing, exists for compatibility)</dd>
</dl> <h3>Commands (exactly one must be specified):</h3>
<dl> 
<dt><b>--all</b></dt> 
<dd>recreate all format files</dd> 
<dt><b>--missing</b></dt> 
<dd>create all missing format files</dd> 
<dt><b>--byengine</b> ENGINE</dt> 
<dd>(re)create formats built with ENGINE</dd> 
<dt><b>--byfmt</b> FORMAT</dt> 
<dd>(re)create format FORMAT</dd> 
<dt><b>--byhyphen</b> HYPHENFILE</dt> 
<dd>(re)create formats that depend on HYPHENFILE</dd> 
<dt><b>--enablefmt</b></dt> 
<dd>FORMAT[/ENGINE] enable FORMAT, as built with ENGINE</dd> 
<dt><b>--disablefmt</b> FORMAT[/ENGINE]</dt> 
<dd>disable FORMAT, as built with ENGINE. If multiple formats have the same name and</dd>
<dd>different engines, <i>/ENGINE</i> specifier is required.</dd></dl>
<dl> 
<dt><b>--listcfg</b></dt> 
<dd>list (enabled and disabled) configurations, filtered to available formats</dd> 
<dt><b>--showhyphen</b> FORMAT</dt> 
<dd>print name of hyphen file for FORMAT</dd> 
<dt><b>--version</b></dt> 
<dd>show version information and exit</dd> 
<dt><b>--help</b></dt> 
<dd>show this message and exit</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Explanation of trees and files normally used:</p>
<div>If <b>--cnffile</b> is specified on the command line (possibly multiple times), its value(s) are used. Otherwise, fmtutil reads all the fmtutil.cnf files found by running &quot;kpsewhich <b>-all</b> fmtutil.cnf&quot;, in the order returned by kpsewhich. Files specified via <b>--cnffile</b> are first tried to be loaded directly, and if not found and the file names don't contain directory parts, are searched via kpsewhich. 
 
In any case, if multiple fmtutil.cnf files are found, all the format definitions found in all the fmtutil.cnf files are merged. 
 
Thus, if fmtutil.cnf files are present in all trees, and the default layout is used as shipped with TeX Live, the following files are read, in the given order. 
 
 <pre>For fmtutil-sys:
TEXMFSYSCONFIG <i>$TEXLIVE/YYYY/texmf-config/web2c/fmtutil.cnf</i>
TEXMFSYSVAR    <i>$TEXLIVE/YYYY/texmf-var/web2c/fmtutil.cnf</i>
TEXMFLOCAL     <i>$TEXLIVE/texmf-local/web2c/fmtutil.cnf</i>
TEXMFDIST      <i>$TEXLIVE/YYYY/texmf-dist/web2c/fmtutil.cnf</i></pre>  
 
 <pre>For fmtutil-user:
TEXMFCONFIG    $HOME/.texliveYYYY/texmf-config/web2c/fmtutil.cnf
TEXMFVAR       $HOME/.texliveYYYY/texmf-var/web2c/fmtutil.cnf
TEXMFHOME      <i>$HOME/texmf/web2c/fmtutil.cnf</i>
TEXMFSYSCONFIG <i>$TEXLIVE/YYYY/texmf-config/web2c/fmtutil.cnf</i>
TEXMFSYSVAR    <i>$TEXLIVE/YYYY/texmf-var/web2c/fmtutil.cnf</i>
TEXMFLOCAL     <i>$TEXLIVE/texmf-local/web2c/fmtutil.cnf</i>
TEXMFDIST      <i>$TEXLIVE/YYYY/texmf-dist/web2c/fmtutil.cnf</i></pre>  
 
 <pre>(where YYYY is the TeX Live release version).</pre>  
 
According to the actions, fmtutil might update one of the existing cnf files or create a new fmtutil.cnf, as described below.</div>
<p>Where format files are written:</p>
<div>By default, format files are (re)written in <i>$TEXMFSYSVAR/ENGINE</i> by fmtutil-sys, and <i>$TEXMFVAR/ENGINE</i> by fmtutil-user, where <i>/ENGINE</i> is a subdirectory named for the engine used, such as &quot;pdftex&quot;. 
 
For mktexfmt, TEXMFSYSVAR is used if it is writable, else TEXMFVAR. 
 
If the <b>--fmtdir</b>=<i>DIR</i> option is specified, DIR is used instead of TEXMF[SYS]VAR, but the <i>/ENGINE</i> subdir is still used by default. 
 
In all cases, if the <b>--no-engine-subdir</b> option is specified, the <i>/ENGINE</i> subdir is omitted.</div>
<p>Where configuration changes are saved:</p>
<div>If config files are given on the command line, then the first one given will be used to save any changes from <b>--enable</b> or <b>--disable</b>. 
 
If the config files are taken from kpsewhich output, then the algorithm is more complicated: 
 
1) If <i>$TEXMFCONFIG/web2c/fmtutil.cnf</i> or <i>$TEXMFHOME/web2c/fmtutil.cnf</i> appears in the list of used files, then the one listed first by kpsewhich <b>--all</b> (equivalently, the one returned by &quot;kpsewhich fmtutil.cnf&quot;), is used. 
 
2) If neither of the above two are present and changes are made, a new config file is created in <i>$TEXMFCONFIG/web2c/fmtutil.cnf</i>. 
 
In general, the idea is that if a given config file is not writable, a higher-level one can be used. That way, the distribution's settings can be overridden system-wide using TEXMFLOCAL, and system settings can be overridden again in a particular user's TEXMFHOME or TEXMFCONF.</div>
<p>Resolving multiple definitions of a format:</p>
<div>If a format is defined in more than one config file, then the definition coming from the first-listed fmtutil.cnf is used.</div>
<p>Disabling formats:</p>
<div>fmtutil.cnf files with higher priority (listed earlier) can disable formats in lower priority (listed later) fmtutil.cnf files by writing a line like this in the higher-priority fmtutil.cnf file: 
 
#! &lt;fmtname&gt; &lt;enginename&gt; &lt;hyphen&gt; &lt;args&gt; 
 
The #! must be at the beginning of the line, with at least one space or tab afterward, and there must be whitespace between each word on the list. 
 
For example, you can disable the luajitlatex format by creating the file <i>$TEXMFCONFIG/web2c/fmtutil.cnf</i> with the line 
 
#! luajitlatex luajittex language.dat,language.dat.lua lualatex.ini 
 
(As it happens, the luajittex-related formats are precisely why the <b>--no-error-if-no-engine</b> option exists, since luajittex cannot be compiled on all platforms. So this is not needed.)</div>
<p>fmtutil-user (fmtutil <b>-user</b>) vs. fmtutil-sys (fmtutil <b>-sys</b>):</p>
<div>When fmtutil-sys is run or the command line option <b>-sys</b> is used, TEXMFSYSCONFIG and TEXMFSYSVAR are used instead of TEXMFCONFIG and TEXMFVAR, respectively. This is the primary difference between fmtutil-sys and fmtutil-user. 
 
See https://tug.org/texlive/scripts-sys-user.html for details. 
 
Other locations may be used if you give them on the command line, or these trees don't exist, or you are not using the original TeX Live.</div>
<p>Supporting development binaries:</p>
<div>If an engine name ends with &quot;-dev&quot;, formats are created in the respective directory with the <b>-dev</b> stripped. This allows for easily running development binaries in parallel with the released binaries.</div> <h2>ENVIRONMENT</h2>
<div>This script runs TeX and Metafont to generate the fmt/base file, and thus all normal environment variables and search path rules for TeX/MF apply.</div>
<p>Executable location: ../../../../texk/texlive/../../../../Master/texmf-dist/scripts/texlive/fmtutil.pl</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: tex-live@tug.org <br/> TeX Live home page: &lt;https://tug.org/texlive/&gt;</p>
