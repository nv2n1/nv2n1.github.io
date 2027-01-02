---
title: "lltag(1)"
name: "lltag"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lltag/"
description: "lltag – tag and rename mp3/ogg/flac music files automagically"
---

<p>lltag – tag and rename mp3/ogg/flac music files automagically</p>

 <h2>SYNOPSIS</h2>
<pre><code>lltag [-C] [-E] [-F &lt;format&gt;] [-G] [-p] [-a &lt;artist&gt;] [-t &lt;title&gt;] [-A &lt;album&gt;] [-n &lt;number&gt;] [-g &lt;genre&gt;] [-d &lt;date&gt;] [-c &lt;comment&gt;] [--tag &lt;TAG=value&gt;] [--spaces] [--maj] [--sep &lt;s1|s2|...&gt;] [--regexp &lt;regexp&gt;] [--mp3/--ogg/--flac] [--type &lt;type&gt;] [--clear] [--append] [--no-tagging] [--preserve-time] [--rename &lt;format&gt;] [--rename-ext] [--rename-min] [--rename-sep &lt;sep&gt;] [--rename-slash &lt;char&gt;] [--rename-regexp &lt;regexp&gt;] [--dry-run] [--yes] [--ask] [--cddb-query &lt;query&gt;] [--cddb-server &lt;server[:port]&gt;] [-R] [-v] [-q] [--config &lt;file&gt;] [--gencfg &lt;file&gt;] [-S] [--show-tags &lt;tags&gt;] [-L] [-V] [-h] files...</code></pre><h2>DESCRIPTION</h2>
<p><b>lltag</b> is a command-line tool to automagically set tags of MP3, OGG or FLAC files. There are several ways to obtains the tags that will be set:</p>

<dl> 
<dt><b>Parsing the filename</b></dt> 
<dd><b>lltag</b> may either parse the filename using its own internal database of commonly-used formats (default behavior, or when <b>-G</b> is passed), or some user-provided formats (when <b>-F</b> is passed).  </dd> 
<dt><b>Requesting from CDDB</b></dt> 
<dd><b>lltag</b> may access an online CDDB database to extract tags from a track of a CD (when <b>-C</b> is passed).  </dd> 
<dt><b>Explicitly setting values</b></dt> 
<dd><b>lltag</b> provides a set of command-line option to manually set various tags.  </dd> 
<dt><b>Manually editing values</b></dt> 
<dd><b>lltag</b> provides an interactive interface to edit existing values or any value provided by the above strategies.  </dd>
</dl>
<p>Each time, a new audio file is processed, <b>lltag</b> starts by trying to obtain new tags depending on the behavior options given by the user.</p>
<p>First, if a preferred parser has been selected before, it is used to try to parse the new filename. Then, if editing is enabled (<b>-E</b>), the user will be able to modify existing tag values. Then, if CDDB is enabled (<b>-C</b>), the user will be asked to request tags from the online CDDB database. Then, if the user provided any parsing format (<b>-F</b>), or if guessing is enabled (<b>-G</b>), <b>lltag</b> will attempt to parse the filename.</p>
<p>Note that if no behavior is chosen at all on command-line, including no renaming option, then parsing with the internal format database will be used by default (as if <b>-G</b> had been passed).</p>
<p>As soon as one of the above strategies succeeds, <b>lltag</b> jumps to the main menu where the user may either accept new tags or select another behavior (see <b>MAIN MENU</b> in <b>INTERACTIVE MENUS</b> below for details). If <b>--yes</b> has been passed, or if automatic mode has been previously enabled in the menu, it will proceed with tagging (and renaming if requested) and go on with the next file.</p>
<p>The new tags that the selected strategy returns will be appended with the explicit values given with <b> -a </b>,<b> -t </b>,<b> -A </b>,<b> -g </b>,<b> -n </b>,<b> -d </b>,<b> -c </b>or<b> --tag .</b> They will then either replace (default), clear and replace (<b>--clear</b>) or append to (<b>--append</b>) the existing tags in the target file.</p>
<p>Once the tags are known, a backend program or library is used to apply them to the audio file (unless <b>--no-tagging</b> is passed). The <b>MP3::Tag</b> Perl module or <b>mp3info</b> is used to tag <b>MP3</b> files while <b>vorbiscomment</b> is used for <b>OGG</b> files, and <b>metaflac</b> is used for <b>FLAC</b> files.</p>
<p>In the end, when called with <b>--rename</b>, the target file will also be renamed according to a user-provided format filled with the tag values.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A, --ALBUM</b><i> &lt;album&gt;</i></dt> 
<dd>Add a value for the <i>ALBUM</i> tag.  </dd> 
<dt><b>-a, --ARTIST</b><i> &lt;artist&gt;</i></dt> 
<dd>Add a value for the <i>ARTIST</i> tag.  </dd> 
<dt><b>--append</b></dt> 
<dd>Force appending of ogg/flac tags (instead of replacing existing tags). The corresponding configuration file option is <i>append_tags</i>. <p>Since mp3 files may only get one tag of each type, appending does nothing, the first occurrence only is stored.</p>  </dd> 
<dt><b>--ask</b></dt> 
<dd>Always ask confirmation to the user before using a user-specified parser. By default, all actions require confirmation, except when a matching user-specified format is found. The corresponding configuration file option is <i>ask</i>. See <b>PARSING MENU</b> in <b>INTERACTIVE MENUS</b> below for details.  </dd> 
<dt><b>-C, --cddb</b></dt> 
<dd>Try to find tags in the CDDB online database before trying to parse filenames. The queries are sent using the HTTP interface, which means a HTTP proxy might be used when required. The corresponding configuration file option is <i>cddb</i>.  </dd> 
<dt><b>--cddb-query</b><i> &lt;keywords&gt;</i></dt> 
 
<dt><b>--cddb-query</b><i> &lt;cat&gt;/&lt;id&gt;</i></dt> 
<dd>Automatically search for CD matching &lt;keywords&gt; or matching category &lt;cat&gt; and id &lt;id&gt; as if the user passed <b>--cddb</b> and entered the query interactively in the module.  </dd> 
<dt><b>--cddb-server</b><i> &lt;server[:port]&gt;</i></dt> 
<dd>Change the CDDB server, and eventually its port. The default is <b>www.freedb.org:80</b>. The corresponding configuration file options are <i>cddb_server_name</i> and <i>cddb_server_port</i>. If a HTTP proxy is required to access the internet, the environment variable <b>HTTP_PROXY</b> may be used (set to something like &quot;http://my.proxy.com&quot;).  </dd> 
<dt><b>-c, --COMMENT</b><i> &lt;comment&gt;</i></dt> 
<dd>Add a value for the <i>COMMENT</i> tag.  </dd> 
<dt><b>--clear</b></dt> 
<dd>Force clearing of all tags before tagging (instead of replacing existing tags). The corresponding configuration file option is <i>clear_tags</i>.  </dd> 
<dt><b>--config</b><i> &lt;file&gt;</i></dt> 
<dd>Parse additional configuration file. See <b>CONFIGURATION FILES</b> below for details.  </dd> 
<dt><b>-d, --DATE</b><i> &lt;date&gt;</i></dt> 
<dd>Add a value for the <i>DATE</i> tag. Note that the ID3 date tag may only store 4 characters (for a year).  </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Do not really tag files, just show what would have been done. The corresponding configuration file option is <i>dry_run</i>.  </dd> 
<dt><b>-E, --edit</b></dt> 
<dd>Edit tags immediately.  </dd> 
<dt><b>-F, --format</b><i> &lt;format&gt;</i></dt> 
<dd>Add the specified format string to the list of user-supplied formats. The corresponding configuration file option is <i>format</i>. Might be used several times to try different formats. See <b>FORMAT</b> below for details.  </dd> 
<dt><b>--flac</b></dt> 
<dd>Tag all files as FLAC files, using the FLAC backend (based on <b>metaflac</b>). The corresponding configuration file option is <i>type</i>.  </dd> 
<dt><b>-G, --guess</b></dt> 
<dd>Guess format using the internal database if no user-specified format worked (default behavior). The corresponding configuration file option is <i>guess</i>.  </dd> 
<dt><b>-g, --GENRE</b><i> &lt;genre&gt;</i></dt> 
<dd>Add a value for the <i>GENRE</i> tag. While some file types accept any string as a genre, some others (especially ID3v1 tags in MP3 files) require the string to match within a list of specified genres.  </dd> 
<dt><b>--gencfg</b><i> &lt;file&gt;</i></dt> 
<dd>Generate configuration file. See <b>CONFIGURATION FILES</b> below for details.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a usage message and exit.  </dd> 
<dt><b>-L, --list</b></dt> 
<dd>List internal formats.  </dd> 
<dt><b>--maj</b></dt> 
<dd>Upcase the first letter of each word in tags. The corresponding configuration file option is <i>maj</i>.  </dd> 
<dt><b>--mp3</b></dt> 
<dd>Tag all files as MP3 files, using the MP3 backend (based on either <b>mp3info</b> or <b>MP3::Tag</b>). The corresponding configuration file option is <i>type</i>.  </dd> 
<dt><b>--mp3v2, --id3v2</b></dt> 
<dd>Enable the experimental MP3 ID3v2-aware backend (based on MP3::Tag) instead of the old ID3v1-only backend.  </dd> 
<dt><b>--mp3read=[1][2]</b></dt> 
<dd>Configure how the MP3v2 backend reads and merges ID3v1 and v2 tags. By default, v1 are appended to v2 (<b>21</b>). If set to <b>1</b>, only v1 are read. If set to <b>2</b>, only v2 are read. If set to <b>12</b>, v2 are appended to v1. Note that merging/appending takes care of removing duplicates.  </dd> 
<dt><b>-n, --NUMBER</b><i> &lt;number&gt;</i></dt> 
<dd>Add a value for the <i>NUMBER</i> tag.  </dd> 
<dt><b>--no-tagging</b></dt> 
<dd>Do not actually tag files. This might be used to rename files without tagging. The corresponding configuration file option is <i>no_tagging</i>.  </dd> 
<dt><b>-T, --preserve-time</b></dt> 
<dd>Preserve file modification time during tagging. The corresponding configuration file option is <i>preserve_time</i>.  </dd> 
<dt><b>--ogg</b></dt> 
<dd>Tag all files as OGG files, using the OGG backend (based on <b>vorbiscomment</b>). The corresponding configuration file option is <i>type</i>.  </dd> 
<dt><b>-p, --no-path</b></dt> 
<dd>Do not consider the path of files when matching. The corresponding configuration file option is <i>no_path</i>.  </dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Decrease message verbosity. The corresponding configuration file option is <i>verbose</i> which indicates the verbose level. See <b>-v</b> for details about the existing verbosity levels.  </dd> 
<dt><b>-R, --recursive</b></dt> 
<dd>Recursively search for files in subdirectories that are given on the command line. The corresponding configuration file option is <i>recursive</i>.  </dd> 
<dt><b>--regexp</b><i> &lt;[tag,tag:]s/from/to/&gt;</i></dt> 
<dd>Replace <i>from</i> with <i>to</i> in tags before tagging. The corresponding configuration file option is <i>regexp</i>. If several tags (comma-separated) prefix the regexp, replacement is only applied to the corresponding fields. This option might be used multiple times to specify multiple replacing.  </dd> 
<dt><b>--rename</b><i> &lt;format&gt;</i></dt> 
<dd>After tagging, rename the file according to the format. The corresponding configuration file option is <i>rename_format</i>. The format is filled using the first occurrence of each tag that was used to tag the file right before. It means that an old existing tag may be used if no new one replaced it and <b>--clear</b> was not passed. <p>By default, confirmation is asked before tagging. See <b>RENAMING MENU</b> in <b>INTERACTIVE MENUS</b> below for details.</p>  </dd> 
<dt><b>--rename-ext</b></dt> 
<dd>Assume that the file extension is provided by the rename format instead of automatically adding the extension corresponding to the file type. The corresponding configuration file option is <i>rename_ext</i>.  </dd> 
<dt><b>--rename-min</b></dt> 
<dd>Lowcase all tags before renaming. The corresponding configuration file option is <i>rename_min</i>.  </dd> 
<dt><b>--rename-regexp</b><i> &lt;[tag,tag:]s/from/to/&gt;</i></dt> 
<dd>Replace <i>from</i> with <i>to</i> in tags before renaming. If several tags (comma-separated) prefix the regexp, replacement is only applied to the corresponding fields. This option might be used multiple times to specify multiple replacing. The corresponding configuration file option is <i>rename_regexp</i>.  </dd> 
<dt><b>--rename-sep</b><i> &lt;sep&gt;</i></dt> 
<dd>Replace spaces with sep when renaming. The corresponding configuration file option is <i>rename_sep</i>. See <b>--rename-regexp</b> for a more general replace feature.  </dd> 
<dt><b>--rename-slash</b><i> &lt;char&gt;</i></dt> 
<dd>Replace slashes with char when renaming. The corresponding configuration file option is <i>rename_slash</i>. See <b>--rename-regexp</b> for a more general replace feature.  </dd> 
<dt><b>-S</b></dt> 
<dd>Instead of tagging, lltag shows the tags that are currently set in files. See <b>--show-tags</b> to show only some tags.  </dd> 
<dt><b>--sep</b><i> &lt;string|string&gt;</i></dt> 
<dd>Replace the specified characters or strings with space in tags. The corresponding configuration file option is <i>sep</i>. They have to be |-separated. See <b>--regexp</b> for a more general replace feature.  </dd> 
<dt><b>--show-tags</b><i> &lt;tag1,tag2,...&gt;</i></dt> 
<dd>Instead of tagging, lltag shows tags that are currently set in files. The argument is a comma separated list of tag types (<i>artist</i>, <i>title</i>, <i>album</i>, <i>number</i>, <i>genre</i>, <i>date</i>, <i>comment</i> or <i>all</i>). See also <b>-S</b> to show all tags.  </dd> 
<dt><b>--spaces</b></dt> 
<dd>Allow multiple or no space instead of only one when matching. Also allow spaces limiting path elements. The corresponding configuration file option is <i>spaces</i>. See also <b>INTERNAL FORMATS</b> to get the detailled impact of this option.  </dd> 
<dt><b>-t, --TITLE</b><i> &lt;title&gt;</i></dt> 
<dd>Add a value for the <i>TITLE</i> tag.  </dd> 
<dt><b>--tag</b><i> &lt;TAG=value&gt;</i></dt> 
<dd>Add an explicit tag value. The corresponding configuration file option is <i>tag</i>. Might be used several times, even for the same tag. When setting a common tag, it is similar to using <b>-a</b>, <b>-A</b>, <b>-t</b>, <b>-n</b>, <b>-g</b>, <b>-d</b> or <b>-c</b>. Note that mp3 tags do not support whatever <i>TAG</i>.  </dd> 
<dt><b>--type</b><i> &lt;type&gt;</i></dt> 
<dd>Tag all files as <b>&lt;type&gt;</b> files. The corresponding configuration file option is <i>type</i>.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase message verbosity. The corresponding configuration file option is <i>verbose</i> which indicates the verbose level. <p>The default verbosity level is 0 to show only important messages. Other possible values are 1 to show usage information when a menu is displayed for the first time, and 2 to always show usage information before a menu appears.</p> <p>See also <b>-q</b>.</p>  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show the version.  </dd> 
<dt><b>--yes</b></dt> 
<dd>Always accept tagging without asking the user. The corresponding configuration file option is <i>yes</i>. By default user-specified format matching is accepted while guess format matching is asked for confirmation. <p>Also always accept renaming without asking the user.</p>     </dd>
</dl> <h2>INTERACTIVE MENUS</h2>
<p>When not running with <b>--yes</b><i>,</i> the user has to tells lltag what to do. Files are processed one after the other, with the following steps:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>If the <b>preferred</b> parser exists, try to apply it.</dd> 
<dt><b>*</b></dt> 
<dd>If failed, if <b>--cddb</b> was passed, trying a CDDB query.</dd> 
<dt><b>*</b></dt> 
<dd>If failed, try the user-provided formats, if any.</dd> 
<dt><b>*</b></dt> 
<dd>If failed, if no user-format were passed, or if <b>-G</b> was passed, try the internal formats.</dd> 
<dt><b>*</b></dt> 
<dd>Then we have a list of tags to apply, we may apply them, edit them, or go back to a CDDB query or trying to parse the filename again.</dd> 
<dt><b>*</b></dt> 
<dd>Then, if <b>--rename</b> was passed, the file is renamed. <p>When hitting <b>Ctrl-d</b> at the beginning of an empty line (<b>EOF</b>), the general behavior is to cancel the current operation without leaving.</p> <p>We now describe all interactive menus in detail.</p>     </dd>
</dl> <h3>MAIN MENU</h3>
<p>Once some tags have been obtained by either CDDB, parsing or the explicit values given on the command line, the main menu opens to either change the tags or apply them:</p>
<dl> 
<dt><b>y</b></dt> 
<dd>Yes, use these tags (default)</dd> 
<dt><b>a</b></dt> 
<dd>Always yes, stop asking for a confirmation</dd> 
<dt><b>P</b></dt> 
<dd>Try to parse the file, see <b>PARSING MENU</b></dd> 
<dt><b>C</b></dt> 
<dd>Query CDDB, see <b>CDDB MENUS</b></dd> 
<dt><b>E</b></dt> 
<dd>Edit values, see <b>EDITING MENU</b></dd> 
<dt><b>D</b></dt> 
<dd>Only use explicit values, forget about CDDB or parsed tags</dd> 
<dt><b>Z</b></dt> 
<dd>Reset to no tag values at all</dd> 
<dt><b>R</b></dt> 
<dd>Revert to existing tag values from the current file</dd> 
<dt><b>O</b></dt> 
<dd>Display existing tag values in the current file</dd> 
<dt><b>n</b></dt> 
<dd>Do not tag this file, jump to renaming (or to the next file if renaming is disabled)</dd> 
<dt><b>q</b> (or <b>EOF</b>)</dt> 
<dd>Skip this file</dd> 
<dt><b>Q</b></dt> 
<dd>Quit without tagging anything anymore    </dd>
</dl> <h3>CDDB MENUS</h3>
<p>When the CDDB opens for the first time, the user must enter a query to choose a CD in the online database.</p>
<dl> 
<dt><b>&lt;space-separated keywords&gt;</b></dt> 
<dd>CDDB query for CD matching the keywords. Search in all CD categories within fields artist OR album.   </dd> 
<dt><b>q</b> (or <b>EOF</b>)</dt> 
<dd>Quit CDDB query, see <b>MAIN MENU</b>  </dd>
</dl>
<p>Once keywords have been passed as a query to CDDB, a list of matching CD titles will be displayed. The user then needs to choose one:</p>
<dl> 
<dt><b>&lt;index&gt;</b></dt> 
<dd>Choose a CD in the current keywords query results list</dd> 
<dt><b>V</b></dt> 
<dd>View the list of CD matching the keywords</dd> 
<dt><b>k</b></dt> 
<dd>Start again CDDB query with different keywords</dd> 
<dt><b>q</b> (or <b>EOF</b>)</dt> 
<dd>Quit CDDB query, see <b>MAIN MENU</b>  </dd>
</dl>
<p>Once a CD have been chosen, the user needs to choose a track</p>
<dl> 
<dt><b>&lt;index&gt;</b></dt> 
<dd>Choose a track of the current CD</dd> 
<dt><b>&lt;index&gt; a</b></dt> 
<dd>Choose a track and do not ask for confirmation anymore</dd> 
<dt><b>a</b></dt> 
<dd>Use default track and do not ask for confirmation anymore</dd> 
<dt><b>E</b></dt> 
<dd>Edit current CD common tags, see <b>EDITING MENU</b></dd> 
<dt><b>v</b></dt> 
<dd>View the list of CD matching the keywords</dd> 
<dt><b>c</b></dt> 
<dd>Change the CD chosen in keywords query results list</dd> 
<dt><b>k</b></dt> 
<dd>Start again CDDB query with different keywords</dd> 
<dt><b>q</b> (or <b>EOF</b>)</dt> 
<dd>Quit CDDB query, see <b>MAIN MENU</b>  </dd>
</dl>
<p>Note that entering the CDDB menus again will go back to the previous CD instead of asking the user to query again, so that an entire CD may be tagged easily.</p>

 <h3>PARSING MENU</h3>
<p>When <b>--ask</b> is passed or when guessing, each matching will lead to a confirmation message before tagging. Available behaviors are:</p>
<dl> 
<dt><b>y</b></dt> 
<dd>Tag current file with current format. This is the default.</dd> 
<dt><b>u</b></dt> 
<dd>Tag current file with current format. Then use current format for all remaining matching files. When a non-matching file is reached, stop using this preferred format.</dd> 
<dt><b>a</b></dt> 
<dd>Tag current file with current format. Then, never asking for a confirmation anymore.</dd> 
<dt><b>n</b></dt> 
<dd>Don't tag current file with this format. Try the next matching format on the current file.</dd> 
<dt><b>p</b></dt> 
<dd>When matching is done through combination of a path parser and a basename parser, keep the basename parser and try the next path parser on the current file.</dd> 
<dt><b>q</b> (or <b>EOF</b>)</dt> 
<dd>Stop trying to parse this file.    </dd>
</dl> <h3>EDITING MENU</h3>
<p>It is possible to edit tags, either before tagging or file, or before choosing a track in a CD obtained by CDDB. The current value of all regular fields is shown and may be modified by entering another value, deleted by entering <b>&lt;DELETE&gt;</b>, or cleared.</p>
<p>The behavior depends on the installed readline library. If it is smart, the current value may be edited inline and an history is available. If not, pressing <i>&lt;enter&gt;</i> will keep the current value while <i>CLEAR</i> will empty it. <i>EOF</i> while cancel the editing of this single value.</p>
<p>Each field may be selected for edition by pressing its corresponding letter in the format (see <b>FORMAT</b>). Since there might be some non-standard tag names, it is also possible to enter <i>tag FOO</i> to modify tag <i>FOO</i>.</p>
<p>Editing ends by tagging (if <i>E</i> is pressed) or canceling and return to confirmation menu (if <i>C</i> is pressed).</p>
<p>The other options are:</p>
<dl> 
<dt><b>V</b></dt> 
<dd>View the current values of tags</dd> 
<dt><b>y</b></dt> 
<dd>End edition, save changes, and return to previous menu</dd> 
<dt><b>q</b> (or <b>EOF</b>)</dt> 
<dd>Cancel edition, forget about changes, and return to previous menu    </dd>
</dl> <h3>RENAMING MENU</h3>
<p>By default, before renaming, a confirmation is asked to the user. You may bypass it by passing <b>--yes</b> on the command line.</p>
<p>If the rename format uses a field that is not defined, a warning is shown and confirmation is always asked.</p>
<p>Available behaviors when renaming are:</p>
<dl> 
<dt><b>y</b></dt> 
<dd>Rename current file with current new filename. This is the default.</dd> 
<dt><b>a</b></dt> 
<dd>Rename current file with current new filename. Then, never asking for a renaming confirmation anymore.</dd> 
<dt><b>e</b></dt> 
<dd>Edit current new filename before renaming. The behavior depends on the installed readline library. If it is smart, the current value may be edited inline and an history is available.</dd> 
<dt><b>q</b> (or <b>EOF</b>)</dt> 
<dd>Don't rename current file.</dd> 
<dt><b>h</b></dt> 
<dd>Show help about confirmation.     </dd>
</dl> <h2>FORMAT</h2>
<p>User-specified formats must be a string composed of any characters and the following special codes:</p> <p><i>%a</i> to match the author.</p>
<p><i>%A</i> to match the album.</p>
<p><i>%g</i> to match the genre.</p>
<p><i>%n</i> to match the track number.</p>
<p><i>%t</i> to match the title.</p>
<p><i>%d</i> to match the date.</p>
<p><i>%c</i> to match the comment.</p>
<p><i>%i</i> to match anything and ignore it.</p>
<p><i>%%</i> to match %.</p>
<p>Additionally, while renaming, the following codes are available:</p><p><i>%F</i> is replaced by the original basename of the file.</p>
<p><i>%E</i> is replaced by the original extension of the file.</p>
<p><i>%P</i> is replaced by the original path of the file.</p>

 <h2>INTERNAL FORMATS</h2>
<p>The internal format database is usually stored in <i>/etc/lltag/formats</i>. The user may override this file by defining a <i>$HOME/.lltag/formats</i>. If this file exists, the system-wide one is ignored.</p>
<p>See the manpage of <i>lltag_formats</i> or <i>/etc/lltag/formats</i> for details.</p>

 <h2>CONFIGURATION FILES</h2>
<p>lltag reads some configuration files before parsing command line options. The system-wide configuration file is defined in <i>/etc/lltag/config</i> if it exists.</p>
<p>It also reads <i>$HOME/.lltag/config</i> if it exists.</p>
<p>The user may also add another configurable file with <b>--config</b>.</p>
<p>lltag may also generate a configuration with <b>--gencfg</b>.</p>
<p>See the manpage of <i>lltag_config</i> or the example of <i>config</i> file provided in the documentation for details.</p>

 <h2>FILES</h2>
<p><i>/etc/lltag/formats</i></p>
<p>System-wide internal format database. See <b>INTERNAL FORMATS</b> for details.</p><p><i>$HOME/.lltag/formats</i></p><p>User internal format database. If it exists, the system-wide one is ignored.</p><p><i>$HOME/.lltag/edit_history</i></p><p>History of last entered values in the edition mode if the <b>Readline</b> library supports this feature.</p><p><i>/etc/lltag/config</i></p><p>System-wide configuration file, if it exists. See <b>CONFIGURATION FILES</b> for details.</p><p><i>$HOME/.lltag/config</i></p><p>User configuration file.</p>

 <h2>EXAMPLES</h2>
<p>Show all tags for each OGG files in the current directory:</p>
<p>lltag -S *.ogg</p><p>Show only a selected list of tags for all files in all subdirectories:</p><p>lltag --show-tags artist,album,title,number -R .</p><p>Set an arbitrary tag in a file (only works with OGG vorbis or FLAC files):</p><p>lltag --tag foo=nil foo.ogg</p><p>Delete the foo tag from a file:</p><p>lltag --tag foo= bar.ogg</p><p>Set the ALBUM, ARTIST and GENRE tag values of the MP3 files in the current directory:</p><p>lltag --ARTIST &quot;Queen&quot; --ALBUM &quot;Innunendo&quot; --GENRE &quot;rock&quot; --COMMENT=&quot;very cool&quot; *.mp3</p><p>Rename a file by assembling its current NUMBER, ARTIST and TITLE tag values:</p><p>lltag --no-tagging --rename &quot;%n - %a - %t&quot; foobar.ogg</p><p>Clear all tags in all FLAC files:</p><p>lltag --clear *.flac</p>

 <h2>SEE ALSO</h2>
<p><b>lltag_config</b>(5), <b>lltag_formats</b>(5)</p>
<p>The <i>howto.html</i> file provided within the documentation.</p>

 <h2>AUTHOR</h2>
<p>Brice Goglin</p>
