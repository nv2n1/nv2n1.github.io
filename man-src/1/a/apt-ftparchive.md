---

title: "apt-ftparchive(1)"
name: "apt-ftparchive"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apt-ftparchive/"
description: "apt-ftparchive – Utility to generate index files"
---

<p>apt-ftparchive – Utility to generate index files</p> <h2>SYNOPSIS</h2>
<pre><code>apt-ftparchive [-dsq] [--md5] [--delink] [--readonly] [--contents] [--arch architecture] [-o=config_string] [-c=config_file] {packages path [override-file [pathprefix]] | sources path [override-file [pathprefix]] | contents path | release path | generate config_file section... | clean config_file | {-v | --version} | {-h | --help}}</code></pre><h2>DESCRIPTION</h2>
<p><b>apt-ftparchive</b> is the command line tool that generates the index files that APT uses to access a distribution source. The index files should be generated on the origin site based on the content of that site.</p>
<p><b>apt-ftparchive</b> is a superset of the <b><a href="/docs/linux/man/1-dpkg-scanpackages/">dpkg-scanpackages</a></b>(1) program, incorporating its entire functionality via the packages command. It also contains a contents file generator, contents, and an elaborate means to 'script' the generation process for a complete archive.</p>
<p>Internally <b>apt-ftparchive</b> can make use of binary databases to cache the contents of a .deb file and it does not rely on any external programs aside from <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1). When doing a full generate it automatically performs file-change checks and builds the desired compressed output files.</p>
<p>Unless the <b>-h</b>, or <b>--help</b> option is given, one of the commands below must be present.</p>
<p><b>packages</b></p>
<p>The packages command generates a package file from a directory tree. It takes the given directory and recursively searches it for .deb files, emitting a package record to stdout for each. This command is approximately equivalent to <b><a href="/docs/linux/man/1-dpkg-scanpackages/">dpkg-scanpackages</a></b>(1).</p><p>The option <b>--db</b> can be used to specify a binary caching DB.</p> <p><b>sources</b></p>
<p>The sources command generates a source index file from a directory tree. It takes the given directory and recursively searches it for .dsc files, emitting a source record to stdout for each. This command is approximately equivalent to <b><a href="/docs/linux/man/1-dpkg-scansources/">dpkg-scansources</a></b>(1).</p><p>If an override file is specified then a source override file will be looked for with an extension of .src. The --source-override option can be used to change the source override file that will be used.</p> <p><b>contents</b></p>
<p>The contents command generates a contents file from a directory tree. It takes the given directory and recursively searches it for .deb files, and reads the file list from each file. It then sorts and writes to stdout the list of files matched to packages. Directories are not written to the output. If multiple packages own the same file then each package is separated by a comma in the output.</p><p>The option <b>--db</b> can be used to specify a binary caching DB.</p> <p><b>release</b></p>
<p>The release command generates a Release file from a directory tree. It recursively searches the given directory for uncompressed and compressed Packages, Sources, Contents, Components and icons files as well as Release, Index and md5sum.txt files by default (APT::FTPArchive::Release::Default-Patterns). Additional filename patterns can be added by listing them in APT::FTPArchive::Release::Patterns. It then writes to stdout a Release file containing (by default) an MD5, SHA1, SHA256 and SHA512 digest for each file.</p><p>Values for the additional metadata fields in the Release file are taken from the corresponding variables under APT::FTPArchive::Release, e.g. APT::FTPArchive::Release::Origin. The supported fields are Origin, Label, Suite, Version, Codename, Date, NotAutomatic, ButAutomaticUpgrades, Acquire-By-Hash, Valid-Until, Signed-By, Architectures, Components and Description.</p> <p><b>generate</b></p>
<p>The generate command is designed to be runnable from a cron script and builds indexes according to the given config file. The config language provides a flexible means of specifying which index files are built from which directories, as well as providing a simple means of maintaining the required settings.</p>
<p><b>clean</b></p>
<p>The clean command tidies the databases used by the given configuration file by removing any records that are no longer necessary.</p> <h2>THE GENERATE CONFIGURATION</h2>
<p>The generate command uses a configuration file to describe the archives that are going to be generated. It follows the typical ISC configuration format as seen in ISC tools like bind 8 and dhcpd. <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) contains a description of the syntax. Note that the generate configuration is parsed in sectional manner, but <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) is parsed in a tree manner. This only effects how the scope tag is handled.</p>
<p>The generate configuration has four separate sections, each described below.</p> <h3>Dir Section</h3>
<p>The Dir section defines the standard directories needed to locate the files required during the generation process. These directories are prepended certain relative paths defined in later sections to produce a complete an absolute path.</p>
<p><b>ArchiveDir</b></p>
<p>Specifies the root of the FTP archive, in a standard Debian configuration this is the directory that contains the ls-LR and dist nodes.</p>
<p><b>OverrideDir</b></p>
<p>Specifies the location of the override files.</p>
<p><b>CacheDir</b></p>
<p>Specifies the location of the cache files.</p>
<p><b>FileListDir</b></p>
<p>Specifies the location of the file list files, if the FileList setting is used below.</p> <h3>Default Section</h3>
<p>The Default section specifies default values, and settings that control the operation of the generator. Other sections may override these defaults with a per-section setting.</p>
<p><b>Packages::Compress</b></p>
<p>Sets the default compression schemes to use for the package index files. It is a string that contains a space separated list of at least one of the compressors configured via the <b>APT::Compressor</b> configuration scope. The default for all compression schemes is '. gzip'.</p>
<p><b>Packages::Extensions</b></p>
<p>Sets the default list of file extensions that are package files. This defaults to '.deb'.</p>
<p><b>Sources::Compress</b></p>
<p>This is similar to Packages::Compress except that it controls the compression for the Sources files.</p>
<p><b>Sources::Extensions</b></p>
<p>Sets the default list of file extensions that are source files. This defaults to '.dsc'.</p>
<p><b>Contents::Compress</b></p>
<p>This is similar to Packages::Compress except that it controls the compression for the Contents files.</p>
<p><b>Translation::Compress</b></p>
<p>This is similar to Packages::Compress except that it controls the compression for the Translation-en master file.</p>
<p><b>DeLinkLimit</b></p>
<p>Specifies the number of kilobytes to delink (and replace with hard links) per run. This is used in conjunction with the per-section External-Links setting.</p>
<p><b>FileMode</b></p>
<p>Specifies the mode of all created index files. It defaults to 0644. All index files are set to this mode with no regard to the umask.</p>
<p><b>LongDescription</b></p>
<p>Specifies whether long descriptions should be included in the Packages file or split out into a master Translation-en file.</p> <h3>TreeDefault Section</h3>
<p>Sets defaults specific to Tree sections. All of these variables are substitution variables and have the strings $(DIST), $(SECTION) and $(ARCH) replaced with their respective values.</p>
<p><b>MaxContentsChange</b></p>
<p>Sets the number of kilobytes of contents files that are generated each day. The contents files are round-robined so that over several days they will all be rebuilt.</p>
<p><b>ContentsAge</b></p>
<p>Controls the number of days a contents file is allowed to be checked without changing. If this limit is passed the mtime of the contents file is updated. This case can occur if the package file is changed in such a way that does not result in a new contents file [override edit for instance]. A hold off is allowed in hopes that new .debs will be installed, requiring a new file anyhow. The default is 10, the units are in days.</p>
<p><b>Directory</b></p>
<p>Sets the top of the .deb directory tree. Defaults to $(DIST)/$(SECTION)/binary-$(ARCH)/</p>
<p><b>SrcDirectory</b></p>
<p>Sets the top of the source package directory tree. Defaults to $(DIST)/$(SECTION)/source/</p>
<p><b>Packages</b></p>
<p>Sets the output Packages file. Defaults to $(DIST)/$(SECTION)/binary-$(ARCH)/Packages</p>
<p><b>Sources</b></p>
<p>Sets the output Sources file. Defaults to $(DIST)/$(SECTION)/source/Sources</p>
<p><b>Translation</b></p>
<p>Sets the output Translation-en master file with the long descriptions if they should be not included in the Packages file. Defaults to $(DIST)/$(SECTION)/i18n/Translation-en</p>
<p><b>InternalPrefix</b></p>
<p>Sets the path prefix that causes a symlink to be considered an internal link instead of an external link. Defaults to $(DIST)/$(SECTION)/</p>
<p><b>Contents</b></p>
<p>Sets the output Contents file. Defaults to $(DIST)/$(SECTION)/Contents-$(ARCH). If this setting causes multiple Packages files to map onto a single Contents file (as is the default) then <b>apt-ftparchive</b> will integrate those package files together automatically.</p>
<p><b>Contents::Header</b></p>
<p>Sets header file to prepend to the contents output.</p>
<p><b>BinCacheDB</b></p>
<p>Sets the binary cache database to use for this section. Multiple sections can share the same database.</p>
<p><b>FileList</b></p>
<p>Specifies that instead of walking the directory tree, <b>apt-ftparchive</b> should read the list of files from the given file. Relative files names are prefixed with the archive directory.</p>
<p><b>SourceFileList</b></p>
<p>Specifies that instead of walking the directory tree, <b>apt-ftparchive</b> should read the list of files from the given file. Relative files names are prefixed with the archive directory. This is used when processing source indexes.</p> <h3>Tree Section</h3>
<p>The Tree section defines a standard Debian file tree which consists of a base directory, then multiple sections in that base directory and finally multiple Architectures in each section. The exact pathing used is defined by the Directory substitution variable.</p>
<p>The Tree section takes a scope tag which sets the $(DIST) variable and defines the root of the tree (the path is prefixed by ArchiveDir). Typically this is a setting such as dists/trixie.</p>
<p>All of the settings defined in the TreeDefault section can be used in a Tree section as well as three new variables.</p>
<p>When processing a Tree section <b>apt-ftparchive</b> performs an operation similar to:</p>
 <pre>for i in Sections do 
   for j in Architectures do
      Generate for DIST=scope SECTION=i ARCH=j
     </pre> 
<p><b>Sections</b></p>
<p>This is a space separated list of sections which appear under the distribution; typically this is something like main contrib non-free non-free-firmware</p>
<p><b>Architectures</b></p>
<p>This is a space separated list of all the architectures that appear under search section. The special architecture 'source' is used to indicate that this tree has a source archive. The architecture 'all' signals that architecture specific files like Packages should not include information about architecture all packages in all files as they will be available in a dedicated file.</p>
<p><b>LongDescription</b></p>
<p>Specifies whether long descriptions should be included in the Packages file or split out into a master Translation-en file.</p>
<p><b>BinOverride</b></p>
<p>Sets the binary override file. The override file contains section, priority and maintainer address information.</p>
<p><b>SrcOverride</b></p>
<p>Sets the source override file. The override file contains section information.</p>
<p><b>ExtraOverride</b></p>
<p>Sets the binary extra override file.</p>
<p><b>SrcExtraOverride</b></p>
<p>Sets the source extra override file.</p> <h3>BinDirectory Section</h3>
<p>The bindirectory section defines a binary directory tree with no special structure. The scope tag specifies the location of the binary directory and the settings are similar to the Tree section with no substitution variables or SectionArchitecture settings.</p>
<p><b>Packages</b></p>
<p>Sets the Packages file output.</p>
<p><b>Sources</b></p>
<p>Sets the Sources file output. At least one of Packages or Sources is required.</p>
<p><b>Contents</b></p>
<p>Sets the Contents file output (optional).</p>
<p><b>BinOverride</b></p>
<p>Sets the binary override file.</p>
<p><b>SrcOverride</b></p>
<p>Sets the source override file.</p>
<p><b>ExtraOverride</b></p>
<p>Sets the binary extra override file.</p>
<p><b>SrcExtraOverride</b></p>
<p>Sets the source extra override file.</p>
<p><b>BinCacheDB</b></p>
<p>Sets the cache DB.</p>
<p><b>PathPrefix</b></p>
<p>Appends a path to all the output paths.</p>
<p><b>FileList</b>, <b>SourceFileList</b></p>
<p>Specifies the file list file.</p> <h2>THE BINARY OVERRIDE FILE</h2>
<p>The binary override file is fully compatible with <b><a href="/docs/linux/man/1-dpkg-scanpackages/">dpkg-scanpackages</a></b>(1). It contains four fields separated by spaces. The first field is the package name, the second is the priority to force that package to, the third is the section to force that package to and the final field is the maintainer permutation field.</p>
<p>The general form of the maintainer field is:</p>
 <pre>old [// oldn]* =&gt; new</pre> <p>or simply,</p>
 <pre>new</pre> <p>The first form allows a double-slash separated list of old email addresses to be specified. If any of those are found then new is substituted for the maintainer field. The second form unconditionally substitutes the maintainer field.</p> <h2>THE SOURCE OVERRIDE FILE</h2>
<p>The source override file is fully compatible with <b><a href="/docs/linux/man/1-dpkg-scansources/">dpkg-scansources</a></b>(1). It contains two fields separated by spaces. The first field is the source package name, the second is the section to assign it.</p> <h2>THE EXTRA OVERRIDE FILE</h2>
<p>The extra override file allows any arbitrary tag to be added or replaced in the output. It has three columns, the first is the package, the second is the tag and the remainder of the line is the new value.</p> <h2>OPTIONS</h2>
<p>All command line options may be set using the configuration file, the descriptions indicate the configuration option to set. For boolean options you can override the config file by using something like <b>-f-</b>,<b>--no-f</b>, <b>-f=no</b> or several other variations.</p>
<p><b>--md5</b>, <b>--sha1</b>, <b>--sha256</b>, <b>--sha512</b></p>
<p>Generate the given checksum. These options default to on, when turned off the generated index files will not have the checksum fields where possible. Configuration Items: APT::FTPArchive::<i>Checksum</i> and APT::FTPArchive::<i>Index</i>::<i>Checksum</i> where <i>Index</i> can be Packages, Sources or Release and <i>Checksum</i> can be MD5, SHA1, SHA256 or SHA512.</p>
<p><b>-d</b>, <b>--db</b></p>
<p>Use a binary caching DB. This has no effect on the generate command. Configuration Item: APT::FTPArchive::DB.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet; produces output suitable for logging, omitting progress indicators. More q's will produce more quiet up to a maximum of 2. You can also use <b>-q=#</b> to set the quiet level, overriding the configuration file. Configuration Item: quiet.</p>
<p><b>--delink</b></p>
<p>Perform Delinking. If the External-Links setting is used then this option actually enables delinking of the files. It defaults to on and can be turned off with <b>--no-delink</b>. Configuration Item: APT::FTPArchive::DeLinkAct.</p>
<p><b>--contents</b></p>
<p>Perform contents generation. When this option is set and package indexes are being generated with a cache DB then the file listing will also be extracted and stored in the DB for later use. When using the generate command this option also allows the creation of any Contents files. The default is on. Configuration Item: APT::FTPArchive::Contents.</p>
<p><b>-s</b>, <b>--source-override</b></p>
<p>Select the source override file to use with the sources command. Configuration Item: APT::FTPArchive::SourceOverride.</p>
<p><b>--readonly</b></p>
<p>Make the caching databases read only. Configuration Item: APT::FTPArchive::ReadOnlyDB.</p>
<p><b>-a</b>, <b>--arch</b></p>
<p>Accept in the packages and contents commands only package files matching *_arch.deb or *_all.deb instead of all package files in the given path. Configuration Item: APT::FTPArchive::Architecture.</p>
<p><b>APT::FTPArchive::AlwaysStat</b></p>
<p><b><a href="/docs/linux/man/1-apt-ftparchive/">apt-ftparchive</a></b>(1) caches as much as possible of metadata in a cachedb. If packages are recompiled and/or republished with the same version again, this will lead to problems as the now outdated cached metadata like size and checksums will be used. With this option enabled this will no longer happen as it will be checked if the file was changed. Note that this option is set to &quot;false&quot; by default as it is not recommend to upload multiple versions/builds of a package with the same version number, so in theory nobody will have these problems and therefore all these extra checks are useless.</p>
<p><b>APT::FTPArchive::LongDescription</b></p>
<p>This configuration option defaults to &quot;true&quot; and should only be set to &quot;false&quot; if the Archive generated with <b><a href="/docs/linux/man/1-apt-ftparchive/">apt-ftparchive</a></b>(1) also provides Translation files. Note that the Translation-en master file can only be created in the generate command.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show a short usage summary.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show the program version.</p>
<p><b>--audit</b></p>
<p>Show audit (and notice) messages. This overrides the quiet option, but only for notice messages, not progress ones.</p>
<p><b>-c</b>, <b>--config-file</b></p>
<p>Configuration File; Specify a configuration file to use. The program will read the default configuration file and then this configuration file. If configuration settings need to be set before the default configuration files are parsed specify a file with the <b>APT_CONFIG</b> environment variable. See <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for syntax information.</p>
<p><b>-o</b>, <b>--option</b></p>
<p>Set a Configuration Option; This will set an arbitrary configuration option. The syntax is <b>-o Foo::Bar=bar</b>. <b>-o</b> and <b>--option</b> can be used multiple times to set different options.</p>
<p><b>--cli-version</b></p>
<p>Requests a specific CLI version. This is a pattern that takes a MAJOR.MINOR version. You may omit the MINOR version, in which case the latest supported minor level will be used.</p><p>Version tracks are presented as follows: The version 3.2 has equivalent versions 0.32, 1.22, and 2.12, implementing new features for their specified major versions.</p>
<p>A special case is the X.9 version pattern: A version like 2.9 is followed by 3.0, but 2.10 follows directly on 2.8; given that we use odd version numbers as development series (2.9 is the 3.0 development series).</p>
<p>This feature has been introduced in APT 3.1.10, and replaces the binary-specific configuration. You may use the <b>APT::Version</b> to similar effect on older binaries, for example, use <b>-o APT::Version=2</b> to make <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) behave like the 2.x series.</p>
<p>The default value is the current APT version for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and 0.(10 * major + minor) for the classic commands. The 0.X series is soft-deprecated and the other commands will roll over to the 2.x series in the future.</p> <p><b>--no-color</b>, <b>--color</b></p>
<p>Turn colors on or off. Colors are on by default on supported terminals for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and can also be disabled using the <b>NO_COLOR</b> or <b>APT_NO_COLOR</b> environment variables, or further configured by the <b>APT::Color</b> configuration option and scope, see <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for information on that.</p> <h2>EXAMPLES</h2>
<p>To create a compressed Packages file for a directory containing binary packages (.deb):</p>
 <pre><b>apt-ftparchive</b> packages <i>directory</i> | <b>gzip</b> &gt; Packages.gz</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5)</p> <h2>DIAGNOSTICS</h2>
<p><b>apt-ftparchive</b> returns zero on normal operation, decimal 100 on error.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHORS</h2>
<p><b>Jason Gunthorpe</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
