---
title: "aunpack(1)"
name: "aunpack"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aunpack/"
description: "atool – A script for managing file archives of various types"
---

<p>atool – A script for managing file archives of various types</p> <h2>SYNOPSIS</h2>
<pre><code>atool [OPTION]... ARCHIVE [FILE]...
aunpack [OPTION]... ARCHIVE [FILE]...
apack [OPTION]... ARCHIVE [FILE]...
als [OPTION]... ARCHIVE [FILE]...
acat [OPTION]... ARCHIVE [FILE]...
adiff [OPTION]... ARCHIVE ARCHIVE
arepack [OPTION]... OLD-ARCHIVE NEW-ARCHIVE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page document describes the <b>atool</b> commands. These commands are used for managing file archives of various types, such as tar and Zip archives. Each command can be executed individually or by giving the appropriate options to <b>atool</b> (see <b>OPTIONS</b> below).</p>
<p><b>aunpack</b> extracts files from an archive. Often one wants to extract all files in an archive to a single subdirectory. However, some archives contain multiple files in their root directories. The aunpack program overcomes this problem by first extracting files to a unique (temporary) directory, and then moving its contents back if possible. This also prevents local files from being overwritten by mistake.</p>
<p><b>apack</b> creates archives (or compresses files). If no file arguments are specified, filenames to add are read from standard in.</p>
<p><b>als</b> lists files in an archive.</p>
<p><b>acat</b> extracts files in an archive to standard out.</p>
<p><b>adiff</b> generates a diff between two archives using <a href="/docs/linux/man/1-diff/">diff</a>(1).</p>
<p><b>arepack</b> repacks archives to a different format. It does this by first extracting all files of the old archive into a temporary directory, then packing all files extracted to that directory to the new archive. Use the --each (-e) option in combination with --format (-F) to repack multiple archives using a single invocation of atool. Note that arepack will not remove the old archive.</p>
<p>Unless the <b>--format</b> (<b>-F</b>) option is provided, the archive format is determined by the archive file extension. I.e. an extension &quot;.tar.gz&quot; or &quot;.tgz&quot; means tar+gzip format. Note that the extensions are checked in the order listed in the section <b>ARCHIVE TYPES</b> below, which is why a file with extension &quot;.tar.gz&quot; is considered to a be tar+gzip archive, not a gzip compressed file.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-l, --list</b></dt> 
<dd>List files in archive. This option is automatically assumed when <b>als</b> is executed.</dd> 
<dt><b>-x, --extract</b></dt> 
<dd>Extract files from archive. This option is automatically assumed when <b>aunpack</b> is executed.</dd> 
<dt><b>-X, --extract-to=<i>PATH</i></b></dt> 
<dd>Extract files from archive to the specified directory. When unpacking compressed files, PATH may refer to either a filename or an existing directory.</dd> 
<dt><b>-a, --add</b></dt> 
<dd>Create archive. This option is automatically assumed when <b>apack</b> is executed.</dd> 
<dt><b>-c, --cat</b></dt> 
<dd>Extract a file from archive to standard out (displaying it on screen). This option is automatically assumed when <b>acat</b> is executed.</dd> 
<dt><b>-d, --diff</b></dt> 
<dd>Extract two archives and use <a href="/docs/linux/man/1-diff/">diff</a>(1) to generate differencies between them. This option is automatically assumed when <b>adiff</b> is executed.</dd> 
<dt><b>-e, --each</b></dt> 
<dd>For each argument, execute the specified command. This can be used to quickly extract, list or create multiple archives (see <b>EXAMPLES</b> below). This option can not be used with the cat command.</dd> 
<dt><b>-F, --format=<i>EXTENSION</i></b></dt> 
<dd>Specify archive format manually (see <b>ARCHIVE TYPES</b> below).</dd> 
<dt><b>-S, --simulate</b></dt> 
<dd>Run atool in simulation mode. No changes to the filesystem (i.e. writes) will be made, and all commands that would be executed are displayed instead. This option can't be combined with <b>--explain</b> (since it implies that already). <p>Note that it is not guaranteed that the commands printed in simulation mode will be the same as those executed in non- simulation mode. This is because some operations depend on what files archives contain, and atool can at this time only determine that by extracting archives.</p> </dd> 
<dt><b>-E, --explain</b></dt> 
<dd>Display commands executed by atool. This option can't be combined with <b>--simulate</b>.</dd> 
<dt><b>-p, --page</b></dt> 
<dd>Run output through a pager, usually <b>pager</b> unless the environment variable <b>PAGER</b> is set.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>When extracting from files, allow overwriting of local files. When creating an archive, allow the archive file to be overwritten if it already exists. Note that it is possible to add files to existing RAR and Zip archives (this is not possible for many other formats).</dd> 
<dt><b>-D, --subdir</b></dt> 
<dd>When extracting archives, always create a new directory for the archive even if the archive only contains one file in its root directory.</dd> 
<dt><b>-0, --null</b></dt> 
<dd>If no file arguments are specified when creating or adding files to archives, the list of files will be read from standard in. Normally these filenames are separated by newline, but with this option they are separated by null-bytes. This is useful with the GNU find -print0 option.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Decrease verbosity level by one. This is subtracted from the default verbosity level, or the level specified with <b>--verbosity</b>. This option may be specified more than once to make atool even less verbose.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity level by one. This is added to the default verbosity level, or the level specified with <b>--verbosity</b>. This option may be specified more than once to make atool even more verbose.</dd> 
<dt><b>-V, --verbosity=<i>LEVEL</i></b></dt> 
<dd>Specify verbosity level. The default level is 1, which means &quot;normal verbosity&quot; - e.g. when creating and extracting from archives, files will be listed.</dd> 
<dt><b>--config=<i>FILE</i></b></dt> 
<dd>Load configuration from the specified file. When using this option, the system-wide and user-wide configuration files will not be loaded. If the specified file does not exist or can not be read, atool will terminate with an error message.</dd> 
<dt><b>-o, --option=<i>KEY=VALUE</i></b></dt> 
<dd>Override a configuration option. These are applied after reading the configuration files. <p>You can specify this multiple times to override different options.</p> </dd> 
<dt><b>-O, --format-option=<i>OPTION</i></b></dt> 
<dd>Send additional options to the archiver command. This can be useful when specifying compression options for some archives, e.g. <br/> <b>apack -F7z -O-mx=9 archive.7z dir</b> <br/> You can specify this multiple times add different options.</dd> 
<dt><b>--save-outdir=<i>FILE</i></b></dt> 
<dd>When extracting files, save the name of the directory which the archive was extracted to to the specified file. If the command was not `extract', or the archive was not extracted to a new directory, then nothing will be written to the specified file. If multiple archives were specified (with -e), then only the last directory that files were extracted to will be written to FILE. <p>This option is used internally (see <b>EXAMPLES</b> below).</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>ARCHIVE TYPES</h2>
<p>Unless the -f (--format) option is provided, the archive format is determined by the archive file extension. I.e. an extension &quot;.tar.gz&quot; or &quot;.tgz&quot; means tar+gzip format. Note that the extensions are checked in the other listed above, which is why a file with extension &quot;.tar.gz&quot; is considered to a tar+gzip archive, not a gzip archive.</p>
<p>The diff command is supported whenever the extract command is supported.</p>
<p>The supported archive types are:</p>
<dl> 
<dt><b>tar+gzip</b><i> </i>(<i>.tar.gz</i>, <i>.tgz</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar+bzip</b><i> </i>(<i>.tar.bz</i>, <i>.tbz</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar+bzip2</b><i> </i>(<i>.tar.bz2</i>, <i>.tbz2</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar+compress</b><i> </i>(<i>.tar.Z</i>, <i>.tZ</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar+lzop</b><i> </i>(<i>.tar.lzo</i>, <i>.tzo</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar+lzip</b><i> </i>(<i>.tar.lz</i>, <i>.tlz</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar+xz</b><i> </i>(<i>.tar.xz</i>, <i>.txz</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar+7z</b><i> </i>(<i>.tar.7z</i>, <i>.t7z</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>tar</b><i> </i>(<i>.tar</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>zip</b><i> </i>(<i>.zip</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>jar</b><i> </i>(<i>.jar</i>, <i>.war</i>)</dt> 
<dd>List, extract, and add commands are supported. Cat is supported if use_jar_program is disabled.</dd> 
<dt><b>rar</b><i> </i>(<i>.rar</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>lha</b><i> </i>(<i>.lha</i>, <i>.lzh</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>7z</b><i> </i>(<i>.7z</i>)</dt> 
<dd>Extract, list and add commands are supported.</dd> 
<dt><b>alzip</b><i> </i>(<i>.alz</i>)</dt> 
<dd>Extract command is supported.</dd> 
<dt><b>ace</b><i> </i>(<i>.ace</i>)</dt> 
<dd>Extract and list commands are supported.</dd> 
<dt><b>ar</b><i> </i>(<i>.a</i>)</dt> 
<dd>All commands are supported.</dd> 
<dt><b>arj</b><i> </i>(<i>.arj</i>)</dt> 
<dd>List, extract and add commands are supported.</dd> 
<dt><b>arc</b><i> </i>(<i>.arc</i>)</dt> 
<dd>All command are supported. (Note that arc outputs an extra newline when the cat command is used.)</dd> 
<dt><b>rpm</b><i> </i>(<i>.rpm</i>)</dt> 
<dd>Extract and list commands are supported.</dd> 
<dt><b>deb</b><i> </i>(<i>.deb</i>)</dt> 
<dd>Extract and list commands are supported.</dd> 
<dt><b>cab</b><i> </i>(<i>.cab</i>)</dt> 
<dd>Cat, extract, and list commands are supported.</dd> 
<dt><b>gzip</b><i> </i>(<i>.gz</i>)</dt> 
<dd>Cat, extract, and add commands are supported.</dd> 
<dt><b>bzip</b><i> </i>(<i>.bz</i>)</dt> 
<dd>Cat, extract, and add commands are supported.</dd> 
<dt><b>bzip2</b><i> </i>(<i>.bz2</i>)</dt> 
<dd>Cat, extract, and add commands are supported.</dd> 
<dt><b>compress</b><i> </i>(<i>.Z</i>)</dt> 
<dd>Cat, extract, and add commands are supported.</dd> 
<dt><b>lzma</b><i> </i>(<i>.lzma</i>)</dt> 
<dd>Cat, extract, and add commands are supported.</dd> 
<dt><b>lzop</b><i> </i>(<i>.lzo</i>)</dt> 
<dd>Extract and add commands are supported. The cat command is not supported because lzop does not want to extract files to standard out unless the -f flag is given.</dd> 
<dt><b>lzip</b><i> </i>(<i>.lz</i>)</dt> 
<dd>Cat, extract, and add commands are supported.</dd> 
<dt><b>xz</b><i> </i>(<i>.xz</i>)</dt> 
<dd>Cat, extract, and add commands are supported.</dd> 
<dt><b>rzip</b><i> </i>(<i>.rz</i>)</dt> 
<dd>Extract and add commands are supported.</dd> 
<dt><b>lrzip</b><i> </i>(<i>.lrz</i>)</dt> 
<dd>Extract and add commands are supported.</dd> 
<dt><b>7zip</b><i> </i>(<i>.7z</i>)</dt> 
<dd>All commands are supported. (Note that 7z refuses to write extracted files to standard out if standard out is a terminal. Use -p or pipe the output of atool/acat to a pager when reading in a terminal.)</dd> 
<dt><b>cpio</b><i> </i>(<i>.cpio</i>)</dt> 
<dd>List, extract and add commands are supported.   </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Since version 0.8.0, atool can read custom configuration files. First, hardcoded defaults in the atool program file are evaluated. Then system-wide configuration values are loaded from <i>/etc/atool.conf</i> if that file exists. Finally, per-user configuration values are loaded from <i>.atoolrc</i> in the current user's home directory.</p>
<p>The format of the configuration files is simple:</p>
<dl> 
 
<dd>variable value</dd>
</dl>
<p>Here <b>variable</b> is a variable listed below, and <b>value</b> is the value to associate the variable with. <b>variable</b> and <b>value</b> should be separated with at least one whitespace (space, tab etc). Empty lines and lines beginning with # are discarded.</p>
<p>A value of `1' means that the option is enabled, and `0' that it is disabled. Strings should not be quoted, as they start at the first non-whitespace character and end at the end of the line.</p>
<p>The options are:</p>
<dl> 
<dt><b>use_tar_bzip2_option (default: 1)</b></dt> 
<dd>Enable this if you use GNU tar and it supports the <b>--bzip2</b> option for filtering bzip2'ed files through bzip2. Versions 1.13.6 or later of GNU tar support <b>--bzip2</b>. Therefore, if you use GNU tar earlier than 1.13.6, you will need to disable this option. <p>This used to be <b>use_tar_j_option</b> but using --bzip2 is more portable.</p> </dd> 
<dt><b>use_tar_lzip_option (default: 0)</b></dt> 
<dd>Enable this if you use GNU tar and it supports the <b>--lzip</b> option for filtering lzip'ed files through lzip. Versions 1.23 or later of GNU tar support <b>--lzip</b>. Therefore, if you use GNU tar earlier than 1.23, you will need to disable this option.</dd> 
<dt><b>use_tar_z_option (default: 1)</b></dt> 
<dd>Enable this if you use GNU tar and it supports the <b>-z</b> option for filtering gzipped files through gzip. You will need to disable this and <i>use_tar_j_option</i> if you don't use GNU tar. <p>Disabling these two options doesn't mean that atool can't extract bzip2/gzip files. If disabled, atool use a pipe to send output from bzip2/gzip to tar instead.</p> <p>If possible, these options should be enabled since error management is better when filtering is done by tar.</p> </dd> 
<dt><b>use_tar_lzma_option (default: 1)</b></dt> 
<dd>Enable this if you use GNU tar and it supports the <b>--lzma</b> option for filtering lzma compressed files through lzma. Versions 1.20 or later of GNU tar support <b>--lzma</b>.</dd> 
<dt><b>use_tar_lzop_option (default: 0)</b></dt> 
<dd>Enable this if you use GNU tar and it supports the <b>--lzop</b> option for filtering lzop compressed files through lzop. Versions 1.21 or later of GNU tar support <b>--lzop</b>.</dd> 
<dt><b>use_tar_xz_option (default: 0)</b></dt> 
<dd>Enable this if you use GNU tar and it supports the <b>--xz</b> option for filtering xz compressed files through xz. Versions 1.22 or later of GNU tar support <b>--xz</b>.</dd> 
<dt><b>use_gzip_for_z (default: 1)</b></dt> 
<dd>Enable this if you want to use gzip instead of uncompress when decompressing compress'ed files (`.Z' files).</dd> 
<dt><b>use_rar_for_unpack (default: 0)</b></dt> 
<dd>Enable this if you want to always use rar instead of unrar when possible. This makes atool use the rar command (path_rar) even when listing and extracting RAR files.</dd> 
<dt><b>use_arc_for_unpack (default: 0)</b></dt> 
<dd>Enable this if you want to always use arc instead of nomarch when possible. This makes atool use the arc command (path_arc) even when listing and extracting ARC files.</dd> 
<dt><b>use_arj_for_unpack (default: 0)</b></dt> 
<dd>Enable this if you want to always use arj instead of unarj when possible. This makes atool use the arj command (path_arj) even when listing and extracting ARJ files.</dd> 
<dt><b>use_find_cpio_print0 (default: 1)</b></dt> 
<dd>Enable this if find supports the -print0 option and cpio supports the -0 option. Without it, it is impossible/harder to make cpio archives of files with newline characters in their names.</dd> 
<dt><b>extract_deb_control (default: 1)</b></dt> 
<dd>Debian .deb package files contain control information in a DEBIAN directory, especially the package's &quot;control&quot; file. Enable this if you want the control information to be exctracted during extraction in addition to the normal files.</dd> 
<dt><b>strip_unknown_ext (default: 1)</b></dt> 
<dd>Certain types of files are actually archives, but their extensions doesn't tell so. Examples are Open Office documents (Zip files) and Gnumeric documents (gzip'ed files). Since the extensions of those filenames are unknown to atool, they would not be stripped with this option set to 0. The output file in that case would be something like Unpack-XYZW. Setting this option to 1 will cause the extension to be stripped instead.</dd> 
<dt><b>use_pbzip2 (default: 0)</b></dt> 
<dd>Enable this if you want to use pbzip2 rather than bzip2. Please not that if use_tar_bzip2_option is enabled, then bzip2 will be used by tar regardless of the use_pbzip2 option. So if you want tar to use pbzip2 rather than bzip2, set use_pbzip2 to 1 and use_tar_bzip2_option to 0.</dd> 
<dt><b>use_lbzip2 (default: 0)</b></dt> 
<dd>Enable this if you want to use lbzip2 rather than bzip2. Please not that if use_tar_bzip2_option is enabled, then bzip2 will be used by tar regardless of the use_lbzip2 option. So if you want tar to use lbzip2 rather than bzip2, set use_lbzip2 to 1 and use_tar_bzip2_option to 0.</dd> 
<dt><b>use_pigz (default: 0)</b></dt> 
<dd>Enable this if you want to use pigz rather than gzip. Please not that if use_tar_z_option is enabled, then gzip will be used by tar regardless of the use_pigz option. So if you want tar to use pigz rather than gzip, set use_pigz to 1 and use_tar_z_option to 0.</dd> 
<dt><b>use_plzip (default: 0)</b></dt> 
<dd>Enable this if you want to use plzip rather than lzip. Please not that if use_tar_lzip_option is enabled, then lzip will be used by tar regardless of the use_plzip option. So if you want tar to use plzip rather than lzip, set use_plzip to 1 and use_tar_lzip_option to 0.</dd> 
<dt><b>use_jar (default: 0)</b></dt> 
<dd>Enable this if you want to use jar for managing jar archives. If you disable this option, zip will be used (which should work just as well, and probably be faster too). <p>This option is disabled by default since extracting files to standard out (`cat') is not supported by jar.</p> </dd> 
<dt><b>use_file (default: 1)</b></dt> 
<dd>Enable this if you want atool to identify file types using <a href="/docs/linux/man/1-file/">file</a>(1) for those files with an unrecognized extension (or none at all).</dd> 
<dt><b>use_file_always (default: 0)</b></dt> 
<dd>Enable this if you want atool to always identify archives using <a href="/docs/linux/man/1-file/">file</a>(1), regardless of the file extension. Please note that this currently has some drawbacks, such as not being able to identify all archive types (especially tar archives compressed with 7zip, lzop, szip etc).</dd> 
<dt><b>tmpdir_name (default: Unpack-%04d)</b></dt> 
<dd>atool extracts to a temporary directory created in the current directory so that no files are overwritten. This variable controls what name that temporary directory should have. <p>The `%d' string in this variable will be replaced with a random number between 0 and 9999. It is possible change the format of this number by using something else than `%d' - see <a href="/docs/linux/man/3-printf/">printf</a>(3).</p> </dd> 
<dt><b>tmpfile_name (default: Pack-%04d)</b></dt> 
<dd>When using pbzip2, and creating archives, a temporary file need to be created. This option controls the name of that file. See tmpdir_name for further details on the format.</dd> 
<dt><b>path_pager (default: pager)</b></dt> 
 
<dt><b>path_jar (default: jar)</b></dt> 
 
<dt><b>path_tar (default: tar)</b></dt> 
 
<dt><b>path_zip (default: zip)</b></dt> 
 
<dt><b>path_unzip (default: unzip)</b></dt> 
 
<dt><b>path_gzip (default: gzip)</b></dt> 
 
<dt><b>path_bzip (default: bzip)</b></dt> 
 
<dt><b>path_bzip2 (default: bzip2)</b></dt> 
 
<dt><b>path_pbzip2 (default: pbzip2)</b></dt> 
 
<dt><b>path_compress (default: compress)</b></dt> 
 
<dt><b>path_lzma (default: lzma)</b></dt> 
 
<dt><b>path_lzop (default: lzop)</b></dt> 
 
<dt><b>path_lzip (default: lzip)</b></dt> 
 
<dt><b>path_rar (default: rar)</b></dt> 
 
<dt><b>path_unrar (default: unrar)</b></dt> 
 
<dt><b>path_lbzip2 (default: lbzip2)</b></dt> 
 
<dt><b>path_pigz (default: pigz)</b></dt> 
 
<dt><b>path_cabextract (default: cabextract)</b></dt> 
 
<dt><b>path_7z (default: 7z)</b></dt> 
 
<dt><b>path_unalz (default: unalz)</b></dt> 
 
<dt><b>path_lha (default: lha)</b></dt> 
 
<dt><b>path_unace (default: unace)</b></dt> 
 
<dt><b>path_ar (default: ar)</b></dt> 
 
<dt><b>path_arj (default: arj)</b></dt> 
 
<dt><b>path_unarj (default: unarj)</b></dt> 
 
<dt><b>path_arc (default: arc)</b></dt> 
 
<dt><b>path_nomarch (default: nomarch)</b></dt> 
 
<dt><b>path_rpm (default: rpm)</b></dt> 
 
<dt><b>path_rpm2cpio (default: rpm2cpio)</b></dt> 
 
<dt><b>path_dpkg_deb (default: dpkg-deb)</b></dt> 
 
<dt><b>path_cpio (default: cpio)</b></dt> 
 
<dt><b>path_file (default: file)</b></dt> 
 
<dt><b>path_find (default: find)</b></dt> 
 
<dt><b>path_xargs (default: xargs)</b></dt> 
 
<dt><b>path_cat (default: cat)</b></dt> 
 
<dt><b>path_diff (default: diff)</b></dt> 
<dd>These are all paths to the corresponding programs. It is usually best to leave them as is, because that way their locations can be looked up from the PATH variable.</dd> 
<dt><b>args_diff (default: -ru)</b></dt> 
<dd>This variable specifies command line arguments to pass to the diff command (as specified by path_diff) when using adiff. Space characters separate arguments in this string.</dd> 
<dt><b>path_syscfg (default: /etc/atool.conf)</b></dt> 
<dd>(This variable can only be set in the atool program file.) This variable specifies the directory where the system-wide configuration file is located.</dd> 
<dt><b>path_usercfg (default: .atoolrc)</b></dt> 
<dd>(This variable can only be set in the atool program file and system-wide configuration file.) This variable specifies where the user configuration file is located. Note that if this filename is relative (i.e. doesn't being with `/'), it will be relative to the current user's home directory (as determined by the HOME environment variable).</dd> 
<dt><b>default_verbosity (default: 1)</b></dt> 
<dd>This is the default verbosity of atool. By using -q and -v options, the verbosity level can be raised and lowered. Level 1 means &quot;normal verbosity&quot; - e.g. when creating and extracting from archives, files will be listed.</dd> 
<dt><b>show_extracted (default: 1)</b></dt> 
<dd>If this is set to 1, the aunpack command will always show what file or directory that was extracted. Otherwise that will only be printed if the archive was extracted to an unexpected location (as a result of local files already existing or the archive having multiple files in its root directory). <p>This can be quite useful in combinatiaon with `default_verbosity 0'. Note that this option will have no effect when the -X option is used with aunpack, and it has no effect on compressed files.</p> </dd> 
<dt><b>keep_compressed (default: 1)</b></dt> 
<dd>When compressing a file with gzip or bzip2, the original (uncompressed) file is usually deleted once it has been compressed. I.e. if you compress a file &quot;test&quot; you will end up with only one file, &quot;test.gz&quot;. With this option set to 1, you will make atool keep the original file as well. The original behaviour is achieved by setting this option to 0. <p>This option also has an equivalent effect on uncompressing compressed files. When set to 1, the original (compressed) file will be kept. Otherwise it will be deleted.</p> <p>Note however that this option has no effect when packing up a compressed file with the -X option (for specifying an output directory or file). In that case the original file is always kept.</p> </dd> 
<dt><b>decompress_to_cwd (default: 1)</b></dt> 
<dd>When decompressing a file with commands such as gzip or bzip2, the decompressed file is usually placed in the same directory as the compressed file. With this option set to 1, the decompressed file is instead placed in the current working directory. <p>Note that this option has no effect when -X is used.</p>  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>PAGER</b> The default pager to use when the -p/--page option is specified.</p> <h2>EXAMPLES</h2>
<p>To extract all files from archive `foobar.tar.gz' to a subdirectory (or the current directory if it only contains one file): <br/> <b>aunpack foobar.tar.gz</b></p>
<p>To extract all files from all `.tar.gz' archives in the current directory: <br/> <b>aunpack -e *.tar.gz</b></p>
<p>To create a zip archive of two files `foo' and `bar': <br/> <b>apack myarchive.zip foo bar</b></p>
<p>To display the file `baz' in the archive `myarchive.zip' through a pager: <br/> <b>acat -p myarchive.zip baz</b></p>
<p>To list contents of the rar archive `stuff.rar': <br/> <b>als stuff.rar</b></p>
<p>To create three archives, `dir1.tar.gz', `dir2.tar.gz' and `dir3.tar.gz', so that the first one contains all files in dir1, the second all in dir2 and the third all dir3: <br/> <b>apack -e -F .tar.gz dir1 dir2 dir3</b></p>
<p>To show all differences between version 2.4.17 and 2.4.18 of the kernel: <br/> <b>adiff linux-2.4.17.tar.gz linux-2.4.18.tar.gz</b></p>
<p>To repack all .tar.gz archives in the current directory to .tar.7z (the old archive will be kept untouched): <br/> <b>arepack -F.tar.7z -e *.tar.gz</b></p>
<p>Here's a shell function that will make the aunpack command change into the directory where files were extracted: <br/> <b>aunpack () {</b> <br/> <b> TMP=`mktemp /tmp/aunpack.XXXXXXXXXX`</b> <br/> <b> atool -x --save-outdir=$TMP &quot;$@&quot;</b> <br/> <b> DIR=&quot;`cat $TMP`&quot;</b> <br/> <b> [ &quot;$DIR&quot; != &quot;&quot; -a -d &quot;$DIR&quot; ] &amp;&amp; cd &quot;$DIR&quot;</b> <br/> <b> rm $TMP</b> <br/> <b>}</b> <br/> If you don't have the mktemp program, you can replace the second line with (note however that this is not entirely safe) <br/> <b> TMP=&quot;/tmp/atool_outdir.$$&quot;</b></p> <h2>KNOWN BUGS</h2>
<p>Trying to extract gzip and other compressed files without the .gz (or .bz2 etc) extension won't work:</p>
<p> <br/> aunpack: foo: format not known, identifying using file <br/> aunpack: foo: format is `gzip' <br/> gzip: foo: unknown suffix -- ignored</p>
<p>This last error above is generated by <b>gzip -d foo</b>.</p>
<p>If you find a bug not listed here, please report it to &lt;@PACKAGE_BUGREPORT@&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>AUTHOR</h2>
<p>The author of <b>atool</b> and this manual page is Oskar Liljeblad &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2002, 2003, 2004, 2005, 2007, 2008, 2009, 2011, 2012 Oskar Liljeblad</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
