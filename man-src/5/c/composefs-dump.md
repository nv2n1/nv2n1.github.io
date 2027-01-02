---
title: "composefs-dump(5)"
name: "composefs-dump"
section: "5"
letter: "c"
url: "/docs/linux/man/5-composefs-dump/"
description: "composefs-dump – textual file format for composefs content"
---

<p>composefs-dump – textual file format for composefs content</p>

 <h2>DESCRIPTION</h2>
<p>Both the <i>composefs-info</i> and the <i>mkcompose</i> commands support generation/consumptions of a textual descriptions of the contents of a composefs image. This can be used to inspect or modify an image, or to generate an image without having to have a local directory with the files in it.</p>

<p>The file format is very simple, with one file per line, first with a 11 fixed fields, followed by a variable number of extended attributes for the file. It is recommended, but not required to include a trailing newline for the last file.</p>

<p>Fields are separated by a single space, and lines by a single newline. Extended attributes further use '=' to separate key from value. Therefore all these characters, as well as non-printable characters are escaped in the fields ('=' only in xattr fields). Also, back-slashes have to be escaped as they are used as the escape mechanism.</p>

<p>Escapes are of the form \xXY which escapes a single byte using two hex digits. For example \x00 is the zero byte and \xff is the 255 byte. Optionally, these custom escapes are supported:</p>

<p>*<i>\\*</i> <br/> : backslash.</p>

<p><b>\n</b> <br/> : newline.</p>

<p><b>\r</b> <br/> : carriage return.</p>

<p><b>\t</b> <br/> : tab</p>

<p>Optional fields that are not set contain '-', and if a field actually has that particular value it is escaped.</p>

<p>The fixed fields on a line are (all numbers in base 10 unless otherwise specified):</p>
<dl> 
<dt><b>PATH</b></dt> 
<dd>The full, absolute path of the file in the image. Any directories used as prefix in the path must have been in the file before this line.  </dd> 
<dt><b>SIZE</b></dt> 
<dd>The size of the file. This is ignored for directories.  </dd> 
<dt><b>MODE</b></dt> 
<dd>The st_mode stat field the file in octal, which includes both the <br/> permissions and the file type. <p>Additionally, if the file is a hardlink, then this field will <br/> start with a single '@' character, and the payload field points <br/> to the target file. Note that all other fields are typically <br/> filled out for a hardlink as the target, but for generation <br/> of a new file we ignore all the fields except the payload.</p>  </dd> 
<dt><b>NLINK</b></dt> 
<dd>The st_nlink stat field.  </dd> 
<dt><b>UID</b></dt> 
<dd>The owner uid.  </dd> 
<dt><b>GID</b></dt> 
<dd>The owner gid.  </dd> 
<dt><b>RDEV</b></dt> 
<dd>The st_rdev stat field.  </dd> 
<dt><b>MTIME</b></dt> 
<dd>The modification time in seconds and nanoseconds since the unix <br/> epoch, separated by '.'. Note this is not a float, &quot;1.1&quot; means <br/> one second and one nanosecond.  </dd> 
<dt><b>PAYLOAD</b></dt> 
<dd>The payload of the file. For symbolic links this means the symlink targets. For regular files this is the relative pathname for the backing files. For hardlinks (see <b>MODE</b>), this is the path of another file in this file that this is a hardlink of.  </dd> 
<dt><b>CONTENT</b></dt> 
<dd>Small files can inline the actual content in the composefs image. This contains an escaped version of the content. This must match the size specified in <b>SIZE</b>  </dd> 
<dt><b>DIGEST</b></dt> 
<dd>A fs-verity digest for the file (only used for regular files, and not if <i>CONTENT</i> is set) that will be validated against backing files when used.  </dd>
</dl>
<p>After the fixed fields comes the xattrs, escaped and space-separated in the form <b>KEY</b>=<b>VALUE</b>. Note that '=' must be escaped in <b>KEY</b>.</p>

 <h2>EXAMPLE</h2>
<pre>/ 4096 40755 4 1000 1000 0 1695372970.944925700 - - - security.selinux=unconfined_u:object_r:unlabeled_t:s0\x00
/a\x20dir\x20w\x20space 27 40755 2 1000 1000 0 1694598852.869646118 - - - security.selinux=unconfined_u:object_r:unlabeled_t:s0\x00
/a-dir 45 40755 2 1000 1000 0 1674041780.601887980 - - - security.selinux=unconfined_u:object_r:unlabeled_t:s0\x00
/a-dir/a-file 259 100644 1 1000 1000 0 1695368732.385062094 35/d02f81325122d77ec1d11baba655bc9bf8a891ab26119a41c50fa03ddfb408 - 35d02f81325122d77ec1d11baba655bc9bf8a891ab26119a41c50fa03ddfb408 security.selinux=unconfined_u:object_r:unlabeled_t:s0\x00
/a-hardlink 259 @100644 1 1000 1000 0 1695368732.385062094 /a-dir/a-file - 35d02f81325122d77ec1d11baba655bc9bf8a891ab26119a41c50fa03ddfb408 security.selinux=unconfined_u:object_r:unlabeled_t:s0\x00
/inline.txt 10 100644 1 1000 1000 0 1697019909.446146440 - some-text\n - security.selinux=unconfined_u:object_r:unlabeled_t:s0\x00
</pre>

 <h2>SEE ALSO</h2>
<p><b>composefs-info(1)</b>, <b>mkcomposefs(1)</b></p>

<p>composefs upstream ⟨https://github.com/containers/composefs⟩</p>
