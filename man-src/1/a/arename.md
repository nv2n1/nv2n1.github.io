---
title: "arename(1)"
name: "arename"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arename/"
description: "arename – automatically rename audio files by tagging information"
---

<p>arename – automatically rename audio files by tagging information</p> <h2>SYNOPSIS</h2>
<pre><code>arename [OPTION(s)] FILE(s)...</code></pre><h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt><b>--ambiguous-use-first</b></dt> 
<dd>Sets the <i>ambiguoususefirst</i> option. See below for details.</dd> 
<dt><b>--compare-versions</b></dt> 
<dd>Prints the version of the arename script and the version of the Perl module, that contains most of the code. These versions should be the same. If not, that would indicate a possibly broken installation.</dd> 
<dt><b>--copy</b> (short option: <b>-c</b>)</dt> 
<dd>Copy files instead of renaming (moving). This can be useful to copy tracks from your audio archive to a portable device for example.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging output. This actually sets `<i>verbosity</i>' to 10000. This output option will cause very noisy output. You probably want something less verbose, like `<i>--verbosity 20</i>'.</dd> 
<dt><b>--disable-hooks</b> (short option: <b>-H</b>)</dt> 
<dd>Do not make use of hooks of any sort (neither global nor local ones).</dd> 
<dt><b>--disable-profiles</b> (short option: <b>-N</b>)</dt> 
<dd>Do <i>not</i> use configuration profiles (see below). Overwrites the <b>useprofiles</b> setting.</dd> 
<dt><b>--dryrun</b> (short option: <b>-d</b>)</dt> 
<dd>Go into dryrun mode. This means, that no action will be taken. <b>arename</b> will print what it would do, if called without <i>-d</i>.</dd> 
<dt><b>--enable-hooks</b></dt> 
<dd>Explicitly enable hooks.</dd> 
<dt><b>--force</b> (short option: <b>-f</b>)</dt> 
<dd>Overwrite files if needed.</dd> 
<dt><b>--help</b> (short option: <b>-h</b>)</dt> 
<dd>Display a short help text.</dd> 
<dt><b>--list-cfg</b> (short option: <b>-L</b>)</dt> 
<dd>List the current configuration in the actual configuration format.</dd> 
<dt><b>--list-file-types</b></dt> 
<dd>Lists all file types currently supported by <b>arename</b>, one type per line.</dd> 
<dt><b>--list-exts-for-type</b> &lt;type[,type[,...]]&gt;</dt> 
<dd>Lists all extensions recognised file name extsionsion for type <b>&lt;type&gt;</b>, one extension per line. If a list of types is given as a comma-separated list, extensions for all listed types are listed.</dd> 
<dt><b>--list-profiles</b> (short option: <b>-S</b>)</dt> 
<dd>Print a list of profile names defined in the active configuration. (This is primarily used by the zsh completion for the <i>--profile</i> option.)</dd> 
<dt><b>--read-local</b> (short option: <b>-l</b>)</dt> 
<dd>Read a local config file (./.arename.local). Overwrites the <b>uselocalrc</b> configuration setting.</dd> 
<dt><b>--stdin</b> (short option: <b>-s</b>)</dt> 
<dd>Read filenames from stdin after processing files given on the command line. It reads one file name per line, which means that file names containing newlines are not supported.</dd> 
<dt><b>--version</b> (short option: <b>-V</b>)</dt> 
<dd>Display version information.</dd> 
<dt><b>--verbosity</b> &lt;integer-value&gt;</dt> 
<dd>Sets the `<i>verbosity</i>' setting to `<i>integer-value</i>'.</dd> 
<dt><b>--suppress-skips</b> (short option: <b>-Q</b>)</dt> 
<dd>When a file is skipped, because its name would not change, this option will cause <b>arename</b> to suppress any output. This sets the `suppress_skips' option. <p>Note that if the `<i>verbosity</i>' setting is at a high enough level, you may still get messages about the file being processed in the first place.</p> </dd> 
<dt><b>--rc</b> &lt;file&gt;</dt> 
<dd>Read <i>file</i> instead of ~/.arenamerc.</dd> 
<dt><b>--post-rc</b> &lt;file&gt;</dt> 
<dd>Read <i>file</i> <b>after</b> ~/.arenamerc and <b>before</b> ./.arename.local.</dd> 
<dt><b>--prefix</b> &lt;prefix&gt; (short option: <b>-p</b>)</dt> 
<dd>Define a prefix for destination files.</dd> 
<dt><b>--profile</b> &lt;profile(s),...&gt; (short option: <b>-P</b>)</dt> 
<dd>Define a list of one or more profiles to use forcibly, no matter if they would be activated normally or not.</dd> 
<dt><b>--compilation-template</b> &lt;template&gt; (short option: <b>-T</b>)</dt> 
<dd>Define a template, that will be used for files that contain a compilation tag.</dd> 
<dt><b>--template</b> &lt;template&gt; (short option: <b>-t</b>)</dt> 
<dd>Define a generic template (for all files that do <i>not</i> contain a compilation tag).</dd> 
<dt><b>--userset</b> &lt;<i>variable</i>=<i>value</i>&gt; (short option: <b>-u</b>)</dt> 
<dd>Set a user defined variable to a given value (see &quot;User defined variables&quot; below).</dd> 
<dt><i>FILE(s)...</i></dt> 
<dd>Input files, that are subject for renaming.</dd>
</dl>
<p>A word about option name stability: With <i>arename version 3.0</i> we are now using Getopt::Long for parsing command lines options. That change was made, because the meaningful single letter options where used up. Every option is available via a <i>--long-option</i>. <b>That interface will remain stable</b>. If changes to the <i>--long-option</i> interface are done, that will happen with an appropriate deprecation phase, so users can adjust. So, if you want to use <b>arename</b> in scripts, those are the options you should use. There are currently no plans of removing or changing any further short options, but there are no guarantees. If it is indeed better to change a short option, we will do so.</p>
<p>A list of options that changed from <b>arename</b> <i>3.x</i> to <i>4.0</i> can be found in the project's CHANGES file and general advice about incompatible changes from major version to major version are documented in the UPGRADING file.</p> <h3>Deprecated Command Line Options</h3>
<p>The following options are deprecated and will be removed in a later version of <b>arename</b>.</p>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>This option is a short hand for &quot;--verbosity 10&quot;.</dd> 
<dt><b>--uber-quiet</b></dt> 
<dd>This option is a short hand for &quot;--verbosity 5&quot;.</dd> 
<dt><b>--verbose</b></dt> 
<dd>This is a short hand for &quot;--verbosity 20&quot;.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>arename</b> is a tool that is able to rename audio files by looking at a file's tagging information. It uses this information to assemble a consistent destination file name. The user can define the format of the destination filename by the use of template strings.</p>
<p>Templates can be defined in the &quot;Configuration files&quot;, by the <i>template</i> and <i>comp_template</i> settings (See &quot;SETTINGS&quot; below).</p>
<p>By default, <b>arename</b> will refuse to overwrite destination files, if the file in question already exists. You can force overwriting by supplying the <b>--force</b> option.</p>
<p>In order to see what would happen instead of actually modifying files, you can use the <b>--dryrun</b> option. This way you can avoid problems, that would occur if the situation (e.g. the information in the files or your configuration) is not exactly as you expected it.</p> <h3>Supported file formats</h3>
<p>Since version 4.0, <b>arename</b> supports a lot more file formats than it used to (version 3.0 only supported <i>.mp3</i>, <i>.ogg</i> and <i>.flac</i> files). Thanks to Audio::Scan, we now support a much wider range of file types, of which most may exist using different file name extensions (e.g. <i>*.ogg</i> and <i>*.oga</i> are both of the type <i>ogg</i>).</p>
<p>You may use the `<i>--list-file-types</i>' and `<i>--list-ext-for-type</i>' options to find out which file type is mapped to which file name extensions.</p>
<p>If you would like support for another file type in <b>arename</b>, you will have to persuade the Audio::Scan developers to extend their module with said feature. Adding support for it in <b>arename</b> after that should be trivial.</p>
<p>To give you an idea, arename (in connection with Audio::Scan <b>0.85</b>) lets you rename <i>mp3</i>, <i>mp4</i>, <i>aac</i>, <i>ogg</i>, <i>flac</i>, <i>asf</i>, <i>musepack</i>, <i>monkey audio</i>, <i>wav</i> (this type also supports <i>aiff</i>) and <i>wavpack</i> files.</p> <h3>Inputting a *lot* of files</h3>
<p><b>arename</b> can be used to keep the file names of whole audio archives in sync. However, that means that you will have to tell the script the location of many files, thousands maybe.</p>
<p>In order to do that you will face the problem, that on most UNIX-like systems, the length of the argument list for external programs is limited (recent Linux versions, as an exception, do not have that limitation anymore).</p>
<p>So, even if your shell can do recursive globbing like ksh or zsh, this will most likely get you into trouble (for more than just a few files):</p>

<pre>  % arename -d **/*.mp3
</pre>
<p>There are several ways to overcome that limitation, of course.</p>
<p>The first solution is to use <b>find</b> in connection with <b>arename</b>'s <i>-s</i> option:</p>

<pre>  % find . -name &quot;*.mp3&quot; -print | arename -d -s
</pre>
<p>This will break for file names that contain newlines, because <i>--stdin</i> will read one file name per line from the standard input stream.</p>
<p>Another way of using <b>find</b> to deal with this problem is to use find's <i>-exec</i> option:</p>

<pre>  % find . -name &quot;*.mp3&quot; -exec arename -d '{}' '+'
</pre>
<p>This will work for every possible file name. No matter if it has spaces or newlines in it. The <i>+</i> at the end of the call causes find to call the external program (<b>arename</b> in this case) with as many arguments as possible, without exceeding the limit. This requires a POSIXly correct find. GNU find for instance, did not support the <i>+</i> way for a long time. If you are stuck with an old version, you can exchange the <i>+</i> with a <i>;</i> (note, that a semicolon <b>must</b> be quoted in any case), or use the xargs tool instead.</p>
<p>A last solution for zsh users would be zargs (which requires 'autoload zargs' in your zsh configuration):</p>

<pre>  % zargs -- **/*.mp3 -- arename -d
</pre> <h2>GENERAL USAGE</h2>
<p>When you are first confronted with <b>arename</b> and you try to get started with the documentation you might argue, that a 1000+ lines manual, that is not filled with too many examples is hardly starter-friendly.</p>
<p>Therefore, this section was introduced to give you the bare minimum of information in order to use the program without going through too much fuzz.</p>
<p>If you are really afraid of documentation, you could of course just read the output of the <i>--help</i> option and see which options to provide in order to get what you want. Then again, you will soon be pissed by the weird default values <b>arename</b> uses.</p>
<p>You will probably want other templates. After all, the ability to have these expanded strings is one of the points to use <b>arename</b> in the first place. They are described in the TEMPLATE section; and reading that section is the minimum effort you will want to go through.</p>
<p>After that, you can open the file <i>~/.arenamerc</i> in your favourite text editor and resemble the following text (and presumably change the few values in there to your liking):</p>

<pre>  # now you certainly want your own templates, so define them here
  # one for your normal files
  template &amp;artist - &amp;album - &amp;tracknumber. &amp;tracktitle
  # and another one for files that orignate from compilations
  comp_template va - &amp;album - &amp;tracknumber. &amp;artist - &amp;tracktitle
</pre>
<p>If you want more automation or more customization, you will not get around reading the manual below. If you need to solve special problems, the &quot;HOOKS&quot; part even further below is for you.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>ARENAME_LOAD_QUIET</b></dt> 
<dd>When set to <i>1</i>, <b>arename</b> will not output any startup messages; not while reading the configuration or hook files, nor will <b>arename</b> emit messages about whether it is in copy mode or on a dry-run or similar. <p>However, if warnings or errors are encoutered while loading the configuration, those messages are still emitted, of course.</p> <p>Any other value but <i>1</i> - and that includes ARENAME_LOAD_QUIET being absent from the environment - will cause <b>arename</b> to start up in its normal manner.</p> </dd> 
<dt><b>ARENAME_SUPPRESS_COLOURS</b></dt> 
<dd>When set to <i>1</i> (and only 1 - <b>arename</b> will ignore any other setting), arename will turn off its output colourations. As of version 4.0, <b>arename</b> uses Term::ANSIColor to produce output, that features terminal colours.</dd>
</dl> <h2>FILES</h2>
<p><b>arename</b>'s behaviour can be altered by a number of files it reads when starting up.</p>
<p>Normal configuration tasks are done in (how convenient) &quot;Configuration files&quot;, described below.</p>
<p>If you need more control, or want to solve special problems you are having, you can do so by supplying Perl code in &quot;Hook definition files&quot;.</p>
<p><b>arename</b> can be configured to read configuration files as well as hook definition files from the current working directory. This feature is disabled by default, because they can be a security issue on multiuser systems.</p>
<p>There are no such things as system wide configuration files in <b>arename</b>.</p>
<p>For all setup files <b>arename</b> tries to find (except for the local ones) four different locations are tried. If the <i>$XDG_CONFIG_HOME</i><i>/arename</i> directory exists, <b>all</b> files are expected to be there. If that directory does not exist, <i>~/etc/arename/</i> and if that is not there <i>~/.arename</i> are are tried instead. If those directories could not be found either, <b>arename</b> will try to find the file it is looking for directly in the user's home directory.</p>
<p>The default for <i>$XDG_CONFIG_HOME</i><i></i> is <i>~/.config</i>.</p>
<p>The first setup directory we find always wins. <b>arename</b> does not consider more than one setup directory.</p>
<p>If, for example, <i>~/etc/arename/</i> exists and we are looking for the normal configuration file (see below), but <i>~/etc/arename/rc</i> could not be found, we do <b>not</b> try to find it in <i>~/.arename/</i> or the user's home directory.</p> <h3>Configuration files</h3>
<p><b>arename</b> uses up to three configuration files. As for most programs, the script will try to read a configuration file, that is located in the user's <i>home directory</i>. In addition to that, it will try to load <i>local</i> configuration files, if it finds appropriately named files in the <i>current directory</i> (and the <i>uselocalrc</i> feature is enabled):</p>
<dl> 
<dt><b>$XDG_CONFIG_HOME</b><b>/arename/rc</b></dt> 
 
<dt><b>~/etc/arename/rc</b></dt> 
 
<dt><b>~/.arename/rc</b></dt> 
 
<dt><b>~/.arenamerc</b></dt> 
<dd>per-user normal configuration file.</dd> 
<dt><b>./.arename.local</b></dt> 
<dd>per-directory local configuration file (only read if <i>uselocalrc</i> is set or the <i>--read-local</i> option is given on the command line).</dd>
</dl>
<p>The per-user normal configuration file can be substituted by another file, if specified via the <i>--rc</i> option.</p>
<p>Last but not least, you can specify an intermediate configuration file, that is read in between the normal and the per-directory file, via the <i>--post-rc</i> option.</p>
<p><i>File format</i></p>
<p>The format of the aforementioned files is pretty simple. It is parsed line by line. Empty lines, lines only containing whitespace and lines, whose first non whitespace character is a hash character (<i>#</i>) are ignored.</p>
<p>There are two different types of settings: boolean and scalar settings.</p>
<p>Booleans can be set like this:</p>

<pre>  &lt;setting&gt; [true|false]
</pre>
<p>If the value is omitted, <i>true</i> is assumed. <i>true</i> and <i>false</i> are recognized case insensitively, and a value of <i>1</i> is synonymous to <i>true</i>, as is <i>0</i> to <i>false</i>.</p>
<p>Scalar settings are done in a very similar way:</p>

<pre>  &lt;setting&gt; &lt;value&gt;
</pre>
<p>If the value is omitted, string values will be set to an empty string and numeric values will be set to zero.</p>
<p>In both cases, setting and value are separated by one or more whitespace characters. The value will be the rest of the line (all of it, including trailing whitespace).</p>
<p>If the value part starts with a backslash, that backslash is left out of the value. That makes it possible to define templates with leading whitespace.</p>
<p>If a line contains only a string within square brackets, that string is the start of a section. Section names are matches for starts of file names. That means, the settings following such a section definition will only applied for input file names that start with the same string as the section name. Where file name means the string, handed over to <b>arename</b>. The string <i>~/</i> at the beginning of a section name is expanded to the user's home directory.</p>
<p>You may start as many sections as you would like.</p>
<p>A section named <i>/foo/bar/</i> supersedes a section named <i>/foo/</i> for a file named <i>/foo/bar/baz.ogg</i>. So, the longest match wins.</p>
<p>Another possible configuration file entry is a user variable, which is defined via the <b>set</b> command. These settings are very different from the normal settings. Therefore, they are defined in a different way. That way is described in the &quot;User defined variables&quot; subsection below.</p>
<p>Last but not least, you may define so called profiles, see below.</p>
<p><i>Configuration profiles</i></p>
<p>Profiles are a very flexible and context sensitive way of using multiple configuration files at once. With profiles, local configuration files (and local hook definition files) can be substituted in a secure way; even on multi-user systems.</p>
<p>Reading local files (configs and hook-files) is still supported for backwards compatibility (see <i>uselocalrc</i> and <i>uselocalhooks</i> options). However, you are strongly encouraged to use profiles whenever you can.</p>
<p>As normal configuration files and global hook-files, profile-related files are searched in one of the setup directories described above. They are using the following naming conventions:</p>
<dl> 
<dt><b>$XDG_CONFIG_HOME</b><b>/arename/profile.PROFILENAME</b></dt> 
 
<dt><b>~/etc/arename/profile.PROFILENAME</b></dt> 
 
<dt><b>~/.arename/profile.PROFILENAME</b></dt> 
 
<dt><b>~/.arename.PROFILENAME</b></dt> 
<dd>Profile related configuration files; read if <i>PROFILENAME</i> is active. <p>They are read after a intermediate config file defined by <i>--post-rc</i> and a local config file (if enabled).</p> </dd> 
<dt><b>$XDG_CONFIG_HOME</b><b>/arename/profile.PROFILENAME.hooks</b></dt> 
 
<dt><b>~/etc/arename/profile.PROFILENAME.hooks</b></dt> 
 
<dt><b>~/.arename/profile.PROFILENAME.hooks</b></dt> 
 
<dt><b>~/.arename.PROFILENAME.hooks</b></dt> 
<dd>Profile related &quot;Hook definition files&quot; (see below for details); read if <i>PROFILENAME</i> is active. <p>These files are read, between global and local hook-definition files.</p> </dd>
</dl>
<p>In order to define profiles, you need to use the <i>profile</i> keyword:</p>

<pre>  profile &lt;name&gt; &lt;pattern&gt;
</pre>
<p>Where <i>name</i> is a string, that is used in the place of <b>PROFILENAME</b> in the file location lists above. This name may contain of the following character range: <b>a-zA-Z0-9_-</b></p>
<p><i>pattern</i> is part of a Perl regex pattern (see <i>perlreref</i> and <i>perlretut</i> manpages). The pattern will be anchored at the beginning and is open at the end, somewhat like this pseudocode:</p>

<pre>  if ($working_directory =~ m/^PATTERN/) { use_this_profile(); }
</pre>
<p>Example:</p>

<pre>  profile music /mnt/audio/music/
</pre>
<p>Will cause the profile <i>music</i> to be active when the working directory is <i>/mnt/audio/music/</i> or below. So, do not be afraid. You can use profiles without understanding regular expressions.</p>
<p>Like many other values in <b>arename</b>'s configuration, a leading backslash of a pattern will be ignored to allow patterns, that start in white spaces. Furthermore, if a pattern starts in <i>~/</i>, that string is replaced by the user's home directory.</p>
<p>You may add as many patterns to a profile name, as you want:</p>

<pre>  profile music /mnt/audio/music/
  profile music /mnt/extern/audio/music/
</pre>
<p>The above activates the <i>music</i> profile in <i>/mnt/audio/music/</i> and <i>/mnt/extern/audio/music/</i>, for example.</p>
<p>More than one profile can be activated at the same time. If that is true, the according configuration files are read in lexical order.</p>
<p><i>Sections versus Profiles</i></p>
<p>Since <b>arename</b> provides two context sensitive configuration facilities, you might ask yourself when to use which, when you are confronted with both for the first time.</p>
<p>First of all, <i>profiles</i> are more powerful. They may even introduce new hooks for <b>arename</b> to use. But that is not the conceptual difference between the two.</p>
<p><i>sections</i> are sets of configuration settings, that are considered for <b>each and every</b> input file and they are <b>only</b> enabled for input files, whose name matches the section name.</p>
<p><i>profiles</i> on the other hand are sets of configuration and hook-definition files, whose inclusion in the current <b>arename</b> run is decided at the <b>beginning</b> of the program's execution (not for every input file) - namely, if the name of the current working directory matches one of the profile's patterns.</p>
<p>That means, that if you need to introduce slight configuration changes based on an <b>input file's name</b> you want to use a <i>section</i>.</p>
<p>If you need to make broader configuration changes, considering the name of the <b>current working directory</b>, <i>profiles</i> are the way to go.</p>
<p>Of course, profile configuration files may introduce new sections, too.</p> <h3>Configuration file example</h3>
<pre>  # switch on verbosity
  verbosity 20
  # canonicalize file names before working with them
  canonicalize
  # the author is crazy! use a sane template by default. :-)
  template &amp;artist - &amp;album (&amp;year) - &amp;tracknumber. &amp;tracktitle
  # activate the 'music' profile below /mnt/audio/music/.
  profile music /mnt/audio/music/
  # force files from /foo/bar/ to stay below that directory
  [/foo/bar/]
  prefix /foo/bar
</pre> <h3>Hook definition files</h3>
<dl> 
<dt><b>$XDG_CONFIG_HOME</b><b>/arename/hooks</b></dt> 
 
<dt><b>~/etc/arename/hooks</b></dt> 
 
<dt><b>~/.arename/hooks</b></dt> 
 
<dt><b>~/.arename.hooks</b></dt> 
<dd>Defines global hooks, that are in effect in every directory if the <i>usehooks</i> option is set to <b>true</b>.</dd> 
<dt><b>./.arename.hooks.local</b></dt> 
<dd>This allows you to define special hooks, that will only be applied for processes that run in the directory the local file is found (and if the <i>uselocalhooks</i> option is set to <b>true</b>).</dd>
</dl>
<p>For details about hooks in <b>arename</b>, see &quot;HOOKS&quot; below.</p> <h2>SETTINGS</h2>
<p>The following settings are supported in all configuration files.</p>
<p>Not all of them are usable in <i>sections</i>. The ones you can use in sections are: All <i>default_*</i> options, <i>force</i>, <i>prefix</i>, <i>sepreplace</i>, <i>tnpad</i>, <i>comp_template</i> and <i>template</i>.</p>
<dl> 
<dt><b>ambiguoususefirst</b></dt> 
<dd>Some tag types support setting the sametag multiple times. The scanning backends before arename 4.0 did not support such tags. When this option is set to <i>false</i> (default), arename gives up when it encounters such tags. <p>When set to <i>true</i>, arename just uses the first value it encounters.</p> <p>For maximum control over how tags with ambiguous values are handled, you may use the `<i>ambiguoustag</i>' hook. (default: <i>false</i>)</p> </dd> 
<dt><b>canonicalize</b></dt> 
<dd>If set, a given file name will be transformed to its cleaned up absolute path. You may want to set this, if you are using sections in the configuration. If you do not use sections, all this will give you is a performance penalty. (default value: <i>false</i>)</dd> 
<dt><b>checkprofilerc</b></dt> 
<dd>If set, <b>arename</b> will check if there is a configuration file for a profile as soon as it reads a profile definition in the setup and <b>only</b> consider the profile if it found the according config file. Profiles without config file will cause a warning if this is set, which may cause the <i>dryrun</i> option to be set if the <i>warningsautodryrun</i> option is set. <p>If unset, profiles without config file will not cause warnings. You will see messages about missing configuration files, if a profile without config file is active. (default: <i>true</i>)</p> </dd> 
<dt><b>checktemplatesinitially</b></dt> 
<dd>If set, <b>arename</b> will inspect all <i>template</i> and <i>comp_template</i> settings for possible problems. Unsetting this option probably only makes sense, if you are working with templates within hooks and know what you are doing. Normal users will most likely want to stick with the default. (default: <i>on</i>)</dd> 
<dt><b>comp_template</b></dt> 
<dd>Defines a template to use with files that provide a compilation tag (for 'various artist' CDs, for example). This setting can still be overwritten by the <b>--compilation-template</b> command line option. (default value: <i>va/&amp;album/&amp;tracknumber - &amp;artist - &amp;tracktitle</i>)</dd> 
<dt><b>default_*</b></dt> 
<dd>default_artist, default_album, default_compilation, default_genre, default_tracknumber, default_tracktitle, default_year <p>Defines a default value, for the given tag in files, that lack this information. (default value: <i>undefined</i>)</p> </dd> 
<dt><b>hookerrfatal</b></dt> 
<dd>If this is set to false, arename will continue execution even if reading, parsing or compiling a hooks file failed. (default value: <i>false</i>)</dd> 
<dt><b>prefix</b></dt> 
<dd>Defines a prefix for destination files. Setting this to '/foo/bar' results in destination files named '/foo/bar/Expanded Template.ogg' <p>This setting can still be overwritten by the <b>--profile</b> command line option. (default value: <i>.</i>)</p> </dd> 
<dt><b>sepreplace</b></dt> 
<dd>Tagging information strings may contain slashes, which is a pretty bad idea on most file systems. Therefore, you can define a string, that replaces slashes with the value of this setting. (default value: <i>_</i>)</dd> 
<dt><b>suppress_skips</b></dt> 
<dd>Like the `<i>--suppress-skips</i>' command line option, this disables messages for files that <b>arename</b> will skip because the file name would not change.</dd> 
<dt><b>template</b></dt> 
<dd>Defines a template to use with files that do not provide a compilation tag (or where the compilation tag and the artist tag are exactly the same). This setting can be overwritten by the <b>--compilation-template</b> command line option. (default value: <i>&amp;artist[1]/&amp;artist/&amp;album/&amp;tracknumber - &amp;tracktitle</i>)</dd> 
<dt><b>template_aliases</b></dt> 
<dd>If this option is set, <b>arename</b> allows the use of abbreviated taq names in <i>template</i> and <i>comp_template</i>. See &quot;Available expression identifiers&quot; below for details. (default value: <i>off</i>)</dd> 
<dt><b>tnpad</b></dt> 
<dd>This defines the width, to which the track number field is padded with zeros on the left. Setting this to zero disables padding. (default value: <i>2</i>)</dd> 
<dt><b>usehooks</b></dt> 
<dd>If set to true, use hooks defined in <b>~/.arename.hooks</b>. (default value: <i>true</i>)</dd> 
<dt><b>uselocalhooks</b></dt> 
<dd>If set to true, use hooks defined in <b>./.arename.hooks.local</b>. (default value: <i>false</i>)</dd> 
<dt><b>uselocalrc</b></dt> 
<dd>If set to true, read a local configuration file (<b>./.arename.local</b>), if it exists. (default value: <i>false</i>)</dd> 
<dt><b>useprofiles</b></dt> 
<dd>If set to true, configuration profiles will be used. If false, they are not. (default value: <i>true</i>)</dd> 
<dt><b>usetypeasextension</b></dt> 
<dd>One file type may be used for different file name extensions. For example, files matching <i>*.ogg</i> and <i>*.oga</i> will both be handled as type <i>ogg</i> in Audio::Scan (the information gathering backend, <b>arename</b> is using since version 4.0). <p>When this option is set to <i>true</i>, a file matching <i>*.oga</i> would be renamed using <i>.ogg</i> as the extension, since its type is <i>ogg</i>. Otherwise, the original extension is left untouched. (default: <i>true</i>)</p> </dd> 
<dt><b>verbosity</b></dt> 
<dd>Integer option, that sets the verbosity of <i>arename</i>'s output. The default value is `<i>10</i>'. The `<i>--verbosity</i>' option may be used to override this setting.</dd> 
<dt><b>warningsautodryrun</b></dt> 
<dd>Switches on the <i>dryrun</i> option (if not enabled already), as soon as the configuration file parser encounters non-fatal warnings. This option was introduced to avoid destructive behaviour due to incorrect lines in any of the configuration files. (default value: <i>true</i>)</dd>
</dl> <h3>Deprecated Settings</h3>
<dl> 
<dt><b>verbose</b></dt> 
<dd>This setting has no effect and will be removed in a later version. Use an appropriate `<i>verbosity</i>' setting instead.</dd> 
<dt><b>quiet</b></dt> 
<dd>This setting has no effect and will be removed in a later version. Use an appropriate `<i>verbosity</i>' setting instead.</dd> 
<dt><b>quiet_skip</b></dt> 
<dd>This setting has no effect and will be removed in a later version. Use an appropriate `<i>verbosity</i>' setting instead.</dd> 
<dt><b>debug</b></dt> 
<dd>This setting has no effect and will be removed in a later version. Use an appropriate `<i>verbosity</i>' setting instead.</dd>
</dl> <h3>User defined variables</h3>
<p>You can use the <b>set</b> command in arenamerc files. This way the user can define his own variables. The namespace is separate from <b>arename</b>'s normal settings. (That means, you cannot, for example, overwrite the internal <i>template</i> variable with this command.)</p>
<p>The sytnax is quite simple (and <b>different</b> to normal settings on purpose!):</p>
<p><b>set</b> <i>varname</i> = <i>value</i></p>
<p>There may be an arbitrary amount of whitespace around the equal sign (including no whitespace at all). If you want to have a value that starts in a whitespace character, you may start the value with a backslash character (just like with the normal settings, a leading backslash is always ignored).</p>
<p>You may also set user defined variables on the command line by using the <i>--userset</i> option:</p>

<pre>  % arename --userset variable0=value
  % arename -u variable0=value
</pre>
<p>User defined variables are useful to make hooks configurable (see &quot;HOOKS&quot; below). Starting with version 4 of <b>arename</b>, user defined variables may also be defined within sections, which (just like normal option) makes them applicable only if said section is used for a given file.</p> <h2>TEMPLATE FORMAT</h2>
<p><b>arename</b>'s templates are fairly easy to understand, but powerful.</p>
<p>At simplest, a template is just a fixed character string. However, that would not be exactly useful, because then every file you would ever want to rename would be getting the exact same name. That is why <b>arename</b> is able to expand certain expressions with information gathered from the file's tagging information.</p>
<p>An expression basically looks like one of the following forms:</p>
<dl> 
<dt><b>&amp;</b><i>identifier</i></dt> 
<dd>This is the `<b>trivial</b>' expression. It will expand to the information stored within the corresponding tag. If the tag in question is not available, the expansion of the template string will fail.</dd> 
<dt><b>&amp;</b><i>identifier</i><b>[</b><i>length</i><b>]</b></dt> 
<dd>The `<b>sized</b>' expression. The <i>length</i> modifier in square brackets defines the maximum length, to which the expression should be expanded. <p>That means, if the artist of a file reveals to be '<i>Frank Zappa</i>', then using '<b>&amp;artist[1]</b>' will expand to '<i>F</i>'.</p> </dd> 
<dt><b>&amp;{</b><i>identifier</i><b>:</b><i>default-template</i><b>}</b></dt> 
<dd>This is the first complex expression, called `<b>complex-default</b>'. When the tag, which corresponds to `<i>identifier</i>' is available, this expression will expand exactly like the trivial expression would. <p>If it is <b>not</b> available though, the expansion doesn't fail, but instead the `<i>default-template</i>' string is expanded.</p> </dd> 
<dt><b>&amp;{</b><i>identifier</i><b>?</b><i>set-template</i><b>!</b><i>unset-template</i><b>}</b></dt> 
<dd>This expansion is called `<b>complex-set-unset</b>'. Again, what will be used during template expansion depends on whether the tag which corresponds to `<i>identifier</i>' is set or not. <p>If it is <b>set</b>, the string <i>set-template</i> is expanded; if it is <b>unset</b>, the <i>unset-template</i> string is used.</p> </dd>
</dl>
<p>Both simple expansions may be used with braces, like the complex expansions are:</p>
<dl> 
<dt><b>&amp;{</b><i>identifier</i><b>}</b></dt> 
<dd>This is equal to `<b>&amp;identifier</b>'.</dd> 
<dt><b>&amp;{</b><i>identifier[length]</i><b>}</b></dt> 
<dd>And this is equal to `<b>&amp;identifier[length]</b>'.</dd>
</dl>
<p>Backslashes are special in template strings, because they are used to quote characters that bear special meaning (for example, to get a ampersand character, you need to use &quot;<b>\&amp;</b>&quot;). To get an actual backslash in the resulting string, you need to use a backslash, quoted by a backslash. A backslash on non-special characters is silently dropped.</p> <h3>Nesting expressions</h3>
<p>In complex expressions, the strings called `<i>default-template</i>', `<i>set-template</i>' and `<i>unset-template</i>' are subject to regular template expansion. Hence, expressions like the following are possible:</p>

<pre>  &quot;&amp;{album?&amp;album/!}&quot;
</pre>
<p>If `<b>album</b>' were set, it would expand to its value followed by a slash; otherwise it would expand to nothing. Using this, it is fairly easy to deal with album-less tracks:</p>

<pre>  &quot;&amp;artist/&amp;{album?&amp;album/&amp;tracknumber. !-no-album-/}&amp;tracktitle&quot;
</pre>
<p>That will effectively use the following template if `<b>album</b>' is set:</p>

<pre>  &quot;&amp;artist/&amp;album/&amp;tracknumber. &amp;tracktitle&quot;
</pre>
<p>But if it is not set, it will instead use this:</p>

<pre>  &quot;&amp;artist/-no-album-/&amp;tracktitle&quot;
</pre>
<p>Caution has to be taken if certain characters are to be used within conditional template expressions. For example, to use a closing curly bracket in either of them, it needs to be quoted using a backslash character.</p>
<p>Similarly, if an exclamation mark is to be used in a `<i>set-template</i>', it needs to be quoted by a backslash to avoid the character being interpreted as the end of the `<i>set-template</i>' string.</p> <h3>Available expression identifiers</h3>
<p>The data, that is expanded is derived from tagging information in the audio files. There are two kinds of information available. One is the purely informational tag (like a track's artist) and the other further describes the format of the audio file (like the file's bitrate).</p>
<p>If you are defining a lot of templates on the command line, you may find that these identifiers take quite a while to type. If the <i>template_aliases</i> option is set, you may use shorter alias names instead of the the real identifier. Available aliases are listed with their corresponding idetifier below.</p>
<p>This is a list of all informational identifiers available for <b>all</b> file-types:</p>
<dl> 
<dt><b>album</b></dt> 
<dd>The album the currently processed track is part of. (alias: <i>al</i>)</dd> 
<dt><b>artist</b></dt> 
<dd>The artist for the current track. (alias: <i>ar</i>)</dd> 
<dt><b>compilation</b></dt> 
<dd>Compilation tags are not very stable across different file types. Usually, this is set to a string like &quot;<i>Various Artists</i>&quot; for tracks that are part of some sort of compilation album (like motion picture sound-tracks). (alias: <i>cmp</i>)</dd> 
<dt><b>genre</b></dt> 
<dd>The genre or content type of the audio file. (alias: <i>gn</i>)</dd> 
<dt><b>tracknumber</b></dt> 
<dd>The number of the position of the track on the disc. Obviously. However, this can be in the form of '12' or '12/23'. In the second form, only the part left of the slash is used. The tracknumber is a little special, as you can define to what width it should be padded with zeros on the left (see <i>tnpad</i> setting in &quot;SETTINGS&quot;). (alias: <i>tn</i>)</dd> 
<dt><b>tracktitle</b></dt> 
<dd>The title of the currently processed track. (alias: <i>tt</i>)</dd> 
<dt><b>year</b></dt> 
<dd>Chronological information about the track (usually the year a song was written or the year the album a track is part of was released). (alias: <i>yr</i>)</dd>
</dl>
<p>Here is a list of file-format information tag available for <b>all</b> file-types:</p>
<dl> 
<dt><b>bitrate</b></dt> 
<dd>The bitrate the file was recorded/encoded with. (alias: <i>br</i>)</dd> 
<dt><b>channels</b></dt> 
<dd>The number of channels available in the file (for example, this is `2' for stereo files). (alias: <i>ch</i>)</dd> 
<dt><b>length_ms</b></dt> 
<dd>The length of the track in milli-seconds. (alias: <i>ln</i>)</dd> 
<dt><b>samplerate</b></dt> 
<dd>The samplerate the file was recorded/encoded with. (alias: <i>sr</i>)</dd>
</dl>
<p>For <b>all</b> file-types, the following tags are generated from the ones listed above (for convenience):</p>
<dl> 
<dt><b>kbitrate</b></dt> 
<dd>Kilobits per second (bitrate / 1000). (alias: <i>kbr</i>)</dd> 
<dt><b>ksamplerate</b></dt> 
<dd>Kilosamples per second (samplerate / 1000). (alias: <i>ksr</i>)</dd> 
<dt><b>length_sec</b></dt> 
<dd>The length of the track in seconds. (alias: <i>ls</i>)</dd>
</dl>
<p>Some tags are only available for certain file-types. They are always called `<i>type_</i><b>*</b>'. File-type specific identifiers do not have alias names. Here is a list of those tags:</p>
<dl> 
<dt><b>flac_wordsize</b></dt> 
<dd>The word-size used in a flac file. `24' if samples are 24 bits wide.</dd> 
<dt><b>mp3_id3_version</b></dt> 
<dd>The version of the id3 tag used in mp3 files (e.g. &quot;<b>ID3v2.3.0</b>&quot;).</dd> 
<dt><b>wav_id3_version</b></dt> 
<dd>The same as `<i>mp3_id3_version</i>', but for wave files.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>arename</b> returns zero if everything went fine; non-zero on fatal problems. This may change in future versions.</p> <h2>HOOKS</h2>
<p>Before we start, a word of warning: Hooks can solve a lot of problems. That amount of flexibility comes at its price. All data passed to hook functions are <b>references</b> to the <b>actual data</b> in the script (except for the namespace argument, which is a copy). If you write hooks carelessly, arename will get back at you! HOOKS ARE A BIG HAMMER, THAT CAN CRUSH PROBLEMS AS WELL AS LIMBS!</p>
<p><i>You have been warned!</i></p> <h3>Discussion</h3>
<p>The reason for implementing hooks was to have a simple way of post processing tags, filenames etc. without having to invent own magic in the configuration files, when Perl has regular expressions on steriods anyway. Hooks can do more then pure pre and post processing, because they are called in numerous places and give broad access to the script's data structures. Still, post processing is probably the most useful feature they implement.</p>
<p>Hooks are just Perl subroutines, which are defined in one of two files (see &quot;FILES&quot;). They are run at certain events during the execution of arename. The contents of the argument list for each hook depends on what hook is called (see the &quot;List of hook events&quot; below). However, the first argument (argument zero aka. $_[0]) to all hooks is the hook namespace, the subroutine is called in.</p>
<p>The global hooks file is read before the local one, which means, that this local file may overwrite and extend the definitions from the global file, as much as Perl permits. This also means, that hooks from the local file are run <i>after</i> the ones from the global file (unless you are using your own method of registering hooks; but if you do so, you know what you are doing anyway).</p>
<p>Subroutines must be registered to arename, to be known as hooks. Once registered, a subroutine can be removed from the known hooks, if requested (see &quot;Utility subroutines&quot; below).</p>
<p>The keys in various data hashes passed to the hooks can be one of the following: <i>album</i>, <i>artist</i>, <i>compilation</i>, <i>genre</i>, <i>tracknumber</i>, <i>tracktitle</i>, <i>year</i>.</p> <h3>Utility subroutines</h3>
<p><i>Registration subroutines</i></p>
<p>There are two subroutines, that are used to tell arename about subroutines, you defined that shall become hooks.</p>
<dl> 
<dt><b>register_hook</b>(<i>event</i>, <i>coderef</i>)</dt> 
<dd>Registers a <i>code reference</i> (read: your subroutine) for the given <i>event</i>. Example: register_hook('startup', \&amp;custom_banner);</dd> 
<dt><b>remove_hook</b>(<i>event</i>, <i>coderef</i>)</dt> 
<dd>Removes <b>all</b> entries of the <i>code reference</i> for the given <i>event</i>. Example: remove_hook('startup', \&amp;custom_banner); <p>If the coderef was added more than once, all entries are removed.</p> </dd>
</dl>
<p><i>File access and manipulation</i></p>
<p>The currently processed file name can be accessed via two subroutines:</p>
<dl> 
<dt><b>get_file</b>()</dt> 
<dd>Returns the current file name as a string. This way, you can get the name of the currently processed file in every hook.</dd> 
<dt><b>set_file</b>(<i>file name string</i>)</dt> 
<dd>This gives you the opportunity of manipulating the current file name. Be careful using this, because if you break the file name, <b>arename</b> cannot work properly.</dd>
</dl>
<p>With these, you could even change the file name of the processed file, while <b>arename</b> works on it (which you really should only do, if you know what you are doing).</p>
<p><i>User-defined-variable subroutines</i></p>
<p>Hooks can also use the data from user defined variables, via their Perl interface:</p>
<dl> 
<dt><b>user_get</b>(<i>setting</i>)</dt> 
<dd>Returns the current value of <i>setting</i>. This is always a scalar value.</dd> 
<dt><b>user_set</b>(<i>setting</i>, <i>value</i>)</dt> 
<dd>Change the value of <i>setting</i> to <i>value</i>.</dd>
</dl>
<p>Here is an example for user defined settings:</p>

<pre>  # Assume, the user set the myvar-variable to &quot;bar&quot; in his
  # configuration file
  my $foo = user_get('myvar');    # $foo is now &quot;bar&quot;
  user_set('foo', &quot;bar, baz&quot;);
  my $foo = user_get('myvar');    # $foo is now &quot;bar, baz&quot;
</pre>
<p><i>API for accessing to arename's internal configuration</i></p>
<p>You can also access the configuration data of <b>arename</b> itself:</p>
<dl> 
<dt><b>get_opt</b>(<i>setting</i>)</dt> 
<dd>Returns the current value of <i>setting</i>. This is always a scalar value.</dd> 
<dt><b>set_opt</b>(<i>setting</i>, <i>value</i>)</dt> 
<dd>Change the value of <i>setting</i> to <i>value</i>.</dd>
</dl>
<p>A list of settings <b>arename</b> will use: canonicalize, dryrun, force, hookerrfatal, prefix, quiet, quiet_skip, readstdin, sepreplace, tnpad, usehooks, uselocalhooks, uselocalrc, verbose, verbosity, comp_template and template.</p>
<p>If you want to actually change these settings, you should have a profound knowledge of <b>arename</b>'s internals. Be careful.</p>
<p><i>API for default_* settings</i></p>
<p>If you need to access the current values of the <i>default_*</i> settings:</p>
<dl> 
<dt><b>get_defaults</b>(<i>tagname</i>)</dt> 
<dd>Returns the value of default_<i>tagname</i>.</dd> 
<dt><b>get_default_keys</b>()</dt> 
<dd>Returns a lexically sorted array of tag names of currently set <i>default_*</i> values.</dd> 
<dt><b>set_default</b>(<i>tagname</i>, <i>value</i>)</dt> 
<dd>Sets the value of default_<i>tagname</i> to <i>value</i>.</dd>
</dl>
<p><i>Miscellaneous subroutines</i></p>
<p>And finally, a few miscellaneous functions ARename.pm provides, that might be of interest.</p>
<dl> 
<dt><b>choose_template</b>(<i>data hash reference</i>)</dt> 
<dd>Return the appropriate template (<i>normal</i> versus <i>compiliation</i> template) by the data in the referenced data hash.</dd> 
<dt><b>expand_template</b>(<i>template string</i>, <i>data hash reference</i>)</dt> 
<dd>Return the expanded version of <i>template string</i>. The information, that is used to do the expansion is taken from the referenced data hash. <p>Keep in mind that this function calls hooks itself. Avoid endless loops! See &quot;Hooks when expanding the template&quot; for details.</p> </dd> 
<dt><b>ensure_dir</b>(<i>directory</i>)</dt> 
<dd>Makes sure <i>directory</i> exists. Think: mkdir -p <i>directory</i></dd> 
<dt><b>file_eq</b>(<i>file0</i>, <i>file1</i>)</dt> 
<dd>Checks if the name <i>file0</i> and the name <i>file1</i> point to the same file. Returns <i>0</i>, if one of the file names does not exist or if the files do not point to the same file, <i>1</i> otherwise. <p>Dies if it cannot stat one of the given files.</p> </dd> 
<dt><b>tag_supported</b>(<i>tagname</i>)</dt> 
<dd>Returns <i>1</i> if the tag <i>tagname</i> is supported by arename, <i>0</i> otherwise.</dd> 
<dt><b>template_deep_inspect</b>(<i>template_string</i>)</dt> 
<dd>This tokenises a template string and then looks at the whole token tree, and tries to figure out any potential problems in it. <p>If tokenisation already failed, a negative value is returned. In case of any warnings with the token tree, zero is returned. If nothing came up, a positive value is returned.</p> <p>This subroutine is called for the `<i>template</i>' and `<i>comp_template</i>' strings in all sections when <b>arename</b> starts. If the user chooses to change a template string in a hook it is recommended to use this function to avoid any errors due to broken templates.</p> </dd> 
<dt><b>xrename</b>(<i>src</i>, <i>dest</i>)</dt> 
<dd>Renames <i>src</i> to <i>dest</i>. Works across file systems, too. Dies if something fails.</dd>
</dl> <h3>List of hook events</h3>
<p>This is a complete list of hooks events with descriptions.</p>
<p>The first argument (argument number &quot;zero&quot;) for every hook is the name space they are called in. To find out the name of the currently processed file, use the <i>get_file</i>() subroutine described above.</p>
<p><i>Hooks in the main loop</i></p>
<p>These hooks are called at the highest level of the script.</p>
<dl> 
<dt><b>canonicalize</b></dt> 
<dd>This is called in the middle of the file name canonicalization process (but <b>only</b> if the <i>canonicalize</i> setting is set). <p>You can get the current file name via <b><i>get_file()</i></b><i></i>. The canonicalized file name is handed to you via the hook's arguments. The value from this argument will be assigned to the processed filename after the execution of this hook.</p> <p><i>Arguments</i>: <b>1:</b> canonicalized file name</p> </dd> 
<dt><b>next_file_early</b></dt> 
<dd>Called at the start of the main loop <i>before</i> any file checks and canonicalizations (if enabled) are done. <p><i>Arguments</i>:</p> </dd> 
<dt><b>next_file_late</b></dt> 
<dd>Called in the main loop <i>after</i> the file checks and canonicalizations are done. <p>In this context, file checks means tests for read-access and for whether the processed file is a symlink. <b>arename</b> will refuse to process symlinks and files it cannot read.</p> <p><i>Arguments</i>:</p> </dd> 
<dt><b>file_done</b></dt> 
<dd>Called in the main loop <i>after</i> the file has been processed (unless <b>filetype_unknown</b> was triggered, see below). <p><i>Arguments</i>:</p> </dd> 
<dt><b>filetype_unknown</b></dt> 
<dd>Called in the main loop <i>after</i> the file was tried to be processed but the file type (the extension, specifically) was unknown. <p><i>Arguments</i>:</p> </dd> 
<dt><b>filetype_known</b></dt> 
<dd>Called when it has been established, that the file in question should theoretically be supported by arename. <p><i>Arguments</i>: <b>1:</b> the current file name extension <b>2:</b> the file type that has been detected</p> </dd> 
<dt><b>pre_rename</b></dt> 
<dd>This is triggered directly before the actual file renaming process starts. All information about the file has been gathered at this point. <p><i>Arguments</i>: <b>1:</b> the file type, <b>2:</b> the extension that will be used to assemble the target filename, <b>3:</b> the data hash</p> </dd>
</dl>
<p><i>Hooks in the renaming procedure</i></p>
<p>When all data has been gathered, <b>arename</b> will go on to actually rename the files to their new destination name (which will be generated in the process, see &quot;Hooks when expanding the template&quot; below).</p>
<dl> 
<dt><b>pre_apply_defaults</b></dt> 
<dd>This is the first action to be taken in the renaming process. It is called even before the default values are applied. <p><i>Arguments</i>: <b>1:</b> data hash, <b>2:</b> file extension</p> </dd> 
<dt><b>pre_template</b></dt> 
<dd>Called <i>before</i> template expansions have been done. <p><i>Arguments</i>: <b>1:</b> data hash, <b>2:</b> file extension</p> </dd> 
<dt><b>post_template</b></dt> 
<dd>Called <i>after</i> the template has been expanded and the new file name has been completely generated (including the destination directory prefix). <p><i>Arguments</i>: <b>1:</b> data hash, <b>2:</b> file extension <b>3:</b> the generated new filename (including directory prefix and file extension)</p> </dd> 
<dt><b>post_ensure_dir</b></dt> 
<dd>The destnation directory for the new file name may contain sub directories, which currently do not exist. This hook is called <i>after</i> it is ensured, every directory portion exists. <p><i>Arguments</i>: <b>1:</b> data hash, <b>2:</b> file extension <b>3:</b> the generated new filename (including directory prefix and file extension)</p> </dd> 
<dt><b>post_rename</b></dt> 
<dd>This is the final hook in the actual renaming process. The file has been renamed at this point. <p><i>Arguments</i>: <b>1:</b> data hash, <b>2:</b> file extension <b>3:</b> the generated new filename (including directory prefix and file extension)</p> </dd>
</dl>
<p><i>Hooks when expanding the template</i></p>
<p>These hooks are called when the template string is filled with the data from tags in the audio files. To do this, <b>arename</b> first tokenises the template string into a data structure, which is later used to assemble the target file name.</p>
<dl> 
<dt><b>pre_expand_template</b></dt> 
<dd>Called before any expansions are done. <p><i>Arguments</i>: <b>1:</b> the template string, <b>2:</b> the data hash</p> </dd> 
<dt><b>post_expand_template</b></dt> 
<dd>Called after all expansions have been done, right before the the resulting string is returned. <p><i>Arguments</i>: <b>1:</b> the template string (fully expanded), <b>2:</b> the data hash</p> </dd> 
<dt><b>expand_template_pre_expand_tag</b></dt> 
<dd>Called each time the value of an existing tag is expanded. This may be more than once, as tags may be used as often in a template as the user requires. At each point, this hook will be called right before the data was retrieved and post-processed (like zero-padding the `tracknumber' tag). <p><i>Arguments</i>: <b>1:</b> the tag's name, <b>2:</b> the data hash</p> </dd> 
<dt><b>expand_template_unknown_tag</b></dt> 
<dd>This hook gets called whenever arename tries to expand a tag within a template, for which it does not have any data available. <p><i>Arguments</i>: <b>1:</b> the supposedly expanded string (`undef' upon hook-entry), <b>2:</b> the tag's name, <b>2:</b> the data hash</p> </dd> 
<dt><b>expand_template_post_expand_tag</b></dt> 
<dd>Called each time the value of an existing tag is expanded. Like with the `expand_template_pre_expand_tag' hook, this may be more than once. <p>At each point, this hook will be called right after the data was retrieved and post-processed.</p> <p><i>Arguments</i>: <b>1:</b> the value, which will be used for expansion, <b>2:</b> the tag's name, <b>2:</b> the data hash</p> </dd>
</dl>
<p><i>Hooks while gathering information</i></p>
<p>These hooks are triggered while the tag information is extracted from the audio files <b>arename</b> is processing. This is done in two steps. First the Audio::Scan module is used to scan for the raw meta data information from the current file. Then <b>arename</b>'s data hash is being filled with that data.</p>
<dl> 
<dt><b>pre_scan</b></dt> 
<dd>This hook is called right before any scanning has been done. <p><i>Arguments</i>: <b>1:</b> the type of the file being processed (`ogg' for ogg vorbis files)</p> </dd> 
<dt><b>post_scan</b></dt> 
<dd>This is triggered as soon as Audio::Scan is done processing the current file, but before <b>arename</b>'s data hash has been filled. <p><i>Arguments</i>: <b>1:</b> the type of the file being processed (`ogg' for ogg vorbis files), <b>2:</b> the data structure returned by `Audio::Scan'</p> </dd> 
<dt><b>ambiguoustag</b></dt> 
<dd>When the data hash is being filled it is possible, that for one <b>arename</b> tag (like `artist') multiple values where returned by Audio::Scan. This hook is triggered as soon as such a tag with ambiguous values is processed. <p>The hook may be used for maximum control over how ambiguous values are handled. To do this, the ambiguous value (passed as an array reference in the second argument) should be turned into the desired scalar value.</p> <p>If the array reference is left as it is, the usual `ambiguoususefirst' behaviour is followed. The the option's description for details.</p> <p><i>Arguments</i>: <b>1:</b> the name of the tag with the ambiguous value, <b>2:</b> its current (ambiguous) value, <b>3:</b> the data hash in its current form (obviously not all values will have been filled in at this point), <b>4:</b> the data structure returned by Audio::Scan (see its documentation for details)</p> </dd> 
<dt><b>post_fill</b></dt> 
<dd>Finally, the `post_fill' hook is called after the data hash has been filled. This is a good spot, if post-processing the values of individual tag is desired. <p><i>Arguments</i>: <b>1:</b> return code of the filling process (`0' in case of an error, `1' otherwise), <b>2:</b> the type of the file being processed (`ogg' for ogg vorbis files), <b>3:</b> the data structure returned by `Audio::Scan', <b>4:</b> the data hash.</p> </dd>
</dl>
<p><i>Miscellaneous hooks</i></p>
<dl> 
<dt><b>apply_defaults</b></dt> 
<dd>This is triggered before values from the default_* settings are applied to missing values in the audio file. This hook is <i>only</i> run if a default value for a tag will be used! <p><i>Arguments</i>: <b>1:</b> data hash, <b>2:</b> current key</p> </dd> 
<dt><b>startup</b></dt> 
<dd>Called directly after all the module initialisation is done, at the very start of the script. Configuration files will have been read, as well as hook files (obviously) and command line options will have been handled at this point already. <p>This hook may be useful for postprocessing the configuration as well as for debugging.</p> <p><i>Arguments</i>: <b>1:</b> program name, <b>2:</b> its version, <b>3:</b> configuration hash, <b>4:</b> array of supported tags, <b>5:</b> the program's argument list</p> </dd> 
<dt><b>normal_quit</b></dt> 
<dd>Called at the end of the script. This is reached if nothing fatal happened. <p><i>Arguments</i>: <b>1:</b> the program's argument list</p> </dd>
</dl> <h3>Example</h3>
<p>First, to give you an idea about how argument passing works in <b>arename</b> hooks, take a look at these two `<i>startup</i>' hooks:</p>

<pre>  sub print_banner0 {
      # Yes, everything handed over to hooks (except for the namespace)
      # are references. This gives us simple two way communication, but
      # it's also a pretty big responsibility to handle. Think before
      # screwing up. :)
      my ($ns, $nameref, $verref, $confref, $suptagsref, $argvref) = @_;
      print &quot;BANNER! $$nameref $$verref &quot; . $argvref-&gt;[0] . &quot;\n&quot;;
      # The following actually changes the $NAME variable, used
      # in ARename.pm, which doesn't hurt, because it is only the
      # name of the program running. For other hook events and variables,
      # there might be vital data in one of the references. Be very careful
      # before changing values willy-nilly.
      $$nameref =~ s/name/blame/;
  }
  register_hook('startup', \&amp;print_banner0);
  sub print_banner1 {
      my ($ns, $nameref, $verref, $confref, $suptagsref, $argvref) = @_;
      # Since $NAME used to be 'arename', the substitution
      # in print_banner0() will have changed $NAME to 'areblame',
      # which $$nameref below will reveal.
      print &quot;ANOTHER BANNER! $$nameref $$verref\n&quot;;
  }
  register_hook('startup', \&amp;print_banner1);
</pre>
<p>After that short introduction, here is something more useful. The following hook will replace all whitespace with underscores in generated file names.</p>

<pre>  sub replace_spaces_by_underscore {
      my ($templateref, $datref) = @_;
      $$templateref =~ s/\s+/_/g;
  }
  register_hook('post_expand_template', \&amp;replace_spaces_by_underscore);
</pre>
<p>This will do the trick, but there is actually an <b>arename</b> extension that is distributed with the application, which is designed to solve exactly this problem. See &quot;EXTENSIONS&quot; below for details on the `<b>ReplaceSpaces</b>' extension module.</p> <h2>EXTENSIONS</h2>
<p><b>Arename</b> comes with a number of extensions implemented as Perl modules, to solve a number of more exotic tasks, that are not addressed within the core Module `ARename.pm'.</p>
<p>All of these bundled extension modules (which are all children of the `ARename' namespace) are fully documented within their source files and is accessible by the `<b>perldoc</b>' utility:</p>

<pre>  % perldoc ARename::ReplaceSpaces
</pre>
<p>Modules, that implement a hook all feature a convenience subroutine `<b>register()</b>', which registers the hook code to the event the author intended. For example, to use the `<b>RenameSpaces</b>' hook, add the following to your hooks file:</p>

<pre>  use ARename::ReplaceSpaces;
  ARename::ReplaceSpaces::register();
</pre>
<p>Here is a list of bundled extensions:</p>
<dl> 
<dt><b>BailOut</b></dt> 
<dd>This is a hook, to terminate <b>arename</b> after reading all configuration files. It is designed to help with testing new settings and is probably not very useful for the average user.</dd> 
<dt><b>KillNonASCII</b></dt> 
<dd>This module implements a hook that removes all non-ascii characters from generated file names. <p>This is also the extension module you want look at, if you are interested in writing your own extension modules. It features all code and documentation, that is required of an extension to make it into the <b>arename</b> package.</p> </dd> 
<dt><b>MP3RecodeToUTF8</b></dt> 
<dd>`<b>MP3RecodeToUTF8</b>' is a hook that attempts to cure problems caused by the different types of mp3 tag versions and the encoding mess that comes along with it. <p>If you are on an UTF-8 based system and wonder why <b>arename</b> produces latin1 characters for mp3 files, that have non-ascii characters in their tags, this extension may be of help.</p> </dd> 
<dt><b>RemoveEmptySubdirs</b></dt> 
<dd>This module tries to remove empty directories that might have emerged due to files being moved to another directory in the renaming process.</dd> 
<dt><b>ReplaceSpaces</b></dt> 
<dd>This is a hook that replaces whitespace in generated filenames by a configurable string, which defaults to a single underscore character <b>&quot;_&quot;</b>.</dd> 
<dt><b>Template::Albumless</b></dt> 
<dd>Implements a hook to handle tracks with missing `album' tags, by offering to switch to an entirely different template for these files.</dd> 
<dt><b>TNPadAdjustByAlbum</b></dt> 
<dd>This module allows one to adjust the value of the `<i>tnpad</i>' core setting based on patterns that are matched against a track's `album' tag. <p>The idea is to have proper padding the large audiobooks that contain more than 99 tracks.</p> </dd>
</dl>
<p>There are a few utility modules, that implement helpful code that is shared among all bundled extension modules. Some of the code may be useful to user defined hooks or extension modules, too.</p>
<dl> 
<dt><b>Util::Files</b></dt> 
<dd>This is a module that contains file-related utilities.</dd> 
<dt><b>Util::IsNumber</b></dt> 
<dd>The purpose of this module is to provide helper subroutines, which check if values look like numbers (integers, unsigned integers, etc.).</dd> 
<dt><b>Util::RegisterModuleHook</b></dt> 
<dd>This implements a helper to quickly create the `<b><i>register()</i></b><i></i>' subroutine of hook extension modules.</dd> 
<dt><b>Util::VersionGuard</b></dt> 
<dd>This module implements a subroutine, that is designed to detect version discrepancies between an extension module and the `ARename.pm' core module.</dd>
</dl> <h3>User-defined Extensions</h3>
<p>Say you have decided, that the `<b><i>ARename::Extension::register()</i></b><i></i>' idea to encapsulate extensions is a good idea and now you want to do that yourself, too. Maybe because, you just like to keep your `hooks' file tidy or maybe because you want to contribute your awesome extension code back to <b>arename</b>. Either way, you will need a place to put your Perl code.</p>
<p><b>Arename</b> does <b>NOT</b> set such a place by default. But it is very easy to set it yourself from the `hooks' file:</p>

<pre>  BEGIN {
      unshift @INC, $ENV{HOME} . q{/.arename};
  }
</pre>
<p>That way you can place Perl modules into `<i>~/.arename</i>' like this:</p>

<pre>  ~/.arename/ARename/MyAwesomeExtension.pm
</pre>
<p>And then just use it like the bundled extensions:</p>

<pre>  use ARename::MyAwesomeExtension.pm;
  ARename::MyAwesomeExtension::register();
</pre>
<p>Take a look at the `<b>KillNonASCII.pm.in</b>' file in the `<b>arename</b>' sources, for details about how to write proper extensions and how to make them configurable and how to make use of the bundled utilities to make your extension appropriate for inclusion with `<b>arename</b>'.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a>(1)</b>, <b><a href="/docs/linux/man/1-xargs/">xargs</a>(1)</b>, <b><a href="/docs/linux/man/1-perldoc/">perldoc</a>(1)</b>, <b>Audio::Scan</b>.</p>
<p><b>ARename::BailOut</b>, <b>ARename::KillNonASCII</b>, <b>ARename::MP3RecodeToUTF8</b>, <b>ARename::RemoveEmptySubdirs</b>, <b>ARename::ReplaceSpaces</b>, <b>ARename::TNPadAdjustByAlbum</b>.</p>
<p><b>ARename::Template::Albumless</b></p>
<p><b>ARename::Util::Files</b>, <b>ARename::Util::IsNumber</b>, <b>ARename::Util::RegisterModuleHook</b>, <b>ARename::Util::VersionGuard</b>.</p> <h2>VERSION</h2>
<p>This manual describes <b>arename</b> version <i>4.1</i>.</p> <h2>AUTHOR</h2>
<p>Frank Terbeck &lt;ft@bewatermyfriend.org&gt;,</p>
<p>Please report bugs.</p> <h2>LICENCE</h2>
<pre> Copyright 2007-2017
 Frank Terbeck &lt;ft@bewatermyfriend.org&gt;, All rights reserved.
 Redistribution and use in source and binary forms, with or without
 modification, are permitted provided that the following conditions
 are met:
   1. Redistributions of source code must retain the above
      copyright notice, this list of conditions and the following
      disclaimer.
   2. Redistributions in binary form must reproduce the above
      copyright notice, this list of conditions and the following
      disclaimer in the documentation and/or other materials
      provided with the distribution.
  THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED
  WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES
  OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
  DISCLAIMED. IN NO EVENT SHALL THE AUTHOR OR CONTRIBUTORS OF THE
  PROJECT BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
  EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
  PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
  PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY
  OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
  (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
  OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
</pre>
