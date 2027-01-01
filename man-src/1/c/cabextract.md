---

title: "cabextract(1)"
name: "cabextract"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cabextract/"
description: "cabextract – program to extract files from Microsoft cabinet (.cab) archives"
---

<p>cabextract – program to extract files from Microsoft cabinet (.cab) archives</p> <h2>SYNOPSIS</h2>
<pre><code>cabextract [-ddir] [-eencoding] [-f] [-Fpattern] [-h] [-i] [-k] [-l] [-L] [-n] [-p] [-q] [-s] [-t] [-v] cabinet files ...</code></pre><h2>DESCRIPTION</h2>
<p><b>cabextract</b> is a program that un-archives files in the Microsoft cabinet file format (.cab) or any binary file which contains an embedded cabinet file (frequently found in .exe files).</p>
<p><b>cabextract</b> will extract all files from all cabinet files specified on the command line.</p>
<p>To extract a multi-part cabinet consisting of several files, only the <i>first</i> cabinet file needs to be given as an argument to <b>cabextract</b> as it will automatically look for the remaining files. To prevent <b>cabextract</b> from extracting cabinet files you did not specify, use the <b>-s</b> option.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-d <i>dir</i></b></dt> 
<dd>Extracts all files into the directory <i>dir</i>.</dd> 
<dt><b>-e <i>encoding</i></b></dt> 
<dd>Specify the character encoding of filenames inside the cabinet files. This is only needed if you find cabinet files with garbled filenames; most software creates CAB files with either ASCII or UTF8 filenames. The list of supported encodings is given by the command &quot;iconv -l&quot;.</dd> 
<dt><b>-f</b></dt> 
<dd>Corrupted cabinet files will be 'fixed' to salvage whatever is possible from them. File entries with bad folders or names will be skipped rather than rejecting the entire cabinet file. Impossible file lengths will be truncated to extract as much as possible, including when you're missing later files in a cabinet set. Corrupted MSZIP blocks and failed block checksums will be ignored. Warnings will be printed if any of these conditions are met.</dd> 
<dt><b>-F <i>pattern</i></b></dt> 
<dd>Only files with names that match the shell pattern <i>pattern</i> shall be listed, tested or extracted. On non-GNU systems, this match may be case-sensitive. Use the option repeatedly to supply more than one pattern. Files will be listed, tested or extracted if they match <i>any</i> pattern.</dd> 
<dt><b>-h</b></dt> 
<dd>Prints a page of help and exits.</dd> 
<dt><b>-i</b></dt> 
<dd>Prompts before overwriting files.</dd> 
<dt><b>-k</b></dt> 
<dd>Don't overwrite symlinks when extracting files.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists the contents of the given cabinet files, rather than extracting them.</dd> 
<dt><b>-L</b></dt> 
<dd>When extracting cabinet files, makes each extracted file's name lowercase.</dd> 
<dt><b>-n</b></dt> 
<dd>Never overwrite existing files.</dd> 
<dt><b>-p</b></dt> 
<dd>Files shall be extracted to standard output.</dd> 
<dt><b>-q</b></dt> 
<dd>When extracting cabinet files, suppresses all messages except errors and warnings.</dd> 
<dt><b>-s</b></dt> 
<dd>When testing, listing or extracting cabinets which span multiple files, only cabinet files given on the command line shall be used.</dd> 
<dt><b>-t</b></dt> 
<dd>Tests the integrity of the cabinet. Files are decompressed, but not written to disk or standard output. If the file successfully decompresses, the MD5 checksum of the file is printed.</dd> 
<dt><b>-v</b></dt> 
<dd>If given alone on the command line, prints the version of <b>cabextract</b> and exits. Given with a list of cabinet files, it will list the contents of the cabinet files.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Stuart Caie &lt;kyzer@cabextract.org.uk&gt;, based on the one written by Eric Sharkey &lt;sharkey@debian.org&gt;, for the Debian GNU/Linux system.</p> <h2>SEE ALSO</h2>
<p><b>lcab</b>(1)</p>
