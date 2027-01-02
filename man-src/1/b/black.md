---
title: "black(1)"
name: "black"
section: "1"
letter: "b"
url: "/docs/linux/man/1-black/"
description: "black – uncompromising Python code formatter"
---

<p>black - uncompromising Python code formatter</p> <h2>Summary</h2>
<p><b>black</b> is the uncompromising Python code formatter. By using it, you agree to cede control over minutiae of hand-formatting. In return, Black gives you speed, determinism, and freedom from pycodestyle nagging about formatting. You will save time and mental energy for more important matters.</p> <h2>Usage</h2>
<p>black [OPTIONS] [SRC]...</p> <h2>Common Options</h2> <dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-c<b>,</b><b></b></b><i><b>--code</b></i><b><b> TEXT</b></b></dt> 
<dd>Format the code passed in as a string.</dd> 
<dt><b>-l<b>,</b><b></b></b><i><b>--line-length</b></i><b><b> INTEGER</b></b></dt> 
<dd>How many characters per line to allow. [default: 88]</dd>
</dl>

<dl> 
<dt><b>-t, --target-version [py27|py33|py34|py35|py36|py37|py38|py39]</b></dt> 
<dd>Python versions that should be supported by Black's output. [default: per-file auto- detection]</dd>
</dl>

<dl> 
<dt><b>--pyi</b></dt> 
<dd>Format all input files like typing stubs regardless of file extension (useful when piping source on standard input).</dd> 
<dt><b>-S<b>,</b><b> --skip-string-normalization</b></b></dt> 
<dd>Don't normalize string quotes or prefixes.</dd> 
<dt><b>-C<b>,</b><b> --skip-magic-trailing-comma</b></b></dt> 
<dd>Don't use trailing commas as a reason to split lines.</dd> 
<dt><b>--check</b></dt> 
<dd>Don't write the files back, just return the status. Return code 0 means nothing would change. Return code 1 means some files would be reformatted. Return code 123 means there was an internal error.</dd> 
<dt><b>--diff</b></dt> 
<dd>Don't write the files back, just output a diff for each file on stdout.</dd>
</dl>

<dl> 
<dt><b>--color / --no-color Show colored diff. Only applies when</b></dt> 
<dd><i>--diff</i> is given.</dd> 
<dt><b>--fast / --safe If --fast given, skip temporary sanity</b></dt> 
<dd>checks. [default: --safe]</dd>
</dl>

<dl> 
<dt><b>--include</b><i> TEXT</i></dt> 
<dd>A regular expression that matches files and directories that should be included on recursive searches. An empty value means all files are included regardless of the name. Use forward slashes for directories on all platforms (Windows, too). Exclusions are calculated first, inclusions later. [default: .pyi?$]</dd> 
<dt><b>--exclude</b><i> TEXT</i></dt> 
<dd>A regular expression that matches files and directories that should be excluded on recursive searches. An empty value means no paths are excluded. Use forward slashes for directories on all platforms (Windows, too). Exclusions are calculated first, inclusions later. [default: /(.git|.hg|.mypy_cache| .tox|.venv|_build|buck-out|build|dist)/]</dd> 
<dt><b>--extend-exclude</b><i> TEXT</i></dt> 
<dd>Like --exclude, but adds additional files and directories on top of the excluded ones. (Useful if you simply want to add to the default)</dd> 
<dt><b>--force-exclude</b><i> TEXT</i></dt> 
<dd>Like --exclude, but files and directories matching this regex will be excluded even when they are passed explicitly as arguments.</dd> 
<dt><b>--stdin-filename</b><i> TEXT</i></dt> 
<dd>The name of the file when passing it through stdin. Useful to make sure Black will respect --force-exclude option on some editors that rely on using stdin.</dd> 
<dt><b>-q<i>,</i><b> --quiet</b></b></dt> 
<dd>Don't emit non-error messages to stderr. Errors are still emitted, silence those with 2&gt;/dev/null.</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Also emit messages to stderr about files that were not changed or were ignored due to --exclude=.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>--config</b><i> FILE</i></dt> 
<dd>Read configuration from PATH.</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show this message and exit.</dd>
</dl>
<h2>Copyright</h2>
<p>2018 Łukasz Langa</p>
