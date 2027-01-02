---
title: "bg-installer(1)"
name: "bg-installer"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bg-installer/"
description: "bg-installer – Standardized installer program."
---

<p>bg-installer – Standardized installer program.</p> <h2>SYNOPSIS</h2>
<pre><code>bg-installer [top-directory] &lt;LIST</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>bg-installer</b> reads an installation instruction file from standard input, and executes the instructions in the directory named on the command line.</p>
<p>Each line in the file is an individual instruction. Blank lines and lines beginning with &quot;#&quot; are ignored. Lines beginning with &quot;&gt;&quot;, if present, instruct bg-installer as to which base directory to use (see below). All other lines must have following format:</p>
 <pre>CMD:[OWNER]:[GROUP]:MODE:DIR[:FILENAME[:SOURCE]]</pre> <dl> 
<dt><i>CMD</i></dt> 
<dd>is a single character specifying the installation command, optionally followed by &quot;?&quot; indicating the command should only execute if the source exists. If the &quot;?&quot; is followed by a name, it is used instead of <i>SOURCE</i> as the filename to test.</dd> 
<dt><i>OWNER</i></dt> 
<dd>(optional) is the owner user ID or name for the target file.</dd> 
<dt><i>GROUP</i></dt> 
<dd>(optional) is the group ID or name for the target file.</dd> 
<dt><i>MODE</i></dt> 
<dd>is the permissions of the installed file in octal.</dd> 
<dt><i>DIR</i></dt> 
<dd>is the subdirectory of the installation prefix for the destination file.</dd> 
<dt><i>FILENAME</i></dt> 
<dd>(optional) is the name of the file to install into the directory. It may be omitted for directories.</dd> 
<dt><i>SOURCE</i></dt> 
<dd>(optional) is the name of the source file to install, if it differs from the destination file, or the path in the symlink.</dd>
</dl>
<p>If <i>SOURCE</i> contains wildcards, the command is repeated once for each matching filename.</p>
<p>If <i>FILENAME</i> is empty, it is replaced with the value of <i>SOURCE</i> after wildcard expansion. Each instance of &quot;$N&quot; in <i>FILENAME</i> where &quot;N&quot; is a single digit is replaced with the Nth part of the source filename. &quot;$0&quot; is replaced with the whole source filename.</p>
<p>The target filename is &quot;PREFIX/TOP/DIR/FILENAME&quot; where &quot;PREFIX&quot; is the value of <i>$install_prefix</i> if it is set, <i>TOP</i> is the directory given on the command line, and <i>DIR</i> and <i>FILENAME</i> given in the installation file.</p>
<dl> 
<dt>o</dt> 
<dd>&quot;c&quot; lines copy regular files from the current directory</dd> 
<dt>o</dt> 
<dd>&quot;d&quot; lines create directories</dd> 
<dt>o</dt> 
<dd>&quot;s&quot; lines create symlinks (<i>UID</i>, <i>GID</i>, and <i>MODE</i> are ignored)</dd> 
<dt>o</dt> 
<dd>&quot;l&quot; lines copy libraries using libtool</dd>
</dl>
<p>When <b>bg-installer</b> encounters a base directory directive, as indicated above, it opens the file named <i>conf-BASE</i> (where <i>BASE</i> is the word on the directive line), reads the first line, and uses that as the base directory (prefixed by <i>$install_prefix</i> as above).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>List the files as they are processed.</dd> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Don't modify any files, just display.</dd> 
<dt><b>-c, --check</b></dt> 
<dd>Check destinations instead of installing.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage information and exit.</dd>
</dl> <h2>EXAMPLES</h2> <pre>&gt;bin
c:::755::prog2
c?:root:root:4750::prog2
&gt;include
d:::755:package
c:::644:package:base.h:pkgbase.h
s:::::package.h:package/base.h</pre> <p>This reads <i>conf-bin</i>, and installs <i>prog1</i> and setuid root <i>prog2</i> (if it was built) under it. It then reads <i>conf-include</i>, creates the directory <i>package</i> under it, and installs <i>pkgbase.h</i> as <i>base.h</i> in that directory. It also creates a symlink <i>package.h</i> to <i>package/base.h</i>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>install_prefix</i></dt> 
<dd>If set, is prefixed to all destination file names.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Guenter &lt;bruce@untroubled.org&gt;</p>
