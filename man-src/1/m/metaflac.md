---

title: "metaflac(1)"
name: "metaflac"
section: "1"
letter: "m"
url: "/docs/linux/man/1-metaflac/"
description: "metaflac – program to list, add, remove, or edit metadata in one or more FLAC files."
---

<p>metaflac – program to list, add, remove, or edit metadata in one or more FLAC files.</p> <h2>SYNOPSIS</h2>
<pre><code>metaflac [ options ] [ operations ]
    FLACfile ...</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>metaflac</b> to list, add, remove, or edit metadata in one or more FLAC files. You may perform one major operation, or many shorthand operations at a time.</p> <h2>GENERAL USAGE</h2>
<p>metaflac is the command-line .flac file metadata editor. You can use it to list the contents of metadata blocks, edit, delete or insert blocks, and manage padding.</p>
<p>metaflac takes a set of “options” (though some are not optional) and a set of FLAC files to operate on. There are three kinds of “options”:</p>
<dl> 
<dt>•</dt> 
<dd>Major operations, which specify a mode of operation like listing blocks, removing blocks, etc. These will have sub-operations describing exactly what is to be done.</dd> 
<dt>•</dt> 
<dd>Shorthand operations, which are convenient synonyms for major operations. For example, there is a shorthand operation --show-sample-rate that shows just the sample rate field from the STREAMINFO metadata block.</dd> 
<dt>•</dt> 
<dd>Global options, which affect all the operations.</dd>
</dl>
<p>All of these are described in the tables below. At least one shorthand or major operation must be supplied. You can use multiple shorthand operations to do more than one thing to a file or set of files. Most of the common things to do to metadata have shorthand operations. As an example, here is how to show the MD5 signatures for a set of three FLAC files:</p>
<p>metaflac --show-md5sum file1.flac file2.flac file3.flac</p>
<p>Another example; this removes all DESCRIPTION and COMMENT tags in a set of FLAC files, and uses the --preserve-modtime global option to keep the FLAC file modification times the same (usually when files are edited the modification time is set to the current time):</p>
<p>metaflac --preserve-modtime --remove-tag=DESCRIPTION --remove-tag=COMMENT file1.flac file2.flac file3.flac</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>filename</i><b>, --output-name=</b><i>filename</i></dt> 
<dd>Output to a new file instead of changing or rewriting the input file.</dd> 
<dt><b>--preserve-modtime</b></dt> 
<dd>Preserve the original modification time in spite of edits. This does nothing when -o or –output-name are specified.</dd> 
<dt><b>--with-filename</b></dt> 
<dd>Prefix each output line with the FLAC file name (the default if more than one FLAC file is specified). This option has no effect for options exporting to a file, like --export-tags-to.</dd> 
<dt><b>--no-filename</b></dt> 
<dd>Do not prefix each output line with the FLAC file name (the default if only one FLAC file is specified).</dd> 
<dt><b>--no-utf8-convert</b></dt> 
<dd>Do not convert tags from UTF-8 to local charset, or vice versa. This is useful for scripts, and setting tags in situations where the locale is wrong.</dd> 
<dt><b>--dont-use-padding</b></dt> 
<dd>By default metaflac tries to use padding where possible to avoid rewriting the entire file if the metadata size changes. Use this option to tell metaflac to not take advantage of padding this way.</dd>
</dl> <h2>SHORTHAND OPERATIONS</h2>
<dl> 
<dt><b>--show-md5sum</b></dt> 
<dd>Show the MD5 signature from the STREAMINFO block.</dd> 
<dt><b>--show-min-blocksize</b></dt> 
<dd>Show the minimum block size from the STREAMINFO block.</dd> 
<dt><b>--show-max-blocksize</b></dt> 
<dd>Show the maximum block size from the STREAMINFO block.</dd> 
<dt><b>--show-min-framesize</b></dt> 
<dd>Show the minimum frame size from the STREAMINFO block.</dd> 
<dt><b>--show-max-framesize</b></dt> 
<dd>Show the maximum frame size from the STREAMINFO block.</dd> 
<dt><b>--show-sample-rate</b></dt> 
<dd>Show the sample rate from the STREAMINFO block.</dd> 
<dt><b>--show-channels</b></dt> 
<dd>Show the number of channels from the STREAMINFO block.</dd> 
<dt><b>--show-bps</b></dt> 
<dd>Show the # of bits per sample from the STREAMINFO block.</dd> 
<dt><b>--show-total-samples</b></dt> 
<dd>Show the total # of samples from the STREAMINFO block.</dd> 
<dt><b>--show-vendor-tag</b></dt> 
<dd>Show the vendor string from the VORBIS_COMMENT block.</dd> 
<dt><b>--show-tag=name</b></dt> 
<dd>Show all tags where the field name matches `name'.</dd> 
<dt><b>--show-all-tags</b></dt> 
<dd>Show all tags. This is an alias for --export-tags-to=-.</dd> 
<dt><b>--remove-tag=name</b></dt> 
<dd>Remove all tags whose field name is `name'.</dd> 
<dt><b>--remove-first-tag=name</b></dt> 
<dd>Remove first tag whose field name is `name'.</dd> 
<dt><b>--remove-all-tags</b></dt> 
<dd>Remove all tags, leaving only the vendor string.</dd> 
<dt><b>--remove-all-tags-except=NAME1[=NAME2[=...]]</b></dt> 
<dd>Remove all tags, except the vendor string and the tag names specified. Tag names must be separated by an = character.</dd> 
<dt><b>--set-tag=field</b></dt> 
<dd>Add a tag. The field must comply with the Vorbis comment spec, of the form “NAME=VALUE”. If there is currently no tag block, one will be created.</dd> 
<dt><b>--set-tag-from-file=field</b></dt> 
<dd>Like --set-tag, except the VALUE is a filename whose contents will be read verbatim to set the tag value. Unless --no-utf8-convert is specified, the contents will be converted to UTF-8 from the local charset. This can be used to store a cuesheet in a tag (e.g. --set-tag-from-file=“CUESHEET=image.cue”). Do not try to store binary data in tag fields! Use APPLICATION blocks for that.</dd> 
<dt><b>--import-tags-from=file</b></dt> 
<dd>Import tags from a file. Use `-' for stdin. Each line should be of the form NAME=VALUE. Multi-line comments are currently not supported. Specify --remove-all-tags and/or --no-utf8-convert before --import-tags-from if necessary. If FILE is `-' (stdin), only one FLAC file may be specified.</dd> 
<dt><b>--export-tags-to=file</b></dt> 
<dd>Export tags to a file. Use `-' for stdout. Each line will be of the form NAME=VALUE. Specify --no-utf8-convert if necessary.</dd> 
<dt><b>--import-cuesheet-from=file</b></dt> 
<dd>Import a cuesheet from a file. Use `-' for stdin. Only one FLAC file may be specified. A seekpoint will be added for each index point in the cuesheet to the SEEKTABLE unless --no-cued-seekpoints is specified.</dd> 
<dt><b>--export-cuesheet-to=file</b></dt> 
<dd>Export CUESHEET block to a cuesheet file, suitable for use by CD authoring software. Use `-' for stdout. Only one FLAC file may be specified on the command line.</dd> 
<dt><b>--import-picture-from={</b><i>FILENAME</i><b>|</b><i>SPECIFICATION</i><b>}</b></dt> 
<dd>Import a picture and store it in a PICTURE metadata block. More than one --import-picture-from command can be specified. Either a filename for the picture file or a more complete specification form can be used. The SPECIFICATION is a string whose parts are separated by | (pipe) characters. Some parts may be left empty to invoke default values. FILENAME is just shorthand for “||||FILENAME”. For details on the specification, see the section <b>Picture</b> <b>specification</b> in the <b><a href="/docs/linux/man/1-flac/">flac</a>(1)</b> man page.</dd> 
<dt><b>--export-picture-to=file</b></dt> 
<dd>Export PICTURE block to a file. Use `-' for stdout. Only one FLAC file may be specified on the command line. The first PICTURE block will be exported unless --export-picture-to is preceded by a --block-number=# option to specify the exact metadata block to extract. Note that the block number is the one shown by --list.</dd> 
<dt><b>--add-replay-gain</b></dt> 
<dd>Calculates the title and album gains/peaks of the given FLAC files as if all the files were part of one album, then stores them as FLAC tags. The tags are the same as those used by vorbisgain. Existing ReplayGain tags will be replaced. If only one FLAC file is given, the album and title gains will be the same. Since this operation requires two passes, it is always executed last, after all other operations have been completed and written to disk. All FLAC files specified must have the same resolution, sample rate, and number of channels. Only mono and stereo files are allowed, and the sample rate must be 8, 11.025, 12, 16, 18.9, 22.05, 24, 28, 32, 36, 37.8, 44.1, 48, 56, 64, 72, 75.6, 88.2, 96, 112, 128, 144, 151.2, 176.4, 192, 224, 256, 288, 302.4, 352.8, 384, 448, 512, 576, or 604.8 kHz.</dd> 
<dt><b>--scan-replay-gain</b></dt> 
<dd>Like --add-replay-gain, but only analyzes the files rather than writing them to the tags.</dd> 
<dt><b>--remove-replay-gain</b></dt> 
<dd>Removes the ReplayGain tags.</dd> 
<dt><b>--add-seekpoint={</b><i>#</i><b>|</b><i>X</i><b>|</b><i>#x</i><b>|</b><i>#s</i><b>}</b></dt> 
<dd>Add seek points to a SEEKTABLE block. Using #, a seek point at that sample number is added. Using X, a placeholder point is added at the end of a the table. Using #x, # evenly spaced seek points will be added, the first being at sample 0. Using #s, a seekpoint will be added every # seconds (# does not have to be a whole number; it can be, for example, 9.5, meaning a seekpoint every 9.5 seconds). If no SEEKTABLE block exists, one will be created. If one already exists, points will be added to the existing table, and any duplicates will be turned into placeholder points. You may use many --add-seekpoint options; the resulting SEEKTABLE will be the unique-ified union of all such values. Example: --add-seekpoint=100x --add-seekpoint=3.5s will add 100 evenly spaced seekpoints and a seekpoint every 3.5 seconds.</dd> 
<dt><b>--add-padding=length</b></dt> 
<dd>Add a padding block of the given length (in bytes). The overall length of the new block will be 4 + length; the extra 4 bytes is for the metadata block header.</dd>
</dl> <h2>MAJOR OPERATIONS</h2>
<dl> 
<dt><b>--list</b></dt> 
<dd>List the contents of one or more metadata blocks to stdout. By default, all metadata blocks are listed in text format. Use the options <b>--block-number</b>, <b>--block-type</b> or <b>--except-block-type</b> to change this behavior.</dd> 
<dt><b>--remove</b></dt> 
<dd>Remove one or more metadata blocks from the metadata. Use the options <b>--block-number</b>, <b>--block-type</b> or <b>--except-block-type</b> to specify which blocks should be removed. Note that if both --block-number and --[except-]block-type are specified, the result is the logical AND of both arguments. Unless --dont-use-padding is specified, the blocks will be replaced with padding. You may not remove the STREAMINFO block.</dd> 
<dt><b>--block-number=#[,#[...]]</b></dt> 
<dd>An optional comma-separated list of block numbers to display. The first block, the STREAMINFO block, is block 0.</dd>
</dl>
<p><b>--block-type=type[,type[...]]</b></p>
<dl> 
<dt><b>--except-block-type=type[,type[...]]</b></dt> 
<dd>An optional comma-separated list of block types to be included or ignored with this option. Use only one of --block-type or --except-block-type. The valid block types are: STREAMINFO, PADDING, APPLICATION, SEEKTABLE, VORBIS_COMMENT, PICTURE. You may narrow down the types of APPLICATION blocks selected by appending APPLICATION with a colon and the ID of the APPLICATION block in either ASCII or hexadecimal representation. E.g. APPLICATION:abcd for the APPLICATION block(s) whose textual representation of the 4-byte ID is “abcd” or APPLICATION:0xXXXXXXXX for the APPLICATION block(s) whose hexadecimal big- endian representation of the 4-byte ID is “0xXXXXXXXX”. For the example “abcd” above the hexadecimal equivalalent is 0x61626364</dd> 
<dt><b>--application-data-format=hexdump|text</b></dt> 
<dd>If the application block you are displaying contains binary data but your --data-format=text, you can display a hex dump of the application data contents instead using --application-data-format=hexdump.</dd> 
<dt><b>--data-format=binary|binary-headerless|text</b></dt> 
<dd>For use with --list. By default a human-readable text representation of the data is isplayed. You may specify --data-format=binary to dump the raw binary form of each metadata block. Specify --data-format=binary-headerless to omit output of metadata block headers, including the id of APPLICATION metadata blocks.</dd> 
<dt><b>--append</b></dt> 
<dd>Insert a metadata block from a file. This must be a binary block as exported with --list --data-format=binary. The insertion point is defined with --block-number=#. The new block will be added after the given block number. This prevents the illegal insertion of a block before the first STREAMINFO block. You may not --append another STREAMINFO block. It is possible to copy a metadata block from one file to another with this option. For example use metaflac --list --data-format=binary --block-number=6 file.flac &gt; block to export the block, and then import it with metaflac --append anotherfile.flac &lt; block</dd> 
<dt><b>--remove-all</b></dt> 
<dd>Remove all metadata blocks (except the STREAMINFO block) from the metadata. Unless --dont-use-padding is specified, the blocks will be replaced with padding.</dd> 
<dt><b>--merge-padding</b></dt> 
<dd>Merge adjacent PADDING blocks into single blocks.</dd> 
<dt><b>--sort-padding</b></dt> 
<dd>Move all PADDING blocks to the end of the metadata and merge them into a single block.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flac/">flac</a>(1)</b></p>
