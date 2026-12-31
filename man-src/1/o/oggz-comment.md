---

title: "oggz-comment(1)"
name: "oggz-comment"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-comment/"
description: "oggz-comment – List or edit comments in an Ogg file."
---

<p>oggz-comment – List or edit comments in an Ogg file.</p>
 <h2>SYNOPSIS</h2>
<p>oggz-comment [-l | --list ]</p><p>oggz-comment [-o filename | --output filename ] [-d | --delete ] [-a | --all ] [-s serialno | --serialno serialno ] [-c content-type | --content-type content-type ] filename</p><p>oggz-comment [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-comment</b> lists or edits the comments of an Ogg file.</p>
 <h2>Options</h2>
<p><b>oggz-comment</b> accepts the following options:</p>
 <h3>Listing options</h3>
<dl> 
<dt>-l, --list</dt> 
<dd>List the comments in the given file.</dd>
</dl> <h3>Editing options</h3>
<dl> 
<dt>-o <b>filename</b>, --output <b>filename</b></dt> 
<dd>Write output to the specified <b>filename</b>.  </dd> 
<dt>-d, --delete</dt> 
<dd>Delete comments before editing.</dd> 
<dt>-a, --all</dt> 
<dd>Edit comments for all logical bitstreams.</dd> 
<dt>-c <b>content-type</b>, --content-type <b>content-type</b></dt> 
<dd>Edit comments of the logical bitstreams with specified <b>content-type</b>. Run <b>oggz-known-codecs</b><b>(1)</b> for a full list of codecs known by the installed version of oggz.  </dd> 
<dt>-s <b>serialno</b>, --serialno <b>serialno</b></dt> 
<dd>Edit comments of the logical bitstream with specified <b>serialno</b>.</dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>List all comments in file.ogg:</p>

<p>oggz comment -l file.ogg</p>
<p>List only the comments in the Theora bitstream in file.ogv:</p>

<p>oggz comment -l -c theora file.ogv</p>
<p>Add the comment &quot;GENRE=Rock&quot; to the Vorbis bitstream of file.ogv, writing output to output.ogv:</p>

<p>oggz comment -c vorbis -o output.ogv file.ogg GENRE=Rock</p>
 <h2>AUTHOR</h2>
<p>Kangyuan Niu August 5, 2007;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Annodex Association</p>
 <h2>SEE ALSO</h2>
<p><b>vorbiscomment</b><b>(1)</b>, <b>ogginfo</b><b>(1)</b>, <b>oggz-info</b><b>(1)</b>, <b>hogg</b><b>(1)</b></p>
