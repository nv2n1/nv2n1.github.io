---
title: "metaxref(1)"
name: "metaxref"
section: "1"
letter: "m"
url: "/docs/linux/man/1-metaxref/"
description: "metaxref – builds cross-reference file/unit/item information"
---

<p>metaxref – builds cross-reference file/unit/item information</p> <h2>SYNOPSIS</h2>
<pre><code>metaxref [ -dhkmsV ] [ -f manifest ] [ -L dir ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Metaxref</i> is a program that scans all the files in your MANIFEST file and produces three files which contains information about how the files in that MANIFEST reference items defined by metaconfig's unit files.</p>
<p>The first two files, <i>I.fui</i> and <i>I.uif</i> reference the <i>file</i>, <i>unit</i> and <i>items</i> sorted differently. The third file, <i>Obsolete</i>, dumps all the known obsolete symbols, in which file they appear and the new symbol that should be used instead.</p>
<p>Note that obsolete symbols do not appear in the main cross-reference files, but are only listed in the <i>Obsolete</i> file. That's yet another incentive to use the new symbols in your sources. :-)</p> <h2>OPTIONS</h2>
<p><i>Metaxref</i> recognizes the following options:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turn on debug mode.</dd> 
<dt><b>-f<i> manifest</i></b></dt> 
<dd>Use an alternate <i>manifest</i> file.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep temporary <i>.MT</i> directory.</dd> 
<dt><b>-m</b></dt> 
<dd>Assume lots of memory and swap space. This will drastically improve the symbol lookup time in your source files, at the expense of memory usage.</dd> 
<dt><b>-s</b></dt> 
<dd>Turn on silent mode.</dd> 
<dt><b>-L<i> dir</i></b></dt> 
<dd>Override default library location (where the <i>U</i> units directory can be found).</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-X</b><i> file</i></dt> 
<dd>When examining the source files, ignore any symbols listed in the <i>file</i>. This is useful in situations where a particular unit is known not to be needed for your package's portability targets, but your source files nevertheless contain occurrences of words that look to <i>metaconfig</i> like symbols defined in that unit. (For example, you might need the word &quot;index&quot; in a source file, but not need the unit that determines whether <i>strcpy</i> or <i>index</i> should be used.) The <i>file</i> can contain blank lines, comment lines introduced with '#', and lines containing a single symbol. If this option is not supplied, any <i></i> variable in <i>.package</i> is honored instead.</dd>
</dl> <h2>AUTHOR</h2>
<p>Harlan Stenn &lt;harlan@mumps.pfcs.com&gt;</p> <h2>FILES</h2>
<dl> 
<dt>LIB/dist/mcon/U/*.U</dt> 
<dd>Public unit files.</dd> 
<dt>U/*.U</dt> 
<dd>Private unit files</dd> 
<dt>I.fui</dt> 
<dd>Lists information sorted by file, unit and item.</dd> 
<dt>I.uif</dt> 
<dd>Lists information sorted by unit, item and file.</dd> 
<dt>Obsolete</dt> 
<dd>Lists all the obsolete symbols used by the sources. <p> <br/> where LIB is /usr/share/dist.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Metaxref will list among the wanted items all those magic symbols defined within units on the ?M: lines. Those are relevant only when metaconfig is invoked with the <b>-M</b> option.</p> <h2>SEE ALSO</h2>
<p>metaconfig(1), metalint(1)</p>
