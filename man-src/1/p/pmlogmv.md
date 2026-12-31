---

title: "pmlogmv(1)"
name: "pmlogmv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogmv/"
description: "pmlogmv, pmlogcp, pmlogls – move (rename), copy or list Performance Co-Pilot archive files"
---

<p><b>pmlogmv</b>, <b>pmlogcp</b>, <b>pmlogls</b> - move (rename), copy or list Performance Co-Pilot archive files</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogmv [-cfNV?] [-D debug] srcname dstname
pmlogcp [-cfNV?] [-D debug] srcname dstname
pmlogls [-V?] [-D debug] srcname</code></pre><h2>DESCRIPTION</h2>
<p>A Performance Co-Pilot (PCP) archive consists of multiple files as created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). <b>pmlogmv</b> allows all the files of a single PCP archive to be moved or renamed as a group in a single operation. Similarly <b>pmlogcp</b> copies all the files of single PCP archive in a single operation.</p>
<p><b>pmlogls</b> is a convenience application that lists the names of all the files in a single PCP archive and then exits.</p>
<p>The <i>srcname</i> argument identifies the target archive, and may be either the basename that is common to all files in that archive or one of the archive's files.</p>
<p>For <b>pmlogmv</b> or <b>pmlogcp</b>, the new archive's basename is <i>dstname</i>, except when <i>dstname</i> is an existing directory, in which case the files are moved or copied into <i>dstname</i> using the same archive basename as <i>srcname</i>.</p>
<p>Because PCP archives are important records of system activity, special care is taken to ensure the integrity of an archive's files. For recoverable problems encountered during the execution of <b>pmlogmv</b> or <b>pmlogcp</b>, all the files associated with <i>srcname</i> will be preserved, and no new files with the <i>dstname</i> prefix will be created. ``Recoverable problems'' include signals that can be caught (such as SIGHUP, SIGINT, SIGQUIT and SIGTERM), permissions issues, new files already existing, file system full events, etc.</p>
<p>The implementation of <b>pmlogmv</b> tries to use hard links (and unlinking) in the file system to avoid file copying and so follows the semantic restrictions of <i><a href="/docs/linux/man/2-link/">link</a></i>(2), which for most systems means the directories containing both the <i>srcname</i> and the <i>dstname</i> PCP archive files need to be within the <b>same</b> file system. When this is not possible, <b>pmlogmv</b> falls back to to file copying.</p>
<p><b>pmlogcp</b> always uses file copying.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c</b>, <b>--checksum</b></dt> 
<dd>Paranoid checking mode when file copying is needed and each file's checksum is computed for the original file and the copied file, and the checksums must match before the copy is considered acceptable. The checksum command is chosen by trying the following in turn until one is found to be executable: <b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1), <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1), <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a>(1)</b> and <b><a href="/docs/linux/man/1-sum/">sum</a></b>(1). If no executable checksum command is found, a warning is issued and the checksum check is skipped.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Normally <b>pmlogmv</b> and <b>pmlogcp</b> take a conservative view in respect of <i>dstname</i> and will not proceed if <i>dstname</i> contains any characters that are likely to cause a problem for <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1). This includes ``glob'' characters like ``?'', ``*'' and ``['', shell syntax meta characters like ``('', ``|'', ``;'' and ``&amp;'', shell I/O redirection characters like ``&lt;'' and ``&gt;'', the dollar sign, a space, etc.</dd>
</dl> <p>The <b>-f</b> flag forces the rename or copy to proceed, even if <i>dstname</i> contains any of these ``unsafe'' characters.</p> <dl> 
<dt><b>-N</b>, <b>--showme</b></dt> 
<dd>Perform a dry-run, checking and reporting what changes would be made without making any changes.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>All error and warning messages are intended to be easily understood and errors produce a non-zero exit status.</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a></b>(1), <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1), <b><a href="/docs/linux/man/2-link/">link</a></b>(2) and <b>LOGARCHIVE</b>(5).</p>
