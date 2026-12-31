---

title: "mkvpropedit(1)"
name: "mkvpropedit"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkvpropedit/"
description: "mkvpropedit – Modify properties of existing Matroska files without a complete remux"
---

<p>mkvpropedit – Modify properties of existing Matroska files without a complete remux</p> <h2>SYNOPSIS</h2>
<pre><code>mkvpropedit [options] {source-filename} {actions}</code></pre><h2>DESCRIPTION</h2>
<p>This program analyses an existing Matroska file and modifies some of its properties. Then it writes those modifications to the existing file. Among the properties that can be changed are the segment information elements (e.g. the title) and the track headers (e.g. the language code, 'default track' flag or the name).</p>
<p>Options:</p>
<p><b>-l</b>, <b>--list-property-names</b></p>
<p>Lists all known and editable property names, their type (string, integer, boolean etc) and a short description. The program exits afterwards. Therefore the <i>source-filename</i> parameter does not have to be supplied.</p>
<p><b>-p</b>, <b>--parse-mode</b> <i>mode</i></p>
<p>Sets the parse mode. The parameter '<i>mode</i>' can either be 'fast' (which is also the default) or 'full'. The 'fast' mode does not parse the whole file but uses the meta seek elements for locating the required elements of a source file. In 99% of all cases this is enough. But for files that do not contain meta seek elements or which are damaged the user might have to set the 'full' parse mode. A full scan of a file can take a couple of minutes while a fast scan only takes seconds.</p>
<p>Actions that deal with track and segment info properties:</p>
<p><b>-e</b>, <b>--edit</b> <i>selector</i></p>
<p>Sets the Matroska file section (segment information or a certain track's headers) that all following add, set and delete actions operate on. This option can be used multiple times in order to make modifications to more than one element.</p><p>By default <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) will edit the segment information section.</p>
<p>See the section about edit selectors for a full description of the syntax.</p> <p><b>-a</b>, <b>--add</b> <i>name</i>=<i>value</i></p>
<p>Adds a property <i>name</i> with the value <i>value</i>. The property will be added even if such a property exists already. Note that most properties are unique and cannot occur more than once.</p>
<p><b>-s</b>, <b>--set</b> <i>name</i>=<i>value</i></p>
<p>Sets all occurrences of the property <i>name</i> to the value <i>value</i>. If no such property exists then it will be added.</p>
<p><b>-d</b>, <b>--delete</b> <i>name</i></p>
<p>Deletes all occurrences of the property <i>name</i>. Note that some properties are required and cannot be deleted.</p>
<p>Actions that deal with tags and chapters:</p>
<p><b>-t</b>, <b>--tags</b> <i>selector</i>:<i>filename</i></p>
<p>Add or replace tags in the file with the ones from filename or remove them if filename is empty. <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) reads the same XML tag format that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) reads as well.</p><p>The <i>selector</i> must be one of the words <b>all</b>, <b>global</b> or <b>track</b>. For <b>all</b> <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) will replace or remove all tags in a file. With <b>global</b> only global tags will be replaced or removed.</p>
<p>With <b>track</b> <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) will replace tags for a specific track. Additionally the tags read from filename will be assigned to the same track. The track is specified in the same way edit selectors are specified (see below), e.g. --tags track:a1:new-audio-tags.xml.</p> <p><b>--add-track-statistics-tags</b></p>
<p>Calculates statistics for all tracks in a file and adds new statistics tags for them. If the file already contains such tags then they'll be updated.</p>
<p><b>--delete-track-statistics-tags</b></p>
<p>Deletes all existing track statistics tags from a file. If the file doesn't contain track statistics tags then it won't be modified.</p>
<p><b>-c</b>, <b>--chapters</b> <i>filename</i></p>
<p>Add or replace chapters in the file with the ones from filename or remove them if filename is empty. <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) reads the same XML and simple chapter formats that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) reads as well.</p>
<p>Actions for handling attachments:</p>
<p><b>--add-attachment</b> <i>filename</i></p>
<p>Adds a new attachment from <i>filename</i>.</p><p>If the option <b>--attachment-name</b> has been used prior to this option then its value is used as the new attachment's name. Otherwise it is derived from <i>filename</i>.</p>
<p>If the option <b>--attachment-mime-type</b> has been used prior to this option then its value is used as the new attachment's MIME type. Otherwise it is auto-detected from the content of <i>filename</i>.</p>
<p>If the option <b>--attachment-description</b> has been used prior to this option then its value is used as the new attachment's description. Otherwise no description will be set.</p>
<p>If the option <b>--attachment-uid</b> has been used prior to this option then its value is used as the new attachment's UID. Otherwise a random UID will be generated automatically.</p> <p><b>--replace-attachment</b> <i>selector</i>:<i>filename</i></p>
<p>Replaces one or more attachments that match <i>selector</i> with the file <i>filename</i>. If more than one existing attachment matches <i>selector</i> then all of their contents will be replaced by the content of <i>filename</i>.</p><p>The <i>selector</i> can have one of four forms. They're explained below in the section attachment selectors.</p>
<p>If the option <b>--attachment-name</b> has been used prior to this option then its value is set as the new name for each modified attachment. Otherwise the names aren't changed.</p>
<p>If the option <b>--attachment-mime-type</b> has been used prior to this option then its value is set as the new MIME type for each modified attachment. Otherwise the MIME types aren't changed.</p>
<p>If the option <b>--attachment-description</b> has been used prior to this option then its value is set as the new description for each modified attachment. Otherwise the descriptions aren't changed.</p>
<p>If the option <b>--attachment-uid</b> has been used prior to this option then its value is set as the new UID for each modified attachment. Otherwise the UIDs aren't changed.</p> <p><b>--update-attachment</b> <i>selector</i></p>
<p>Sets the properties of one or more attachments that match <i>selector</i>. If more than one existing attachment matches <i>selector</i> then all of their properties will be updated.</p><p>The <i>selector</i> can have one of four forms. They're explained below in the section attachment selectors.</p>
<p>If the option <b>--attachment-name</b> has been used prior to this option then its value is set as the new name for each modified attachment. Otherwise the names aren't changed.</p>
<p>If the option <b>--attachment-mime-type</b> has been used prior to this option then its value is set as the new MIME type for each modified attachment. Otherwise the MIME types aren't changed.</p>
<p>If the option <b>--attachment-description</b> has been used prior to this option then its value is set as the new description for each modified attachment. Otherwise the descriptions aren't changed.</p>
<p>If the option <b>--attachment-uid</b> has been used prior to this option then its value is set as the new UID for each modified attachment. Otherwise the UIDs aren't changed.</p> <p><b>--delete-attachment</b> <i>selector</i></p>
<p>Deletes one or more attachments that match <i>selector</i>.</p><p>The <i>selector</i> can have one of four forms. They're explained below in the section attachment selectors.</p> <p>Options for attachment actions:</p>
<p><b>--attachment-name</b> <i>name</i></p>
<p>Sets the name to use for the following <b>--add-attachment</b> or <b>--replace-attachment</b> operation.</p>
<p><b>--attachment-mime-type</b> <i>mime-type</i></p>
<p>Sets the MIME type to use for the following <b>--add-attachment</b> or <b>--replace-attachment</b> operation.</p>
<p><b>--attachment-description</b> <i>description</i></p>
<p>Sets the description to use for the following <b>--add-attachment</b> or <b>--replace-attachment</b> operation.</p>
<p><b>--enable-legacy-font-mime-types</b></p>
<p>Enables the use of legacy MIME types for certain types of font attachments. For example, 'application/x-truetype-font' will be used for TrueType fonts instead of 'fonts/ttf'.</p><p>This affects both adding new attachments and replacing existing attachments, but only if the new MIME type isn't specified. Other existing attachments aren't changed.</p>
<p>The affected MIME types are 'font/sfnt', 'font/ttf' and 'font/collection' which are all mapped to 'application/x-truetype-fonts' and 'font/otf' which is mapped to 'application/vnd.ms-opentype'.</p> <p>Other options:</p>
<p><b>--disable-language-ietf</b></p>
<p>Normally when the user requests changes to the 'language' track header property, <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) will apply the same change to the new LanguageIETF track header element in addition to the legacy Language element. If this option is used, the change is only applied to the legacy Language element.</p><p>This option does not affect changes requested via the 'language-ietf' track header property.</p> <p><b>--normalize-language-ietf</b> <i>mode</i></p>
<p>Enables normalizing all IETF BCP 47 language tags to either their canonical form with mode 'canonical', to their extended language subtags form with mode 'extlang' or turns it off with mode 'off'. By default normalization to the canonical form is applied.</p><p>In the canonical form all subtags for which preferred values exist are replaced by those preferred values. This converts e.g. 'zh-yue-jyutping' to 'yue-jyutping' or 'fr-FX' to 'fr-FR'.</p>
<p>For the extended language subtags form the canonical form is built first. Afterwards all primary languages for which an extended language subtag exists are replaced by that extended language subtag and its prefix. This converts e.g. 'yue-jyutping' back to 'zh-yue-jyutping' but has no effect on 'fr-FR' as 'fr' is not an extended language subtag.</p>
<p>This normalization is only applied to elements that are actually changed:</p>

<p>•When editing track headers only those track language elements that are set via edit specifications are affected. Languages of tracks that aren't edited aren't changed. Editing a track but setting only properties other than the language won't affect the language either.</p>

<p>•When editing chapters all language elements of all chapter elements are affected as existing chapters are always fully replaced.</p>

<p>•When editing tags only the language elements of the tags that are actually replaced are affected. For example, when you replace global tags then existing track tags aren't affected.</p>
<p>The best way to normalize all existing language tags in a file is to remux it with <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) and set its '--normalize-language-ietf' option to the desired mode.</p> <p><b>--command-line-charset</b> <i>character-set</i></p>
<p>Sets the character set to convert strings given on the command line from. It defaults to the character set given by system's current locale.</p>
<p><b>--output-charset</b> <i>character-set</i></p>
<p>Sets the character set to which strings are converted that are to be output. It defaults to the character set given by system's current locale.</p>
<p><b>-r</b>, <b>--redirect-output</b> <i>file-name</i></p>
<p>Writes all messages to the file <i>file-name</i> instead of to the console. While this can be done easily with output redirection there are cases in which this option is needed: when the terminal reinterprets the output before writing it to a file. The character set set with <b>--output-charset</b> is honored.</p>
<p><b>--no-bom</b></p>
<p>Normally text files that are created &amp; encoded in one of the UTF variants will start with a byte order marker (BOM). Using this option disables writing that byte order marker.</p>
<p><b>--ui-language</b> <i>code</i></p>
<p>Forces the translations for the language <i>code</i> to be used (e.g. 'de_DE' for the German translations). Entering 'list' as the <i>code</i> will cause the program to output a list of available translations.</p>
<p><b>--abort-on-warnings</b></p>
<p>Tells the program to abort after the first warning is emitted. The program's exit code will be 1.</p>
<p><b>--debug</b> <i>topic</i></p>
<p>Turn on debugging for a specific feature. This option is only useful for developers.</p>
<p><b>--engage</b> <i>feature</i></p>
<p>Turn on experimental features. A list of available features can be requested with <b>mkvpropedit --engage list</b>. These features are not meant to be used in normal situations.</p>
<p><b>--gui-mode</b></p>
<p>Turns on GUI mode. In this mode specially-formatted lines may be output that can tell a controlling GUI what's happening. These messages follow the format '#GUI#message'. The message may be followed by key/value pairs as in '#GUI#message#key1=value1#key2=value2...'. Neither the messages nor the keys are ever translated and always output in English.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose and show all the important Matroska elements as they're read.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show usage information and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version information and exit.</p>
<p><b>@</b><i>options-file.json</i></p>
<p>Reads additional command line arguments from the file <i>options-file</i>. For a full explanation on the supported formats for such files see the section called &quot;Option files&quot; in the <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) man page.</p> <h2>EDIT SELECTORS</h2>
<p>The <b>--edit</b> option sets the Matroska file section (segment information or a certain track's headers) that all following add, set and delete actions operate on. This stays valid until the next <b>--edit</b> option is found. The argument to this option is called the edit selector.</p>
<p>By default <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) will edit the segment information section.</p> <h3>Segment information</h3>
<p>The segment information can be selected with one of these three words: 'info', 'segment_info' or 'segmentinfo'. It contains properties like the segment title or the segment UID.</p> <h3>Track headers</h3>
<p>Track headers can be selected with a slightly more complex selector. All variations start with 'track:'. The track header properties include elements like the language code, 'default track' flag or the track's name.</p>
<p><b>track:</b><i>n</i></p>
<p>If the parameter <i>n</i> is a number then the <i>n</i>th track will be selected. The track order is the same that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s <b>--identify</b> option outputs.</p><p>Numbering starts at 1.</p> <p><b>track:</b><i>t</i><i>n</i></p>
<p>If the parameter starts with a single character <i>t</i> followed by a <i>n</i> then the <i>n</i>th track of a specific track type will be selected. The track type parameter <i>t</i> must be one of these four characters: 'a' for an audio track, 'b' for a button track, 's' for a subtitle track and 'v' for a video track. The track order is the same that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s <b>--identify</b> option outputs.</p><p>Numbering starts at 1.</p> <p><b>track:</b>=<i>uid</i></p>
<p>If the parameter starts with a '=' followed by a number <i>uid</i>, the track whose track UID element equals the given <i>uid</i> will be selected. Track UIDs can be obtained with <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1).</p>
<p><b>track:</b>@<i>number</i></p>
<p>If the parameter starts with a '@' followed by a number <i>number</i>, the track whose track number element equals this <i>number</i> will be selected. Track numbers can be obtained with <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1).</p> <h3>Notes</h3>
<p>Due to the nature of the track edit selectors it is possible that several selectors actually match the same track headers. In such cases all actions for those edit selectors will be combined and executed in the order in which they're given on the command line.</p> <h2>ATTACHMENT SELECTORS</h2>
<p>An attachment selector is used with the two actions <b>--replace-attachment</b> and <b>--delete-attachment</b>. It can have one of the following four forms:</p>

<p>1.Selection by attachment ID. In this form the selector is simply a number, the attachment's ID as output by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s identification command.</p>

<p>2.Selection by attachment UID (unique ID). In this form the selector is the equal sign = followed by a number, the attachment's unique ID as output by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s verbose identification command.</p>

<p>3.Selection by attachment name. In this form the selector is the literal word name: followed by the existing attachment's name. If this selector is used with <b>--replace-attachment</b> then colons within the name to match must be escaped as \c.</p>

<p>4.Selection by MIME type. In this form the selector is the literal word mime-type: followed by the existing attachment's MIME type. If this selector is used with <b>--replace-attachment</b> then colons within the MIME type to match must be escaped as \c.</p> <h2>LANGUAGE HANDLING</h2>
<p><b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) mostly tries to do the right thing by default. Therefore changes to the <b>language</b> property will cause <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) to apply the same change to both the new &quot;LanguageIETF&quot; element as well as the old &quot;Language&quot; element similar to how <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) applies the language to both elements. For example, when using mkvpropedit movie.mkv --edit track:2 --set language=zh-TW the &quot;LanguageIETF&quot; element will be set to zh-TW and the old &quot;Language&quot; element to chi.</p>
<p>Additionally there's a new track header property named <b>language-ietf</b> that can be set or removed. Changes to this property only apply to the new &quot;LanguageIETF&quot; track header element. A caveat is that the old &quot;Language&quot; track header element is a mandatory element in Matroska — meaning even if it isn't present in the file it still has an implied value. When the user only sets the <b>language-ietf</b> property but not the <b>language</b> property, <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) will therefore add the old &quot;Language&quot; element in certain cases &amp; set it to und (meaning &quot;undetermined&quot;) as the user didn't specify a value for it.</p>
<p>When reading XML chapter or tag files <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) works like <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) does.</p>
<p>The creation of the new elements can be disabled completely with the command-line option `--disable-language-ietf` which operates on all three new elements.</p>
<p>You can chose the normalization method applied to extended language sub-tags with the parameter <b>--normalize-language-ietf</b>.</p> <h2>EXAMPLES</h2>
<p>The following example edits a file called 'movie.mkv'. It sets the segment title and modifies the language code of an audio and a subtitle track. Note that this example can be shortened by leaving out the first <b>--edit</b> option because editing the segment information element is the default for all options found before the first <b>--edit</b> option anyway.</p>
 <pre>$ mkvpropedit movie.mkv --edit info --set &quot;title=The movie&quot; --edit track:a1 --set language=fre --edit track:a2 --set language=ita</pre> <p>The second example removes the 'default track flag' from the first subtitle track and sets it for the second one. Note that <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1), unlike <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1), does not set the 'default track flag' of other tracks to '0' if it is set to '1' for a different track automatically.</p>
 <pre>$ mkvpropedit movie.mkv --edit track:s1 --set flag-default=0 --edit track:s2 --set flag-default=1</pre> <p>Replacing the tags for the second subtitle track in a file looks like this:</p>
 <pre>$ mkvpropedit movie.mkv --tags track:s2:new-subtitle-tags.xml</pre> <p>Removing all tags requires leaving out the file name:</p>
 <pre>$ mkvpropedit movie.mkv --tags all:</pre> <p>Replacing the chapters in a file looks like this:</p>
 <pre>$ mkvpropedit movie.mkv --chapters new-chapters.xml</pre> <p>Removing all chapters requires leaving out the file name:</p>
 <pre>$ mkvpropedit movie.mkv --chapters ''</pre> <p>Adding a font file (Arial.ttf) as an attachment:</p>
 <pre>$ mkvpropedit movie.mkv --add-attachment Arial.ttf</pre> <p>Adding a font file (89719823.ttf) as an attachment and providing some information as it really is just Arial:</p>
 <pre>$ mkvpropedit movie.mkv --attachment-name Arial.ttf --attachment-description 'The Arial font as a TrueType font' --attachment-mime-type application/x-truetype-font --add-attachment 89719823.ttf</pre> <p>Replacing one attached font (Comic.ttf) file with another one (Arial.ttf):</p>
 <pre>$ mkvpropedit movie.mkv --attachment-name Arial.ttf --attachment-description 'The Arial font as a TrueType font' --replace-attachment name:Comic.ttf:Arial.ttf</pre> <p>Deleting the second attached file, whatever it may be:</p>
 <pre>$ mkvpropedit movie.mkv --delete-attachment 2</pre> <p>Deleting all attached fonts by MIME type:</p>
 <pre>$ mkvpropedit movie.mkv --delete-attachment mime-type:application/x-truetype-font</pre> <h2>EXIT CODES</h2>
<p><b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) exits with one of three exit codes:</p>

<p>•<b>0</b> -- This exit code means that the modification has completed successfully.</p>

<p>•<b>1</b> -- In this case <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) has output at least one warning, but the modification did continue. A warning is prefixed with the text 'Warning:'. Depending on the issues involved the resulting files might be ok or not. The user is urged to check both the warning and the resulting files.</p>

<p>•<b>2</b> -- This exit code is used after an error occurred. <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) aborts right after outputting the error message. Error messages range from wrong command line arguments over read/write errors to broken files.</p> <h2>TEXT FILES AND CHARACTER SET CONVERSIONS</h2>
<p>For an in-depth discussion about how all tools in the MKVToolNix suite handle character set conversions, input/output encoding, command line encoding and console encoding please see the identically-named section in the <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) man page.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1) uses the default variables that determine the system's locale (e.g. <i>LANG</i> and the <i>LC_*</i> family). Additional variables:</p>
<p><i>MKVPROPEDIT_DEBUG</i>, <i>MKVTOOLNIX_DEBUG</i> and its short form <i>MTX_DEBUG</i></p>
<p>The content is treated as if it had been passed via the <b>--debug</b> option.</p>
<p><i>MKVPROPEDIT_ENGAGE</i>, <i>MKVTOOLNIX_ENGAGE</i> and its short form <i>MTX_ENGAGE</i></p>
<p>The content is treated as if it had been passed via the <b>--engage</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1), <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1), <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1), <b>mkvtoolnix-gui</b>(1)</p> <h2>WWW</h2>
<p>The latest version can always be found at <b>the MKVToolNix homepage</b>[1].</p> <h2>AUTHOR</h2>
<p><b>Moritz Bunkus</b> &lt;moritz@bunkus.org&gt;</p>
<p>Developer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the MKVToolNix homepage</dd>
</dl>
<p>https://mkvtoolnix.download/</p>
