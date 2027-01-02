---
title: "Config::Model::models::Dpkg::Source::Options(3)"
name: "config-model-models-dpkg-source-options"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-source-options/"
description: "Config::Model::models::Dpkg::Source::Options – Configuration class Dpkg::Source::Options"
---

<p>Config::Model::models::Dpkg::Source::Options – Configuration class Dpkg::Source::Options</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>list of long options that should be automatically prepended to the set of command line options of a dpkg-source -b or dpkg-source --print-format call. Options like --compression and --compression-level are well suited for this file.</p> <h2>Elements</h2> <h3>diff-ignore - perl regexp to filter out files for the diff</h3>
<p>perl regular expression to match files you want filtered out of the list of files for the diff.This is very helpful in cutting out extraneous files that get included in the diff, e.g. if you maintain your source in a revision control system and want to use a checkout to build a source package without including the additional files and directories that it will usually contain (e.g. CVS, .cvsignore, .svn/). The default regexp is already very exhaustive, but if you need to replace it, please note that by default it can match any part of a path, so if you want to match the begin of a filename or only full filenames, you will need to provide the necessary anchors (e.g. '(^|/)', '($|/)') yourself. <i> Optional. Type uniline. </i></p> <h3>extend-diff-ignore - Perl regexp to extend the diff-ignore setup</h3>
<p>The perl regular expression specified will extend the default regular expression associated to diff-ignore by concatenating &quot;|regexp&quot; to the default regexp. This option is convenient to exclude some auto-generated files from the automatic patch generation. <i> Optional. Type uniline. </i></p> <h3>compression - Specify the compression to use for created tarballs and diff files.</h3>
<p>The default is xz for formats 2.0 and newer, and gzip for format 1.0. xz is only supported since dpkg-dev 1.15.5. <i> Optional. Type enum. choice: 'gzip', 'bzip2', 'lzma', 'xz'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>xz</dd>
</dl> <h3>compression-level - Compression level to use.</h3>
<p>Default compression level is 9 for gzip and bzip2, 6 for xz and lzma. <i> Optional. Type enum. choice: '1', '2', '3', '4', '5', '6', '7', '8', '9', 'best', 'fast'. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont &lt;domi.dumont@free.fr&gt;</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL-2.1</dt> 

</dl>
